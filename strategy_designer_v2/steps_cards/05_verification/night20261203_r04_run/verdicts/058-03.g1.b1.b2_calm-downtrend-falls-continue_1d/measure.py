import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.fall5.last_history_value"

    def to_ts(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            med = np.nanmedian(np.abs(v.values)) if len(v) else 0
            unit = "ms" if med > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True, errors="coerce")
        return pd.to_datetime(s, utc=True, errors="coerce")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            recomputed = close / close.shift(5) - 1.0
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc != 0
            n_active += int(active.sum())
            situ_short = (raw < 0) & (fc < 0)
            n_agree += int((active & situ_short).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "OLS slope of 3-bar excess return on forecast (cases: forecast<0, falling calm, 3-bar grid)"
    threshold = "confirm: slope t >= 2 with supporting check passing; reject: slope t <= -2"
    sup_name = "mean short-side excess return, -(excess), above 0"
    reading = ("The situation is a negative raw 5-day return (fall5 last_history_value, recomputed from closes "
               "where missing) with a short forecast; cases are grid bars (positions 0,3,6,... of each window) with "
               "forecast<0 and regime_trend=='falling' and regime_agitation=='calm' and a 3-bar forward return inside "
               "the window; the coin's mean 3-bar return is taken over all grid bars of all its windows; distinct days "
               "are UTC calendar dates of the case bars; the slope t is the ordinary OLS slope t of excess on forecast; "
               "the plan's 'fewer than the minimum counts' is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in the situation on the short side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars after a 5-day fall "
                           "with a short forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = to_ts(df["timestamp"])
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0 and tr[i] == "falling" and ag[i] == "calm":
                    t = ts.iloc[i]
                    day = t.strftime("%Y-%m-%d") if pd.notna(t) else None
                    coin_cases.append((f, r, day))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for f, r, day in coin_cases:
            case_rows.append((coin, f, r - mu, day))

    n_cases = len(case_rows)
    days = set(d for _, _, _, d in case_rows if d is not None)
    n_days = len(days)
    counts = {"grid cases": n_cases, "distinct days": n_days}

    slope = None
    t_slope = None
    sup_val = None
    if n_cases >= 3:
        x = np.array([c[1] for c in case_rows], dtype=float)
        y = np.array([c[2] for c in case_rows], dtype=float)
        if np.std(x) > 0:
            lr = stats.linregress(x, y)
            slope = float(lr.slope)
            t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
        sup_val = float(np.mean(-y))
    elif n_cases > 0:
        y = np.array([c[2] for c in case_rows], dtype=float)
        sup_val = float(np.mean(-y))

    sup_passed = None if sup_val is None else bool(sup_val > 0)

    main = {
        "name": main_name,
        "value": slope,
        "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
        "threshold": threshold,
    }
    sup = {"name": sup_name, "value": sup_val, "passed": sup_passed}

    if n_cases < 100 or n_days < 30:
        status = "not observable"
        decided = (f"The plan's minimum of 100 grid cases on at least 30 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no variation in the forecast), so neither the confirm nor the reject rule is met."
    elif t_slope >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The slope's t is 2 or more and the mean short-side excess return is above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope's t is 2 or more but the supporting check fails (inconclusive rule)."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: deeper 5-day falls are followed by higher excess returns (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
