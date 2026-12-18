import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    THR = -2.0
    TOL = 0.05  # tolerance on the -2 threshold for the recomputed situation (std/return conventions)
    MIN_CASES = 30

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. situation check ----------
    n_active_checkable = 0
    n_agree = 0
    n_active_total = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = _num(df["close"]).astype(float)
            f = _num(df["forecast"]).fillna(0.0).astype(float)
            r_s = c.pct_change()
            r_l = np.log(c).diff()
            zs = []
            for r in (r_s, r_l):
                for ddof in (1, 0):
                    sd_incl = r.rolling(20, min_periods=20).std(ddof=ddof)
                    sd_excl = sd_incl.shift(1)
                    for sd in (sd_incl, sd_excl):
                        z = (r / sd.replace(0, np.nan)).shift(2)
                        zs.append(z)
            zmat = pd.concat(zs, axis=1)
            checkable = zmat.notna().any(axis=1)
            sit = (zmat <= THR + TOL).any(axis=1)
            active = f != 0
            n_active_total += int(active.sum())
            m = active & checkable
            n_active_checkable += int(m.sum())
            n_agree += int((m & sit & (f < 0)).sum())

    if n_active_checkable > 0:
        agreement = n_agree / n_active_checkable
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    reading = ("The situation is recomputed inside each window as the bar t-2 one-day return over the std of the 20 "
               "returns ending on it (simple or log, ddof 1 or 0, with a 0.05 tolerance on -2), active bars whose t-2 "
               "lacks 20 returns of history in the window are left out of the agreement, and the side checked is "
               "forecast < 0; cases are bars with forecast <= -2, taken once per 10-bar grid cell of each window "
               "(the first case in the cell, as the workflow's case definition), weighted by |forecast|, with no "
               "calm filter beyond the record's own, and the plan's 'fewer than 30 cases' is applied as the minimum count.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active_total), "active bars checkable": int(n_active_checkable)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars two days after a "
                           "one-day fall of at most -2 usual daily moves, as the plan's Fidelity situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin drift: mean non-overlapping 10-bar return over all its windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = _num(df["close"]).astype(float).values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = _num(df["close"]).astype(float).values
            f = _num(df["forecast"]).fillna(0.0).astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            seen_cells = set()
            for i in range(n):
                if not (f[i] <= -2.0):
                    continue
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                ret = c[i + H] / c[i] - 1.0
                x = -(ret - drift)
                day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                rows.append((coin, w, day, abs(f[i]), x))

    n_cases = len(rows)
    days = set(r[2] for r in rows)
    n_days = len(days)
    counts = {"cases": int(n_cases), "days with cases": int(n_days)}

    mm_name = "forecast-weighted mean short-direction excess 10-bar return"
    thr_txt = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"

    value = None
    t = None
    slope = None
    if n_cases > 0:
        wts = np.array([r[3] for r in rows], float)
        xs = np.array([r[4] for r in rows], float)
        sw = wts.sum()
        value = float((wts * xs).sum() / sw) if sw > 0 else None
        if value is not None and n_days >= 2:
            dev = pd.Series(wts * (xs - value))
            dsum = dev.groupby([str(r[2]) for r in rows]).sum().values
            k = len(dsum)
            var = (dsum ** 2).sum() * k / (k - 1)
            se = np.sqrt(var) / sw
            t = float(value / se) if se > 0 else None
        if n_cases >= 2 and np.var(wts) > 0:
            slope = float(np.polyfit(wts, xs, 1)[0])

    slope_pass = None if slope is None else bool(slope > 0)
    main = {"name": mm_name, "value": value,
            "statistic": None if t is None else {"name": "t of the weighted mean, cases summed per day", "value": t},
            "threshold": thr_txt}
    supp = {"name": "OLS slope of excess fall on |forecast|", "value": slope, "passed": slope_pass}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} cases, below the plan's minimum of 30 cases."
    elif value is None or t is None:
        status = "inconclusive"
        decided = "The t-statistic could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and t >= 2 and slope_pass:
        status = "confirmed"
        decided = "The weighted mean excess fall is above 0 with t >= 2 and the slope on the forecast size is above 0."
    elif value > 0 and t >= 2:
        status = "inconclusive"
        decided = "The main measure meets the confirm rule but the slope is not above 0, which the plan calls inconclusive."
    elif value < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean excess fall is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
