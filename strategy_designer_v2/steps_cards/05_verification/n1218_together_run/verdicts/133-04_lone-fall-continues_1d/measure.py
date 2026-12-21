import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    EPS = 1e-12

    fd_col = "debug_info.components.fall_depth.last_history_value"
    lf_col = "debug_info.components.lone_fall.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            own_ret_px = close / close.shift(3) - 1.0

            other_cols = [c for c in df.columns if c.startswith("other_close_")]
            fell = pd.Series(0.0, index=df.index)
            valid = pd.Series(0.0, index=df.index)
            for c in other_cols:
                oc = pd.to_numeric(df[c], errors="coerce")
                r = oc / oc.shift(3) - 1.0
                ok = r.notna()
                valid += ok.astype(float)
                fell += ((r < 0) & ok).astype(float)
            share_px = fell / valid.replace(0.0, np.nan)
            centred_px = share_px - 0.5

            if fd_col in df.columns:
                fd = pd.to_numeric(df[fd_col], errors="coerce")
                own = fd.where(fd.notna(), own_ret_px)
            else:
                own = own_ret_px
            if lf_col in df.columns:
                lf = pd.to_numeric(df[lf_col], errors="coerce")
                centred = lf.where(lf.notna(), centred_px)
            else:
                centred = centred_px

            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            situation = (own < 0) & (centred <= EPS)
            agree = active & situation & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {
                "name": "mean drift-adjusted 5-bar short return on grid bars with forecast < 0",
                "value": None, "statistic": None,
                "threshold": "mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject",
            },
            "supporting_check": None,
            "counts": {"independent grid cases": 0, "active bars": 0},
            "decided_by": "The forecast is never non-zero, so no case of the plan's situation exists and the 100 grid cases minimum is not reached.",
            "reading": "none",
        }

    agreement = n_agree / n_active
    passed = agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are short bars where the coin's 3-day return is below 0 and at most half of the other coins fell over the same 3 bars.",
            "reading": "Raw component values were used where recorded and recomputed from closes (own 3-bar return; share of other coins with a valid 3-bar return that fell, minus 0.5) where missing.",
        }

    # ---------- 2. Criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        all_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    coin_cases.append((r, abs(f), ts.iloc[i].floor("D")))
        if not all_grid_rets:
            continue
        drift = float(np.mean(all_grid_rets))
        for r, af, day in coin_cases:
            case_rows.append({"x": -(r - drift), "absf": af, "day": day})

    cases = pd.DataFrame(case_rows, columns=["x", "absf", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean = float(cases["x"].mean()) if n_cases else None
    t = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["x"] - mean
        day_sums = dev.groupby(cases["day"]).sum().values
        G = len(day_sums)
        var = (G / (G - 1.0)) * np.sum(day_sums ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        t = float(mean / se) if se > 0 else None

    slope = None
    if n_cases >= 2 and cases["absf"].nunique() > 1:
        slope = float(stats.linregress(cases["absf"].values, cases["x"].values).slope)
    slope_passed = None if slope is None else bool(slope > 0)

    main = {
        "name": "mean drift-adjusted 5-bar short return on grid bars with forecast < 0",
        "value": mean,
        "statistic": None if t is None else {"name": "t of the mean, cases of one day summed (day-clustered)", "value": t},
        "threshold": "mean > 0 with t >= 2 (and slope > 0) to confirm; mean < 0 with t <= -2 to reject",
    }
    support = {"name": "OLS slope of drift-adjusted short return on |forecast|", "value": slope, "passed": slope_passed}
    counts = {"independent grid cases": n_cases, "days with cases": n_days}
    reading = ("Grid = rows 0,5,10,... of each window with a full 5-bar return inside it; the coin's drift is the mean "
               "5-bar return over all grid bars of all its windows; the t uses a day-clustered standard error "
               "(deviations from the mean summed per UTC day, G/(G-1) correction); the plan's 'fewer than 100 is "
               "inconclusive' is applied as 'not observable' per the workflow's minimum-count rule.")

    situation = {"agreement": float(agreement), "passed": True}

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} independent grid cases, below the plan's minimum of 100."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and t >= 2:
        if slope_passed:
            status = "confirmed"
            decided = "The mean drift-adjusted short return is above 0 with t >= 2 and the slope on |forecast| is above 0."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the slope on |forecast| is at or below 0 (or undefined), which the plan rules inconclusive."
    elif mean < 0 and t <= -2:
        status = "rejected"
        decided = "The mean drift-adjusted short return is below 0 with t <= -2: lone falls reverse."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan rules inconclusive."

    return {
        "status": status,
        "situation_check": situation,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
