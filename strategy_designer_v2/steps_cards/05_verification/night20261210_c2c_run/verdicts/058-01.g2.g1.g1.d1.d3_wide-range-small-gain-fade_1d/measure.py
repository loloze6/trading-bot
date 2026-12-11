import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    FC = "forecast"

    def _t_of_mean(x):
        x = np.asarray(x, dtype=float)
        x = x[np.isfinite(x)]
        n = len(x)
        if n < 2:
            return None
        sd = np.std(x, ddof=1)
        if not np.isfinite(sd) or sd == 0:
            return None
        return float(np.mean(x) / (sd / np.sqrt(n)))

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the first up close after one or more down closes, i.e.
    # PriorDownRunOnUpCloseComponent >= 1. Recomputed from closes inside each window.
    # Expected side: short (outcome "price falls").
    n_active = 0
    n_agree = 0
    case_rows = []
    for coin, wins in bars.items():
        # The coin's mean daily return over all its windows together
        all_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce")
            nxt = c.shift(-1) / c - 1.0
            all_rets.append(nxt.dropna().values)
            prepared.append((w, d, c, nxt))
        if not prepared:
            continue
        cat = np.concatenate(all_rets) if all_rets else np.array([])
        mu = float(np.nanmean(cat)) if len(cat) else np.nan

        for w, d, c, nxt in prepared:
            f = pd.to_numeric(d[FC], errors="coerce").fillna(0.0)
            up = c > c.shift(1)
            prev_down = c.shift(1) < c.shift(2)
            situation = (up & prev_down).fillna(False)
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (f < 0)).sum())

            # Case bars: forecast below 0, on bars of the plan's regime (falling, agitated)
            rt = d["regime_trend"].astype(str) if "regime_trend" in d else pd.Series("", index=d.index)
            ra = d["regime_agitation"].astype(str) if "regime_agitation" in d else pd.Series("", index=d.index)
            in_reg = (rt == "falling") & (ra == "agitated")
            sel = (f < 0) & in_reg & nxt.notna()
            if not np.isfinite(mu):
                continue
            for i in np.where(sel.values)[0]:
                ts = pd.to_datetime(d["timestamp"].iloc[i], utc=True)
                case_rows.append({
                    "coin": coin,
                    "window": w,
                    "day": ts.normalize(),
                    "absf": abs(float(f.iloc[i])),
                    "x": -(float(nxt.iloc[i]) - mu),
                })

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90

    reading = ("Cases are forecast<0 bars that are also falling-agitated in the record's regime columns "
               "(the plan's Regime line), the coin's mean is over all next-day returns of all its windows, the t uses "
               "per-day summed deviations while the reported mean is per case, the top half of |forecast| is cases "
               "strictly above the median |forecast| (the rest is the bottom half), and the plan's '<40 case days' "
               "is applied as a minimum count giving 'not observable'.")

    main_name = "mean next-day short-side excess return per case (vs coin's all-window mean)"
    thr = "confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "case days": None},
            "decided_by": ("Fewer than 90% of non-zero forecast bars are short forecasts on a first up close "
                           "after a down close, as the Fidelity situation requires."),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["coin", "window", "day", "absf", "x"])
    n_cases = int(len(cases))
    if n_cases > 0:
        day_sums = cases.groupby("day")["x"].sum()
        n_days = int(len(day_sums))
    else:
        day_sums = pd.Series(dtype=float)
        n_days = 0

    main_mean = float(cases["x"].mean()) if n_cases > 0 else None
    main_t = _t_of_mean(day_sums.values) if n_days > 0 else None

    # Supporting check
    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = float(cases["absf"].median())
        top = cases.loc[cases["absf"] > med, "x"]
        bot = cases.loc[cases["absf"] <= med, "x"]
        if len(top) > 0 and len(bot) > 0:
            sup_val = float(top.mean() - bot.mean())
            sup_pass = bool(sup_val > 0)

    counts = {"case days": n_days, "cases": n_cases}

    if n_days < 40:
        status = "not observable"
        decided = f"Only {n_days} case days, fewer than the plan's minimum of 40 case days."
    elif main_mean is None or main_t is None:
        status = "inconclusive"
        decided = "The main t could not be computed, so neither the confirm nor the reject rule is met."
    elif main_mean > 0 and main_t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main mean is above 0 with t >= 2 and the top-half minus bottom-half difference is above 0."
        else:
            status = "inconclusive"
            decided = "The main t is >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif main_mean < 0 and main_t <= -2:
        status = "rejected"
        decided = "The main mean is below 0 with t <= -2: the coin rises the next day."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": main_mean,
            "statistic": ({"name": "t of the mean, same-day cases summed", "value": float(main_t)}
                          if main_t is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "top-half minus bottom-half |forecast| mean excess return",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
