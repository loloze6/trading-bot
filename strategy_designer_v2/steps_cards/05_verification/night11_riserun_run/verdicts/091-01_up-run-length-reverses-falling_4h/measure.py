import numpy as np
import pandas as pd


def measure(bars):
    H = 18
    BAND = 2.0
    RL = "debug_info.components.run_len.last_history_value"

    def _run_from_prices(c, t):
        # length of the up run ended by bar t (t must close below t-1)
        k = 0
        j = t - 1
        while j >= 1 and c[j] > c[j - 1] and k < 30:
            k += 1
            j -= 1
        return k

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            rl = pd.to_numeric(df[RL], errors="coerce").values if RL in df.columns else np.full(len(df), np.nan)
            reg = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            for t in range(len(df)):
                if f[t] == 0:
                    continue
                n_active += 1
                # run end: down close right after an up run of >= 1 bar
                if t >= 1:
                    down_close = c[t] < c[t - 1]
                    run = rl[t] if np.isfinite(rl[t]) else (_run_from_prices(c, t) if down_close else 0)
                else:
                    down_close = np.isfinite(rl[t]) and rl[t] >= 1
                    run = rl[t] if np.isfinite(rl[t]) else 0
                in_run_end = bool(down_close) and run >= 1
                # falling profile: 360-bar price evolution below -10 %
                if t >= 360 and c[t - 360] > 0:
                    falling = (c[t] / c[t - 360] - 1.0) * 100.0 < -10.0
                else:
                    falling = reg[t] != "chop"
                if in_run_end and falling and f[t] < 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.9

    main_name = "OLS slope of 18-bar return minus drift on ended run length"
    thr = "slope t <= -2 confirms (with supporting check), t >= +2 rejects"
    sup_name = "mean unusual move in short direction, day-clustered t >= 2"
    reading = ("Falling profile taken as 360-bar close change below -10 % (detector's regime used where 360 bars are not in the window); "
               "a case is the first short bet (forecast magnitude rise >= 2 points) in each 18-bar grid cell with a full 18-bar return in its window; "
               "day-clustered t uses CR1 sandwich errors by UTC day of the signal bar; fewer than 100 cases or 60 days gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars on a down close ending an up run "
                           "in a falling market, as the plan's Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. cases ----------
    rows = []
    for coin, wins in bars.items():
        # normal drift: mean 18-bar return on non-overlapping grid, all windows
        grid_rets = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            for p in range(0, len(c) - H, H):
                grid_rets.append(c[p + H] / c[p] - 1.0)
        drift = float(np.mean(grid_rets)) if grid_rets else 0.0

        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            rl = pd.to_numeric(df[RL], errors="coerce").values if RL in df.columns else np.full(len(df), np.nan)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            side = 0
            ref = 0.0
            bets = np.zeros(len(df), dtype=bool)
            for t in range(len(df)):
                s = int(np.sign(f[t]))
                if s == 0:
                    side, ref = 0, 0.0
                    continue
                if s != side:
                    side, ref = s, 0.0
                mag = abs(f[t])
                if mag - ref >= BAND:
                    if s < 0:
                        bets[t] = True
                    ref = mag
                else:
                    ref = min(ref, mag)
            for start in range(0, len(df), H):
                idx = np.where(bets[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= len(df):
                    continue
                x = rl[t]
                if not np.isfinite(x):
                    continue
                ret = c[t + H] / c[t] - 1.0
                if not np.isfinite(ret):
                    continue
                rows.append((float(x), ret - drift, str(ts.iloc[t].date())))

    n = len(rows)
    days = sorted(set(r[2] for r in rows))
    G = len(days)
    counts = {"cases": int(n), "distinct days": int(G)}

    if n < 100 or G < 60:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 100 cases on at least 60 distinct days is not reached.",
            "reading": reading,
        }

    x = np.array([r[0] for r in rows])
    y = np.array([r[1] for r in rows])
    d = np.array([r[2] for r in rows])
    day_index = {dd: i for i, dd in enumerate(days)}
    g = np.array([day_index[dd] for dd in d])

    # clustered OLS slope
    X = np.column_stack([np.ones(n), x])
    XtX = X.T @ X
    slope_t = None
    slope = None
    if np.linalg.matrix_rank(XtX) == 2:
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for k in range(G):
            m = g == k
            sk = X[m].T @ u[m]
            meat += np.outer(sk, sk)
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - 2.0))
        V = corr * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope_t = float(slope / se) if np.isfinite(se) and se > 0 else None

    # supporting: mean unusual move in short direction, day-clustered
    z = -y
    mz = float(np.mean(z))
    dev = z - mz
    sums = np.bincount(g, weights=dev, minlength=G)
    se_m = np.sqrt((G / (G - 1.0)) * np.sum(sums ** 2)) / n
    mean_t = float(mz / se_m) if se_m > 0 else None
    sup_pass = mean_t is not None and mean_t >= 2.0

    if slope_t is not None and slope_t >= 2.0:
        status = "rejected"
        decided = "The slope's t is at least +2: longer runs are followed by smaller falls (reject rule)."
    elif mean_t is not None and mean_t <= -2.0:
        status = "rejected"
        decided = "The mean unusual move in the short direction has t at most -2 (reject rule)."
    elif slope_t is not None and slope_t <= -2.0 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is at most -2 and the mean unusual move in the short direction has t of at least 2 (confirm rule)."
    elif slope_t is not None and slope_t <= -2.0:
        status = "inconclusive"
        decided = "The slope's t is at most -2 but the supporting check fails (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2 (or not computable), meeting neither confirm nor reject (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "day-clustered OLS slope t", "value": slope_t} if slope_t is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": sup_name, "value": mean_t, "passed": bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
