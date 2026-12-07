import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    LOOK = 30
    BAND = 2.0

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    n_uncomputable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            low = d["low"].astype(float)
            close = d["close"].astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            prior_low = low.shift(1).rolling(LOOK, min_periods=LOOK).min()
            situation = (low < prior_low) & (close >= prior_low)
            active = fc.notna() & (fc != 0)
            computable = prior_low.notna()
            n_uncomputable += int((active & ~computable).sum())
            act_c = active & computable
            n_active += int(act_c.sum())
            n_agree += int((act_c & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    reading_parts = [
        "the situation is the day's low strictly below the lowest low of the 30 prior bars of the same window with the close at or above it, active bars with under 30 prior bars in the window are left out of the agreement",
        "a case is a bet (forecast rising by at least 2 above its lowest positive level since the last bet, from 0 after a flat), counted once per non-overlapping 10-bar grid cell of its window (the first one), with its 10-bar return inside the window",
        "the baseline is every grid bar (positions 0, 10, 20, ... of each window) of every coin of the record whose regime_trend is falling and regime_agitation agitated",
        "the supporting split puts cases with forecast above the median in the upper half and the rest in the lower half",
        "a minimum count not reached gives not observable",
    ]
    reading = "; ".join(reading_parts) + "."

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a nonzero forecast are long bars where the day's low "
                           "pierced the prior 30-day low and the close reclaimed it, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    case_ret, case_fc, case_days = [], [], []
    base_ret = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            fwd = np.full(n, np.nan)
            if n > H:
                fwd[: n - H] = close[H:] / close[: n - H] - 1.0

            # bets
            ref = 0.0
            used_cells = set()
            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND:
                    ref = f
                    cell = i // H
                    if cell in used_cells:
                        continue
                    if np.isfinite(fwd[i]):
                        used_cells.add(cell)
                        case_ret.append(float(fwd[i]))
                        case_fc.append(float(f))
                        case_days.append(ts.iloc[i].strftime("%Y-%m-%d"))
                else:
                    ref = min(ref, f)

            # baseline
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            for i in range(0, n, H):
                if rt[i] == "falling" and ra[i] == "agitated" and np.isfinite(fwd[i]):
                    base_ret.append(float(fwd[i]))

    n_cases = len(case_ret)
    n_days = len(set(case_days))
    n_base = len(base_ret)
    counts = {"cases": n_cases, "distinct days": n_days, "baseline days": n_base}

    threshold = "cases minus baseline above 0 with Welch t >= 2 to confirm (with the supporting check); below 0 with t <= -2 to reject"
    main = {"name": "10-day return of cases minus falling-agitated baseline days",
            "value": None, "statistic": None, "threshold": threshold}
    sit = {"agreement": None if agreement is None else float(agreement), "passed": passed}

    if n_cases < 30 or n_days < 20:
        if n_cases >= 2 and n_base >= 2:
            diff = float(np.mean(case_ret) - np.mean(base_ret))
            t = stats.ttest_ind(case_ret, base_ret, equal_var=False).statistic
            main["value"] = diff
            main["statistic"] = {"name": "Welch t", "value": float(t) if np.isfinite(t) else None}
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": main,
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The plan needs at least 30 cases on at least 20 distinct days; the record has {n_cases} cases on {n_days} days.",
            "reading": reading,
        }

    if n_base < 2:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": main,
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 2 falling-agitated baseline grid days, so Welch's t cannot be computed.",
            "reading": reading,
        }

    case_arr = np.array(case_ret)
    base_arr = np.array(base_ret)
    diff = float(case_arr.mean() - base_arr.mean())
    t = float(stats.ttest_ind(case_arr, base_arr, equal_var=False).statistic)
    main["value"] = diff
    main["statistic"] = {"name": "Welch t", "value": t}

    fca = np.array(case_fc)
    med = float(np.median(fca))
    upper = case_arr[fca > med]
    lower = case_arr[fca <= med]
    if len(upper) > 0 and len(lower) > 0:
        sup_val = float(upper.mean() - lower.mean())
        sup_pass = bool(sup_val > 0)
    else:
        sup_val = None
        sup_pass = False
    sup = {"name": "upper-half minus lower-half mean 10-day return (split at median forecast)",
           "value": sup_val, "passed": sup_pass}

    if diff > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean difference is above 0 with Welch t >= 2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "Welch t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif diff < 0 and t <= -2:
        status = "rejected"
        decided = "The mean difference is below 0 with Welch t <= -2."
    else:
        status = "inconclusive"
        decided = "Welch t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
