import numpy as np
import pandas as pd


def measure(bars):
    H = 18
    MIN_RUN = 5
    MAX_BARS = 30
    BAND = 2.0
    MIN_CASES = 100
    LHV = "debug_info.components.run_len.last_history_value"

    def price_run(close):
        # number of consecutive rising bars that bar t breaks (bar t closes below the prior close), else 0
        c = close.values.astype(float)
        n = len(c)
        up = np.zeros(n, dtype=bool)
        up[1:] = c[1:] > c[:-1]
        run_before = np.zeros(n, dtype=int)  # rising bars ending at t-1
        streak = 0
        for i in range(n):
            run_before[i] = streak
            streak = streak + 1 if up[i] else 0
        down = np.zeros(n, dtype=bool)
        down[1:] = c[1:] < c[:-1]
        r = np.where(down, np.minimum(run_before, MAX_BARS), 0)
        return r, down

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            r_price, down = price_run(close)
            if LHV in df.columns:
                lhv = pd.to_numeric(df[LHV], errors="coerce").values
            else:
                lhv = np.full(len(df), np.nan)
            run = np.where(np.isnan(lhv), r_price, lhv).astype(float)
            breaking = down.copy()
            if len(df) > 0:
                # first row: no prior close in the record; the component is non-zero only on a breaking bar
                breaking[0] = bool(not np.isnan(lhv[0]) and lhv[0] > 0)
            situation = breaking & (run >= MIN_RUN)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())
            prepared[(coin, w)] = (df, close.values, fc, run)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation, long": int(n_agree)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long on a breaking bar of a rising run of 5 or more bars, as the Fidelity's situation requires.",
            "reading": "none",
        }

    # ---------- 2. normal drift per coin (non-overlapping 18-bar grid, all windows) ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w in wins:
            df, c, fc, run = prepared[(coin, w)]
            idx = np.arange(0, len(c) - H, H)
            if len(idx):
                rets.extend(list(c[idx + H] / c[idx] - 1.0))
        drift[coin] = float(np.mean(rets)) if len(rets) else np.nan

    # ---------- 3. cases ----------
    cases = []  # (day, unusual, run)
    for (coin, w), (df, c, fc, run) in prepared.items():
        n = len(c)
        if n == 0 or np.isnan(drift[coin]):
            continue
        prev = np.concatenate([[0.0], fc[:-1]])
        onset = (fc >= BAND) & (prev <= 0)
        ts = pd.to_datetime(df["timestamp"], utc=True)
        seen = set()
        for i in np.where(onset)[0]:
            cell = i // H
            if cell in seen:
                continue
            seen.add(cell)
            if i + H >= n:
                continue
            ret = c[i + H] / c[i] - 1.0
            if not np.isfinite(ret):
                continue
            cases.append((ts.iloc[i].floor("D"), ret - drift[coin], float(run[i])))

    n_cases = len(cases)
    if n_cases:
        u = np.array([x[1] for x in cases])
        days = pd.Series([x[0] for x in cases])
        runs = np.array([x[2] for x in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby(days.values).sum()
        D = len(dev)
        if D > 1:
            se = np.sqrt((dev.values ** 2).sum() * D / (D - 1)) / n_cases
            t = float(mean_u / se) if se > 0 else None
        else:
            t = None
        long_ = u[runs >= 7]
        short_ = u[(runs >= 5) & (runs <= 6)]
        if len(long_) and len(short_):
            diff = float(long_.mean() - short_.mean())
            sup_pass = bool(diff > 0)
        else:
            diff, sup_pass = None, False
        n_long, n_short = int(len(long_)), int(len(short_))
    else:
        mean_u, t, D, diff, sup_pass, n_long, n_short = None, None, 0, None, False, 0, 0

    counts = {"cases": int(n_cases), "days": int(D),
              "cases with run >= 7": n_long, "cases with run 5-6": n_short}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Fewer than {MIN_CASES} cases ({n_cases}), the plan's minimum count."
    elif t is not None and mean_u > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean unusual move positive with t >= 2 over at least 100 cases, and runs of 7+ beat runs of 5-6."
        else:
            status = "inconclusive"
            decided = "Mean unusual move positive with t >= 2, but the supporting check (runs of 7+ beat runs of 5-6) fails."
    elif t is not None and mean_u < 0 and t <= -2:
        status = "rejected"
        decided = "Mean unusual move negative with t <= -2 over at least 100 cases."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {
            "name": "mean 18-bar unusual move after a long-run break",
            "value": mean_u,
            "statistic": None if t is None else {"name": "t of the mean, cases of one day pooled", "value": t},
            "threshold": "positive with t >= 2 over at least 100 cases to confirm; negative with t <= -2 to reject",
        },
        "supporting_check": {
            "name": "mean unusual move, runs >= 7 minus runs 5-6",
            "value": diff,
            "passed": sup_pass if n_cases else None,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": "A case is the first bar per 18-bar grid cell (from each window's first row) where the forecast rises from 0 to at least the 2-point band, with its 18-bar return inside the window; the situation's run length is last_history_value where recorded, else recomputed from closes; the supporting check fails if either run group has no case.",
    }
