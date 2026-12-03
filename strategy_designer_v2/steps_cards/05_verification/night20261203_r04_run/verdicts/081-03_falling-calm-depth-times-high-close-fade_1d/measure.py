import numpy as np
import pandas as pd


def measure(bars):
    FC = "forecast"
    RAW = "debug_info.components.high_close_decline.last_history_value"

    # ---------- 1. Situation check: upper-half close (loc >= 0.5), short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp")
            f = pd.to_numeric(d[FC], errors="coerce").fillna(0.0).values
            hi = pd.to_numeric(d["high"], errors="coerce").values
            lo = pd.to_numeric(d["low"], errors="coerce").values
            cl = pd.to_numeric(d["close"], errors="coerce").values
            rng = hi - lo
            with np.errstate(divide="ignore", invalid="ignore"):
                loc = np.where(rng > 0, (cl - lo) / rng, np.nan)
            active = f != 0
            situ = np.where(np.isnan(loc), False, loc >= 0.5)
            n_active += int(active.sum())
            n_agree += int((active & situ & (f < 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "abs(forecast)-weighted mean unusual next-day move in the short's direction"
    thr_words = "confirm: mean > 0 with t >= 2 (and supporting check passes); reject: mean < 0 with t <= -2"
    reading = ("Situation checked from prices as close location (close-low)/(high-low) >= 0.5 with a negative "
               "forecast (bars with high == low count as not in the situation); cases are bars with forecast < 0 "
               "that have a next close in the same window; the t clusters weighted deviations by UTC calendar day; "
               "the median split puts abs(forecast) strictly above the median in the larger half and the rest in the "
               "smaller half, with unweighted means; the plan's minimum counts (100 cases, 50 days) give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars whose close sits in the "
                           "upper half of the day's range, as the plan's Fidelity situation requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin's mean daily return over all its windows
        all_r = []
        coin_frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            cl = pd.to_numeric(d["close"], errors="coerce")
            r = cl.shift(-1) / cl - 1.0
            all_r.append(r.dropna().values)
            coin_frames.append((d, r))
        if not coin_frames:
            continue
        allr = np.concatenate(all_r) if all_r else np.array([])
        if len(allr) == 0:
            continue
        mu = float(np.mean(allr))
        for d, r in coin_frames:
            f = pd.to_numeric(d[FC], errors="coerce")
            ts = pd.to_datetime(d["timestamp"], utc=True)
            mask = (f < 0) & r.notna() & f.notna()
            for i in np.where(mask.values)[0]:
                rows.append({
                    "coin": coin,
                    "day": ts.iloc[i].strftime("%Y-%m-%d"),
                    "w": abs(float(f.iloc[i])),
                    "u": -(float(r.iloc[i]) - mu),
                })

    cases = pd.DataFrame(rows, columns=["coin", "day", "w", "u"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    m = None
    t = None
    if n_cases > 0 and cases["w"].sum() > 0:
        W = cases["w"].sum()
        m = float((cases["w"] * cases["u"]).sum() / W)
        dev = cases["w"] * (cases["u"] - m)
        per_day = dev.groupby(cases["day"]).sum()
        G = len(per_day)
        if G > 1:
            var = (per_day ** 2).sum() / (W ** 2) * G / (G - 1)
            se = float(np.sqrt(var))
            t = float(m / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = cases["w"].median()
        large = cases.loc[cases["w"] > med, "u"]
        small = cases.loc[cases["w"] <= med, "u"]
        if len(large) > 0 and len(small) > 0:
            sup_val = float(large.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {"name": main_name, "value": m,
            "statistic": {"name": "t of weighted mean, cases summed per day", "value": t} if t is not None else None,
            "threshold": thr_words}
    sup = {"name": "mean unusual move, larger minus smaller abs(forecast) half", "value": sup_val, "passed": sup_pass}
    sc = {"agreement": float(agreement) if agreement is not None else None, "passed": True}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (need 100) on {n_days} distinct days (need 50).")
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The weighted mean unusual move is above 0 with t >= 2 and the supporting check passes."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean unusual move is below 0 with t <= -2."
    elif m > 0 and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
