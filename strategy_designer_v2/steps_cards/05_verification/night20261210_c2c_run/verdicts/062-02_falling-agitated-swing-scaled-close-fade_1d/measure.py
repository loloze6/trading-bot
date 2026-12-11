import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.close_off_mid.last_history_value"

    # ---------- 1. Situation check: close above the day's midpoint, on the short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            high = pd.to_numeric(df["high"], errors="coerce").values
            low = pd.to_numeric(df["low"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            # where the raw value is not recorded, recompute its sign from the prices
            above_px = close > (high + low) / 2.0
            situation = np.where(np.isnan(raw), above_px, raw > 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "t over days of the |forecast|-weighted, per-day summed short next-day excess return (regime bars, forecast < 0)"
    main_thr = "confirm: t >= 2 with larger-minus-smaller half > 0 and >= 100 short bars; reject: t <= -2"
    sup_name = "mean short excess return, |forecast| above median minus at or below median"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"short bars in the regime": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars are short bars with the close above the day's midpoint "
                           "(the plan's situation and side)" if n_active > 0 else
                           "The record has no active bar, so the forecast never takes the plan's situation."),
            "reading": "Situation taken as the raw component value > 0 (close above the midpoint), recomputed from prices where unrecorded; the side as forecast < 0.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin's mean daily return over all its windows together
        all_r = []
        per_win = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            nxt = np.full(len(close), np.nan)
            if len(close) > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0
            per_win[w] = nxt
            all_r.append(nxt[~np.isnan(nxt)])
        if not all_r:
            continue
        cat = np.concatenate(all_r)
        if len(cat) == 0:
            continue
        mu = float(np.mean(cat))
        for w, df in wins.items():
            if w not in per_win:
                continue
            nxt = per_win[w]
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").values
            mask = (rt == "falling") & (ra == "agitated") & (fc < 0) & ~np.isnan(nxt) & ~np.isnan(fc)
            for i in np.where(mask)[0]:
                rows.append((ts[i], coin, abs(float(fc[i])), -(float(nxt[i]) - mu)))

    n_short = len(rows)
    counts = {"short bars in the regime": n_short}

    if n_short == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": {"short bars in the regime": 0, "days": 0},
            "decided_by": "The plan's minimum of 100 short bars in the regime is not reached (0).",
            "reading": "Larger half = |forecast| strictly above the median, smaller half = at or below it; per-day value = sum over coins of |forecast| x short excess return.",
        }

    d = pd.DataFrame(rows, columns=["day", "coin", "absf", "ex"])
    d["wx"] = d["absf"] * d["ex"]
    daily = d.groupby("day")["wx"].sum()
    n_days = int(len(daily))
    counts["days"] = n_days
    mean_d = float(daily.mean())
    if n_days > 1:
        sd = float(daily.std(ddof=1))
        t = float(mean_d / (sd / np.sqrt(n_days))) if sd > 0 else None
    else:
        t = None

    med = float(d["absf"].median())
    big = d.loc[d["absf"] > med, "ex"]
    small = d.loc[d["absf"] <= med, "ex"]
    if len(big) > 0 and len(small) > 0:
        diff = float(big.mean() - small.mean())
        sup_pass = bool(diff > 0)
    else:
        diff = None
        sup_pass = False

    reading = ("Per-day value = sum over coins of |forecast| x short next-day excess return (coin mean over all its windows), t of its mean over days with a short bar; "
               "larger half = |forecast| strictly above the median, smaller half = at or below it, unweighted means; "
               "the plan's 'fewer than 100 short bars' is treated as a minimum count (not observable).")

    if n_short < 100:
        status = "not observable"
        decided = f"The plan's minimum of 100 short bars in the regime is not reached ({n_short})."
    elif t is None:
        status = "inconclusive"
        decided = "The main t cannot be computed (too few days or zero dispersion), so neither confirm nor reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Main t is 2 or more, the larger-minus-smaller half difference is above 0, with at least 100 short bars."
    elif t <= -2:
        status = "rejected"
        decided = "Main t is -2 or less: high, wide closes are followed by next-day rises beyond the drift."
    elif t >= 2:
        status = "inconclusive"
        decided = "Main t is 2 or more but the larger-minus-smaller half check fails."
    else:
        status = "inconclusive"
        decided = "Main t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_d,
                         "statistic": ({"name": "t of the mean over days", "value": t} if t is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
