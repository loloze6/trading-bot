import numpy as np
import pandas as pd


def measure(bars):
    H = 48
    BAND = 2.0
    RAW = "debug_info.components.heavy_fall.last_history_value"
    MIN_CASES = 100
    MIN_DAYS = 50

    # ---------- 1. Situation check: a 24-hour fall (raw value < 0), long side ----------
    active_total = 0
    active_agree = 0
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys(), key=lambda s: int(str(s).lstrip("w") or 0)):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            # fallback when the component is not recorded: 24-bar return inside the window
            ret24 = np.full(len(df), np.nan)
            if len(df) > 24:
                ret24[24:] = close[24:] / close[:-24] - 1.0
            sit = np.where(np.isnan(raw), ret24 < 0, raw < 0)
            act = fc != 0
            active_total += int(act.sum())
            active_agree += int((act & sit & (fc > 0)).sum())

    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = agreement is not None and agreement >= 0.90
    threshold_words = ("mean unusual move > 0 with t >= 2 (and top fifth exceeds the rest) confirms; "
                       "mean < 0 with t <= -2 rejects; at least 100 cases over at least 50 distinct days")
    main_name = "mean 48-bar unusual move per case (return minus coin's normal 48-bar drift)"
    sup_name = "mean unusual move, top fifth of forecast size minus the other cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_words},
            "supporting_check": None,
            "counts": {"active bars": int(active_total)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars after a 24-hour fall "
                           "(raw component value below 0), as the plan's situation and side require."
                           if active_total > 0 else "The forecast is never non-zero, so no bar shows the plan's situation."),
            "reading": "The situation is a negative raw component value (its sign is the 24-hour return's sign, the volume ratio being positive), with the 24-bar return from prices when the component is not recorded.",
        }

    # ---------- 2. Cases and drift ----------
    rows = []
    for coin in sorted(bars.keys()):
        drift_samples = []
        coin_cases = []
        for w in sorted(bars[coin].keys(), key=lambda s: int(str(s).lstrip("w") or 0)):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            # normal drift samples: grid positions 0, H, 2H, ...
            for p in range(0, n - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    drift_samples.append(r)
            # bets: rise of the long forecast of at least BAND from its lowest level since the last bet
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND:
                    bet[i] = True
                    ref = f
                else:
                    ref = min(ref, f)
            # one case per 48-bar grid cell: the first bet in the cell
            seen = set()
            for i in np.nonzero(bet)[0]:
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= n:
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                coin_cases.append((r, float(fc[i]), ts.iloc[i].floor("D")))
        if not coin_cases:
            continue
        drift = float(np.mean(drift_samples)) if drift_samples else np.nan
        if not np.isfinite(drift):
            continue
        for r, f, d in coin_cases:
            rows.append({"coin": coin, "unusual": r - drift, "fc": f, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "unusual", "fc", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}
    reading = ("A case is the workflow's bet (a rise of the long forecast of at least 2 points from its lowest level "
               "since the last bet), the first one in each 48-bar grid cell counted from each window's first row, "
               "kept only when its 48-bar return stays inside the window; the drift is the coin's mean 48-bar return on "
               "that grid over all its windows; the t pools deviations per UTC day of the signal bar (clustered standard "
               "error with G/(G-1) correction); the top fifth is the cases whose forecast is at or above the 80th "
               "percentile of case forecasts; the minimum counts make the status 'not observable' when not reached.")

    mean_u = float(cases["unusual"].mean()) if n_cases else None
    t = None
    if n_cases >= 2:
        e = cases["unusual"].values - mean_u
        g = pd.Series(e).groupby(cases["day"].values).sum().values
        G = len(g)
        if G >= 2:
            var = (G / (G - 1.0)) * np.sum(g ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t = float(mean_u / se) if se > 0 else None

    diff = None
    sup_pass = None
    if n_cases >= 2:
        q = float(np.quantile(cases["fc"].values, 0.8))
        top = cases["fc"] >= q
        if top.any() and (~top).any():
            diff = float(cases.loc[top, "unusual"].mean() - cases.loc[~top, "unusual"].mean())
            sup_pass = bool(diff > 0)
        else:
            sup_pass = False
        counts["top-fifth cases"] = int(top.sum())

    main = {"name": main_name, "value": mean_u,
            "statistic": None if t is None else {"name": "t of the mean, same-day cases pooled", "value": t},
            "threshold": threshold_words}
    support = {"name": sup_name, "value": diff, "passed": sup_pass}
    sc = {"agreement": float(agreement), "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": support, "counts": counts,
                "decided_by": f"The plan's minimum of 100 cases over at least 50 distinct days is not reached ({n_cases} cases over {n_days} days).",
                "reading": reading}

    if t is not None and mean_u > 0 and t >= 2:
        if sup_pass:
            status, why = "confirmed", "The mean unusual move is positive with t >= 2 and the top-fifth cases exceed the rest."
        else:
            status, why = "inconclusive", "A positive t >= 2 where the top-fifth cases do not exceed the rest is inconclusive."
    elif t is not None and mean_u < 0 and t <= -2:
        status, why = "rejected", "The mean unusual move is negative with t <= -2."
    else:
        status, why = "inconclusive", "The t lies between -2 and 2, which the plan calls inconclusive."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": support, "counts": counts,
            "decided_by": why, "reading": reading}
