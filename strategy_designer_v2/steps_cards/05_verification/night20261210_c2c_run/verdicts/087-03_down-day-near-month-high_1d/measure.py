import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    MIN_CASES = 100
    MIN_DAYS = 100
    FC = "forecast"
    RAW = "debug_info.components.near_high.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            o = pd.to_numeric(df["open"], errors="coerce").to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df[FC], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(df), np.nan)
            # BarBodySizeComponent(relative_to=open, form=drop) > 0  <=>  close below open
            with np.errstate(invalid="ignore", divide="ignore"):
                drop = (o - c) / o
            down_day = np.isfinite(drop) & (drop > 0)
            # the graded comparison: the 30-day closing-high proximity must be defined (recorded)
            prox_ok = np.isfinite(raw)
            situation = down_day & prox_ok
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (f < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    sit_passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of drift-adjusted 3-bar forward return on |forecast| (short bars, non-overlapping grid)"
    threshold = "confirm: slope < 0 with t <= -2 and supporting check passes; reject: slope > 0 with t >= +2; else inconclusive"
    reading_txt = ("Situation bars are bars closing below their open with the near_high proximity recorded, on the short side "
                   "(regime left to code); the coin's normal drift is its mean 3-bar return on the non-overlapping grids of all "
                   "its windows; 'cases of one day taken together' is read as a day-clustered (CR1) standard error for the slope; "
                   "independent cases are short-forecast grid bars with a 3-bar forward return inside the window, and days are their distinct UTC dates.")

    if agreement is not None and not sit_passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent cases": None, "days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are down days (close below open) "
                           "with a short forecast, as the plan's Fidelity situation and side require."),
            "reading": reading_txt,
        }

    # ---------- 2. Criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # normal drift of the coin: mean of non-overlapping 3-bar returns over all windows
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df[FC], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(c)
            grid = np.arange(0, n - H, H)  # positions 0, h, 2h, ... with t+h inside the window
            if len(grid) == 0:
                continue
            with np.errstate(invalid="ignore", divide="ignore"):
                r = c[grid + H] / c[grid] - 1.0
            all_rets.extend([v for v in r if np.isfinite(v)])
            per_window.append((grid, r, f, ts))
        if len(all_rets) == 0:
            continue
        drift = float(np.mean(all_rets))
        for grid, r, f, ts in per_window:
            for k, t in enumerate(grid):
                ft = f[t]
                if not np.isfinite(ft) or ft >= 0:
                    continue
                if not np.isfinite(r[k]):
                    continue
                if pd.isna(ts.iloc[t]):
                    continue
                xs.append(abs(float(ft)))
                ys.append(float(r[k]) - drift)
                days.append(ts.iloc[t].strftime("%Y-%m-%d"))

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days)))
    counts = {"independent cases": n_cases, "days": n_days}

    # supporting check: mean drift-adjusted return in the short's direction > 0
    if n_cases > 0:
        sup_val = float(np.mean(-y))
        sup_pass = bool(sup_val > 0)
    else:
        sup_val, sup_pass = None, None
    supporting = {"name": "mean drift-adjusted 3-bar return in the short's direction > 0",
                  "value": sup_val, "passed": sup_pass}

    # slope with day-clustered standard error
    slope, tstat = None, None
    if n_cases >= 3 and n_days >= 2 and np.var(x) > 0:
        X = np.column_stack([np.ones(n_cases), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        day_arr = np.asarray(days)
        uniq = np.unique(day_arr)
        meat = np.zeros((2, 2))
        for d in uniq:
            m = day_arr == d
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        G = len(uniq)
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t (day-clustered)", "value": tstat} if tstat is not None else None),
            "threshold": threshold}

    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": sit_passed}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": (f"The plan's minimum of {MIN_CASES} independent cases spread over {MIN_DAYS} days is not reached "
                               f"({n_cases} cases on {n_days} days)."),
                "reading": reading_txt}

    if tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in |forecast| or a degenerate error), so it is not outside -2..+2."
    elif slope < 0 and tstat <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "Confirm: the slope is negative with t <= -2 and the mean drift-adjusted return in the short's direction is above 0."
        else:
            status = "inconclusive"
            decided = "Inconclusive: a confirming slope (t <= -2) whose supporting check fails (mean short-direction drift-adjusted return not above 0)."
    elif slope > 0 and tstat >= 2:
        status = "rejected"
        decided = "Reject: the slope is positive with t >= +2."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t lies between -2 and +2."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": supporting, "counts": counts,
            "decided_by": decided, "reading": reading_txt}
