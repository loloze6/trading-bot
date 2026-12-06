import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.close_loc.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            hi = pd.to_numeric(d["high"], errors="coerce")
            lo = pd.to_numeric(d["low"], errors="coerce")
            cl = pd.to_numeric(d["close"], errors="coerce")
            price_upper = cl > (hi + lo) / 2.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                situation = np.where(raw.notna(), raw > 0, price_upper)
            else:
                situation = price_upper.values
            situation = np.asarray(situation, dtype=bool)
            active = (fc.notna() & (fc != 0)).values
            agree = active & situation & (fc < 0).values
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed_sit = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean next-day short-direction excess return over coin drift (day-clustered t)"
    main_thr = "confirm: mean > 0 with t >= 2 (and supporting check passes); reject: mean < 0 with t <= -2"
    sup_name = "upper minus lower |forecast| half mean short excess (Welch t > 0)"
    reading = ("Situation = raw close_loc > 0 (close above mid-range; prices used where the raw value is not recorded) "
               "on a short forecast; the coin's drift is the mean of all its within-window daily returns; "
               "the day-clustered t sums each day's deviations with a G/(G-1) correction; the median split puts "
               "|forecast| > median in the upper half and <= median in the lower; a day is the UTC date of the bar's timestamp; "
               "fewer than 30 distinct days is 'not observable' per the workflow's minimum-count rule.")

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with the close above "
                           "the day's mid-range, as the plan's Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin drift: mean daily return over all its windows (within windows only)
        all_r = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            cl = pd.to_numeric(d["close"], errors="coerce")
            r_next = cl.shift(-1) / cl - 1.0
            all_r.append(r_next.dropna().values)
            per_win.append((d, r_next))
        if not all_r:
            continue
        cat = np.concatenate(all_r)
        if len(cat) == 0:
            continue
        mu = float(np.mean(cat))
        for d, r_next in per_win:
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            mask = (fc < 0) & r_next.notna() & ts.notna()
            if not mask.any():
                continue
            ex = -(r_next[mask].values - mu)
            rows.append(pd.DataFrame({
                "excess": ex,
                "absf": np.abs(fc[mask].values),
                "day": ts[mask].dt.floor("D").values,
            }))

    if rows:
        cases = pd.concat(rows, ignore_index=True)
    else:
        cases = pd.DataFrame({"excess": [], "absf": [], "day": []})

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct days with short cases": n_days, "short cases": n_cases}

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t_main = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["excess"] - mean_ex
        g = dev.groupby(cases["day"]).sum().values
        G = len(g)
        var = (G / (G - 1)) * float(np.sum(g ** 2)) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_main = float(mean_ex / se)

    # supporting check
    sup_val = None
    sup_t = None
    sup_pass = None
    if n_cases >= 4:
        med = float(cases["absf"].median())
        up = cases.loc[cases["absf"] > med, "excess"].values
        lowr = cases.loc[cases["absf"] <= med, "excess"].values
        if len(up) >= 2 and len(lowr) >= 2:
            sup_val = float(np.mean(up) - np.mean(lowr))
            tt = stats.ttest_ind(up, lowr, equal_var=False)
            sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(sup_val > 0 and (sup_t is not None and sup_t > 0))
        else:
            sup_pass = False

    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": {"name": "day-clustered t of the mean", "value": t_main} if t_main is not None else None,
        "threshold": main_thr,
    }
    supporting = {"name": sup_name, "value": sup_val, "passed": sup_pass}
    if sup_t is not None:
        counts_sup_t = sup_t  # informative only, not returned as a count
    sit = {"agreement": agreement, "passed": True}

    if n_days < 30:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": main,
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": f"Only {n_days} distinct days with short cases, below the plan's minimum of 30.",
            "reading": reading,
        }

    if t_main is not None and mean_ex > 0 and t_main >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Main mean excess above 0 with t >= 2 and the near-high half falls more than the near-mid half."
        else:
            status = "inconclusive"
            decided = "Main t >= 2 but the near-high half does not fall more than the near-mid half."
    elif t_main is not None and mean_ex < 0 and t_main <= -2:
        status = "rejected"
        decided = "Main mean excess below 0 with t <= -2: high closes in this regime are followed by a next day stronger than drift."
    else:
        status = "inconclusive"
        decided = "Main t between -2 and +2 (or not computable), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
