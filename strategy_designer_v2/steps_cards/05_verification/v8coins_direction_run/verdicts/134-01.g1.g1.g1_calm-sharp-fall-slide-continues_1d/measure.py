import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    FALL_TH = -2.0
    VOL_P = 20
    MIN_CASES = 30
    MIN_DAYS = 30

    def _get_comp(cell, cid, key="last_history_value"):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(cid)
        if isinstance(c, dict):
            v = c.get(key)
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _slide_raw(df):
        col = "debug_info.components.slide.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            return np.array([_get_comp(c, "slide") for c in df["debug_info.components"]], dtype=float)
        return np.full(len(df), np.nan)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_unverifiable = 0

    # ---------- 2. data for criterion ----------
    case_rows = []  # (day, |forecast|, excess)

    for coin, wins in bars.items():
        # coin mean 10-bar return over all windows, non-overlapping grid
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        coin_mean = float(np.mean(grid_rets)) if len(grid_rets) else np.nan

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)

            # detector component 'fall': 1-bar return lagged 2 bars, over the std of 1-bar returns (20 bars)
            r1 = close.pct_change()
            vol = r1.rolling(VOL_P, min_periods=VOL_P).std()
            fall = (r1 / vol).shift(2).to_numpy(dtype=float)

            # strategy component 'slide': 2-bar vol-scaled return; raw value recorded, else from prices
            slide = _slide_raw(df)
            r2 = (close / close.shift(2) - 1.0).to_numpy(dtype=float)
            slide = np.where(np.isfinite(slide), slide, r2)

            for i in range(n):
                if fc[i] != 0:
                    n_active += 1
                    if not np.isfinite(fall[i]) or not np.isfinite(slide[i]):
                        n_unverifiable += 1
                        continue
                    situ = (fall[i] <= FALL_TH) and (slide[i] < 0)
                    if situ and fc[i] < 0:
                        n_agree += 1

            cv = close.to_numpy(dtype=float)
            for i in range(n):
                if fc[i] < 0:
                    if i + H < n and np.isfinite(cv[i]) and np.isfinite(cv[i + H]) and cv[i] > 0 and np.isfinite(coin_mean):
                        r = cv[i + H] / cv[i] - 1.0
                        ex = -(r - coin_mean)
                        case_rows.append((ts.iloc[i].normalize(), abs(fc[i]), ex))

    n_checkable = n_active - n_unverifiable
    agreement = (n_agree / n_checkable) if n_checkable > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("The situation is checked on active bars where the lagged fall (1-bar return two bars back over the "
               "20-bar std of daily returns, recomputed from closes inside the window) and the slide (recorded raw "
               "value, else the 2-bar return) exist, every bar with forecast below 0 is a case (no grid, as the plan "
               "says 'each case'), the coin's mean 10-bar return is taken on the non-overlapping grid of all its "
               "windows, the weighted mean's t clusters the weighted deviations by UTC day, and the plan's "
               "'fewer cases' minimum is reported as not observable.")

    main_name = "|forecast|-weighted mean short-side 10-bar excess return"
    threshold = "confirm: mean > 0 with t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "checkable active bars": int(n_checkable)},
            "decided_by": ("Fewer than 90 % of the active bars are short bars two days after a fall of 2 usual daily "
                           "moves or more with the close still below the fall day's close"
                           + (" (no active bar could be checked)" if agreement is None else "") + "."),
            "reading": reading,
        }

    # ---------- criterion ----------
    if case_rows:
        cdf = pd.DataFrame(case_rows, columns=["day", "w", "x"])
    else:
        cdf = pd.DataFrame(columns=["day", "w", "x"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_w = None
    t_val = None
    rho = None
    if n_cases > 0 and cdf["w"].sum() > 0:
        w = cdf["w"].to_numpy(dtype=float)
        x = cdf["x"].to_numpy(dtype=float)
        sw = w.sum()
        mean_w = float((w * x).sum() / sw)
        cdf["dev"] = w * (x - mean_w)
        D = cdf.groupby("day")["dev"].sum().to_numpy(dtype=float)
        G = len(D)
        if G > 1:
            var = (G / (G - 1.0)) * float((D ** 2).sum()) / (sw ** 2)
            se = np.sqrt(var)
            t_val = float(mean_w / se) if se > 0 else None
        if n_cases > 2 and np.std(w) > 0 and np.std(x) > 0:
            rho = float(stats.spearmanr(w, x).correlation)

    sup_passed = None if rho is None else bool(rho > 0)

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of {MIN_CASES} cases on {MIN_DAYS} distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_val is None or mean_w is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_w > 0 and t_val >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The weighted mean short-side excess is above 0 with t of 2 or more and the rank correlation is above 0."
        else:
            status = "inconclusive"
            decided = "A t of 2 or more with a rank correlation at or below 0 is inconclusive."
    elif mean_w < 0 and t_val <= -2:
        status = "rejected"
        decided = "The weighted mean short-side excess is below 0 with t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_w,
            "statistic": None if t_val is None else {"name": "t of the weighted mean, cases summed per day", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "Spearman of |forecast| vs short-side excess", "value": rho, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
