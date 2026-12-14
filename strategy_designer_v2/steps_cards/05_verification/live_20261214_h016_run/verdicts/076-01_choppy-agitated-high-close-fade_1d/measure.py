import numpy as np
import pandas as pd


def measure(bars):
    def to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            mx = np.nanmax(np.abs(s.astype(float).values)) if len(s) else 0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    active_total = 0
    active_agree = 0
    frames = []

    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            if "timestamp" in d.columns:
                d = d.sort_values("timestamp").reset_index(drop=True)
            h = pd.to_numeric(d["high"], errors="coerce").values.astype(float)
            l = pd.to_numeric(d["low"], errors="coerce").values.astype(float)
            c = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            f = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            rng = h - l
            with np.errstate(divide="ignore", invalid="ignore"):
                pos = np.where(rng > 0, 2.0 * (c - l) / rng - 1.0, np.nan)
            # situation check: close in upper half of the day's range, side short
            act = f != 0
            sit = np.isfinite(pos) & (pos > 0)
            active_total += int(act.sum())
            active_agree += int((act & sit & (f < 0)).sum())

            # next-bar return inside the window
            nxt = np.full(len(c), np.nan)
            if len(c) > 1:
                nxt[:-1] = c[1:] / c[:-1] - 1.0
            coin_rets.append(nxt[np.isfinite(nxt)])

            tr = d["regime_trend"].astype(str).str.strip().str.lower().values
            ag = d["regime_agitation"].astype(str).str.strip().str.lower().values
            ts = to_time(d["timestamp"])
            day = ts.dt.floor("D").astype("int64").values
            coin_rows.append(pd.DataFrame({
                "coin": coin, "window": wname, "f": f, "ret": nxt,
                "in_regime": (tr == "choppy") & (ag == "agitated"), "day": day,
            }))
        if not coin_rows:
            continue
        allr = np.concatenate(coin_rets) if coin_rets else np.array([])
        mu = float(np.mean(allr)) if len(allr) else np.nan
        cr = pd.concat(coin_rows, ignore_index=True)
        cr["mu"] = mu
        frames.append(cr)

    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = (agreement is not None) and (agreement >= 0.9)

    main_name = "|forecast|-weighted mean next-day short excess gain (vs coin mean daily return)"
    thr = "confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2"
    reading = ("Situation computed from prices as 2*(close-low)/(high-low)-1 > 0 with a short forecast; "
               "regime read as regime_trend=='choppy' and regime_agitation=='agitated'; the t is a day-clustered "
               "standard error of the weighted mean (weighted deviations summed per UTC day, J/(J-1) correction); "
               "thirds are the floor(n/3) cases with the largest and smallest |forecast| (stable sort), compared on "
               "unweighted means; a shortfall of the 100-case-day minimum is reported as 'not observable'.")

    if active_total > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(active_total)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with the close "
                           "in the upper half of the day's range, as the plan's situation requires."),
            "reading": reading,
        }

    if frames:
        allb = pd.concat(frames, ignore_index=True)
        cases = allb[(allb["f"] < 0) & allb["in_regime"] & np.isfinite(allb["ret"]) & np.isfinite(allb["mu"])].copy()
    else:
        cases = pd.DataFrame(columns=["f", "ret", "mu", "day"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct case days": n_days, "cases": n_cases}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": bool(passed or active_total == 0)}

    if n_days < 100:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The plan needs at least 100 distinct case days; the record has {n_days}.",
            "reading": reading,
        }

    x = (-(cases["ret"] - cases["mu"])).values.astype(float)
    w = np.abs(cases["f"].values.astype(float))
    sw = w.sum()
    m = float(np.sum(w * x) / sw)
    dev = pd.Series(w * (x - m)).groupby(cases["day"].values).sum().values
    J = len(dev)
    var = (J / (J - 1)) * np.sum(dev ** 2) / sw ** 2 if J > 1 else np.nan
    se = float(np.sqrt(var)) if np.isfinite(var) else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else float("nan")

    order = np.argsort(w, kind="mergesort")
    k = n_cases // 3
    if k >= 1:
        bottom = x[order[:k]].mean()
        top = x[order[-k:]].mean()
        diff = float(top - bottom)
        supp_pass = bool(diff > 0)
    else:
        diff = None
        supp_pass = None
    counts["cases per third"] = int(k)

    if np.isfinite(t) and m > 0 and t >= 2 and supp_pass:
        status = "confirmed"
        decided = "The weighted mean short excess gain is above 0 with t >= 2 and the top-minus-bottom-third check passes."
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean short excess gain is below 0 with t <= -2: high closes are followed by strength beyond the coin's drift."
    elif np.isfinite(t) and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check (top third minus bottom third above 0) fails."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or cannot be computed), meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {
            "name": main_name,
            "value": m,
            "statistic": {"name": "t of weighted mean, cases summed per day", "value": (t if np.isfinite(t) else None)},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean signed excess gain, top third minus bottom third by |forecast|",
            "value": diff,
            "passed": supp_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
