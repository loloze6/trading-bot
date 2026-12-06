import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.scaled_fall.last_history_value"

    # ---------- 1. Situation check: the 5-day fall (raw scaled return < 0), on the short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # recompute from prices where the component is not recorded (inside the window only)
            r1 = close.pct_change()
            vol = r1.rolling(30).std()
            recomputed = (close / close.shift(5) - 1.0) / (vol * np.sqrt(5.0))
            raw = raw.where(raw.notna(), recomputed)
            active = fc != 0
            situation = raw < 0
            agree = active & situation & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    situation_check = {"agreement": agreement, "passed": passed}

    threshold_txt = "confirm: mean > 0 with t >= 2 (and supporting check > 0); reject: mean < 0 with t <= -2"
    main_name = "mean short-side 10-day excess return over holding, forecast < 0 grid bars"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars in the record." if agreement is None else
                           "Fewer than 90% of the bars with a non-zero forecast are short bars after a 5-day "
                           "swing-scaled fall (raw scaled_fall < 0), as the Fidelity's situation and side require."),
            "reading": "Situation taken as a raw scaled 5-day return below 0 with a negative forecast; regime not part of this check.",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (day, excess, |forecast|)
    for coin, wins in bars.items():
        # holding: coin's mean 10-day return over all its windows, non-overlapping grid
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                per_window.append((ts.iloc[i].floor("D"), r, fc[i]))
        if len(all_rets) == 0:
            continue
        mu = float(np.mean(all_rets))
        for day, r, f in per_window:
            if np.isfinite(f) and f < 0:
                cases.append((day, -(r - mu), abs(f)))

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "ex", "absf"])
        n_days = int(cdf["day"].nunique())
    else:
        cdf = pd.DataFrame(columns=["day", "ex", "absf"])
        n_days = 0

    counts = {"grid cases": int(n_cases), "grid cases on distinct days": int(n_days)}

    mean = None
    tval = None
    if n_cases > 0:
        mean = float(cdf["ex"].mean())
        if n_days >= 2:
            g = cdf.groupby("day").agg(s=("ex", "sum"), k=("ex", "size"))
            resid = g["s"] - g["k"] * mean
            var = (n_days / (n_days - 1.0)) * float((resid ** 2).sum())
            se = np.sqrt(var) / n_cases
            tval = float(mean / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = float(cdf["absf"].median())
        big = cdf.loc[cdf["absf"] > med, "ex"]
        small = cdf.loc[cdf["absf"] <= med, "ex"]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": main_name,
        "value": mean,
        "statistic": ({"name": "t of the mean, same-day cases summed as one (day-clustered)", "value": tval}
                      if tval is not None else None),
        "threshold": threshold_txt,
    }
    supporting = {"name": "larger-half minus smaller-half mean excess at median |forecast|",
                  "value": sup_val, "passed": sup_pass}
    reading = ("Holding is each coin's mean 10-day return on its non-overlapping grids of all windows; the t uses the "
               "mean over cases with a standard error from per-day summed deviations; the larger half is |forecast| "
               "strictly above the median and the smaller half at or below it.")

    if n_days < 30:
        return {"status": "not observable", "situation_check": situation_check, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": f"Only {n_days} grid cases on distinct days, fewer than the plan's minimum of 30.",
                "reading": reading}

    if mean is not None and tval is not None and mean > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        dec = "The mean is > 0 with t >= 2 and the larger falls are followed by larger further falls (difference > 0)."
    elif mean is not None and tval is not None and mean < 0 and tval <= -2:
        status = "rejected"
        dec = "The mean is < 0 with t <= -2: the falls are followed by rebounds against the coin's drift."
    elif mean is not None and tval is not None and mean > 0 and tval >= 2:
        status = "inconclusive"
        dec = "t >= 2 but the larger falls are not followed by larger further falls (supporting check failed)."
    else:
        status = "inconclusive"
        dec = "The t lies between -2 and 2 (or cannot be computed), meeting neither the confirm nor the reject rule."

    return {"status": status, "situation_check": situation_check, "main_measure": main,
            "supporting_check": supporting, "counts": counts, "decided_by": dec, "reading": reading}
