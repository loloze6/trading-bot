import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_DAYS = 30
    GAP = "debug_info.components.gap_s.last_history_value"
    BRD = "debug_info.components.breadth_s.last_history_value"
    MKT = "debug_info.components.fall_s.last_history_value"

    def _num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        return pd.Series(np.nan, index=df.index)

    def _recompute(df):
        # fallback only where the raw component values are not recorded
        cl = pd.to_numeric(df["close"], errors="coerce")
        own = np.log(cl / cl.shift(3))
        moves = [own]
        for k in range(1, 12):
            c = "other_close_%d" % k
            if c in df.columns:
                oc = pd.to_numeric(df[c], errors="coerce")
                moves.append(np.log(oc / oc.shift(3)))
        M = pd.concat(moves, axis=1)
        mkt = M.mean(axis=1, skipna=True)
        n = M.notna().sum(axis=1).replace(0, np.nan)
        brd = ((M > 0).sum(axis=1) - (M < 0).sum(axis=1)) / n
        gap = own - mkt
        return mkt, brd, gap

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = _num(df, "forecast")
            active = f.notna() & (f != 0)
            if not active.any():
                continue
            mkt = _num(df, MKT)
            brd = _num(df, BRD)
            gap = _num(df, GAP)
            if mkt.isna().any() or brd.isna().any() or gap.isna().any():
                rm, rb, rg = _recompute(df)
                mkt = mkt.fillna(rm)
                brd = brd.fillna(rb)
                gap = gap.fillna(rg)
            sit = (mkt < 0) & (brd < 0) & (gap > 0)
            ok = sit & (f < 0)
            n_active += int(active.sum())
            n_agree += int((ok & active).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean unusual 5-bar move per short case, sign flipped (short direction)"
    thr = "confirm: mean > 0 with t >= 2 (and supporting check passes); reject: mean < 0 with t <= -2"
    sup_name = "mean unusual move, top half of |forecast| minus bottom half > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"distinct days with cases": None, "cases": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars where the run's 3-bar average move is below 0, more coins fell than rose and the coin's 3-bar move exceeds the market's.",
            "reading": "Situation taken from the raw component values (mkt < 0, breadth < 0, gap > 0) with a short forecast; recomputed from closes only where not recorded.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (date, unusual, absf)
    for coin, wins in bars.items():
        # normal drift: mean 5-bar return on the grid of all the coin's windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(cl) - H, H):
                r = cl[p + H] / cl[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = _num(df, "forecast").to_numpy(dtype=float)
            cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            ref = 0.0
            on_short = False
            taken_cells = set()
            for t in range(n):
                ft = f[t]
                if not np.isfinite(ft) or ft >= 0:
                    on_short = False
                    ref = 0.0
                    continue
                if not on_short:
                    on_short = True
                    ref = 0.0
                if ref - ft >= BAND:
                    ref = ft
                    cell = t // H
                    if cell in taken_cells:
                        continue
                    taken_cells.add(cell)
                    if t + H >= n:
                        continue
                    r = cl[t + H] / cl[t] - 1.0
                    if not np.isfinite(r):
                        continue
                    cases.append((ts.iloc[t].date(), -(r - drift), abs(ft)))
                else:
                    ref = max(ref, ft)

    N = len(cases)
    days = sorted(set(c[0] for c in cases))
    D = len(days)
    counts = {"distinct days with cases": int(D), "cases": int(N)}

    mean_u = None
    tval = None
    if N > 0:
        u = np.array([c[1] for c in cases], dtype=float)
        mean_u = float(u.mean())
        if D >= 2:
            dev = pd.Series(u - mean_u, index=[c[0] for c in cases])
            S = dev.groupby(level=0).sum().to_numpy()
            var = np.sum(S ** 2) * D / (D - 1) / (N ** 2)
            se = np.sqrt(var)
            if se > 0:
                tval = float(mean_u / se)

    sup_val = None
    sup_pass = None
    if N >= 2:
        order = sorted(range(N), key=lambda i: (cases[i][2], i))
        h = N // 2
        bottom = [cases[i][1] for i in order[:h]]
        top = [cases[i][1] for i in order[N - h:]]
        sup_val = float(np.mean(top) - np.mean(bottom))
        sup_pass = bool(sup_val > 0)

    if D < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 distinct days with cases (%d), so the plan's minimum is not reached." % D
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean unusual move above 0 with t >= 2 and the top half of |forecast| has a larger mean unusual move than the bottom half."
        else:
            status = "inconclusive"
            decided = "Mean unusual move above 0 with t >= 2, but the supporting check fails, which the plan calls inconclusive."
    elif mean_u < 0 and tval <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2: the lagging coin rises relative to its drift."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if tval is None else {"name": "t of the mean, cases summed per day", "value": tval},
            "threshold": thr,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": "A case is the first short bet (forecast more negative by >= 2 points than its least-negative level since the last bet, reset at flat or a side change) in each 5-bar grid cell of its window, the drift is the coin's mean 5-bar grid return over all its windows, the halves are the floor(n/2) cases with the smallest and largest |forecast| (middle case dropped when n is odd), and fewer than 30 case days is reported as not observable per the minimum-count rule.",
    }
