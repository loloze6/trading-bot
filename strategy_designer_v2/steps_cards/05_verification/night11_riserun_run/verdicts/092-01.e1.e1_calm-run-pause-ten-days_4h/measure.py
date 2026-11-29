import numpy as np
import pandas as pd


def measure(bars):
    H = 60
    BAND = 2.0
    RUN_COL = "debug_info.components.run_len.last_history_value"
    CAP = 30

    def up_run_count(close):
        # count of rising bars in the unbroken run ending at the prior bar, on a down-close bar; else 0
        c = np.asarray(close, dtype=float)
        n = len(c)
        out = np.zeros(n)
        run = 0
        for t in range(1, n):
            if c[t] < c[t - 1]:
                out[t] = min(run, CAP)
            if c[t] > c[t - 1]:
                run += 1
            else:
                run = 0
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            cnt = up_run_count(df["close"].values)
            reg = df["regime"].astype(str).values
            # rising calm profile is enforced by the detector's vetoes (else 'chop'); break bar from prices
            situ = (cnt >= 1) & (reg == "trending")
            act = f != 0
            n_active += int(act.sum())
            n_agree += int((act & situ & (f > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "mean unusual 60-bar move per case, long side (return minus coin's normal 60-bar drift)"
    thr = "mean > 0 with day-grouped t >= 2 to confirm; mean < 0 with t <= -2 to reject"
    sup_name = "mean unusual move of runs >= median run length minus that of shorter runs > 0"
    reading = ("Situation = down close after an up run of >=1 bars recomputed from prices on bars the detector labels "
               "'trending' (its profile vetoes give 'chop'), side long; cases = forecast rises of >= 2 points from the "
               "lowest long level since the last bet (reset at flat), first case per 60-bar grid cell of each window, "
               "needing close 60 bars later in the same window; drift = mean of non-overlapping 60-bar grid returns over "
               "all the coin's windows; run length = last_history_value at the case bar (price recount if missing); "
               "'runs at or above the median' uses the median over all cases.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are long bets on break bars "
                           "(down close after an up run) inside the rising calm profile."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        # normal drift: grid returns over all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            cnt = up_run_count(c)
            runv = pd.to_numeric(df[RUN_COL], errors="coerce").values if RUN_COL in df.columns else np.full(len(df), np.nan)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            low = 0.0
            seen_cells = set()
            for t in range(n):
                ft = f[t]
                if ft <= 0:
                    low = 0.0
                    continue
                if ft - low >= BAND:
                    low = ft
                    cell = t // H
                    if cell in seen_cells:
                        continue
                    seen_cells.add(cell)
                    if t + H >= n:
                        continue
                    if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                        continue
                    ret = c[t + H] / c[t] - 1.0
                    rl = runv[t] if np.isfinite(runv[t]) else cnt[t]
                    day = ts.iloc[t].floor("D") if pd.notna(ts.iloc[t]) else None
                    if day is None:
                        continue
                    rows.append({"coin": coin, "day": day, "u": ret - drift, "run": float(rl)})
                else:
                    low = min(low, ft)

    n_cases = len(rows)
    cs = pd.DataFrame(rows) if n_cases else pd.DataFrame(columns=["coin", "day", "u", "run"])
    n_days = int(cs["day"].nunique()) if n_cases else 0

    mean_u = float(cs["u"].mean()) if n_cases else None
    tval = None
    if n_cases >= 2 and n_days >= 2:
        dev = cs["u"] - mean_u
        sums = dev.groupby(cs["day"]).sum().values
        D = len(sums)
        var = (sums ** 2).sum() * D / (D - 1) / (n_cases ** 2)
        se = np.sqrt(var)
        tval = float(mean_u / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases:
        med = float(cs["run"].median())
        hi = cs.loc[cs["run"] >= med, "u"]
        lo = cs.loc[cs["run"] < med, "u"]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"distinct days with cases": n_days, "cases": int(n_cases)}
    main = {"name": main_name, "value": mean_u,
            "statistic": {"name": "t of the mean, cases grouped by day", "value": tval} if tval is not None else None,
            "threshold": thr}
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, fewer than the 30 a verdict needs."
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean unusual move above 0 with t >= 2 and the longer runs' mean above the shorter runs'."
    elif mean_u < 0 and tval <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2."
    elif mean_u > 0 and tval >= 2:
        status = "inconclusive"
        decided = "Confirming t with the supporting check failing (longer runs not above shorter runs)."
    else:
        status = "inconclusive"
        decided = "t between -2 and 2: neither the confirm nor the reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
