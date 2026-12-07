import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    PERIOD = 30
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 20

    # ---------- 1. Situation check: reclaimed prior 30-day low, long side ----------
    active_total = 0
    active_agree = 0
    active_undeterminable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            low = pd.to_numeric(d["low"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            prior_low = low.shift(1).rolling(PERIOD, min_periods=PERIOD).min()
            situ = (low < prior_low) & (close >= prior_low * (1 - 1e-12))
            known = prior_low.notna() & low.notna() & close.notna()
            act = fc != 0
            act_known = act & known
            active_undeterminable += int((act & ~known).sum())
            active_total += int(act_known.sum())
            active_agree += int((act_known & situ & (fc > 0)).sum())

    if active_total > 0:
        agreement = active_agree / active_total
    else:
        agreement = None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean unusual 5-bar move of the cases (return from signal close minus coin's normal 5-bar drift)"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading_base = (
        "The 30-day low is the lowest low of the 30 bars before the bar inside its window (bars without 30 prior bars "
        "in the window are left out of the situation check); cases are bets (forecast rises of at least 2 points on the "
        "long side from its lowest level since the last bet), the first per 5-bar grid cell of each window, kept only on "
        "bars whose regime_trend is falling and regime_agitation is agitated; the day-clustered t uses the G/(G-1) "
        "small-sample factor; minimum counts not reached give 'not observable'."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (
                f"Only {agreement:.1%} of the {active_total} active bars are long bars on a day that pierced and "
                "reclaimed the prior 30-day low, below the 90 % the plan's situation requires."
            ),
            "reading": reading_base,
        }

    # ---------- 2. Normal drift per coin (non-overlapping 5-bar grid, all windows) ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if len(rets) else np.nan

    # ---------- 3. Cases ----------
    cases = []  # (day, unusual, forecast)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(d["close"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            rt = d["regime_trend"].astype(str).values if "regime_trend" in d else np.array([""] * len(d))
            ra = d["regime_agitation"].astype(str).values if "regime_agitation" in d else np.array([""] * len(d))
            n = len(d)
            base = 0.0
            prev_pos = False
            bets = []
            for i in range(n):
                f = fc[i]
                if f > 0:
                    if not prev_pos:
                        base = 0.0
                    if f - base >= BAND:
                        bets.append(i)
                        base = f
                    else:
                        base = min(base, f)
                    prev_pos = True
                else:
                    base = 0.0
                    prev_pos = False
            seen_cells = set()
            for i in bets:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if not (rt[i] == "falling" and ra[i] == "agitated"):
                    continue
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                unusual = r - drift[coin]
                day = ts.iloc[i].strftime("%Y-%m-%d")
                cases.append((day, float(unusual), float(fc[i])))

    n_cases = len(cases)
    n_days = len(set(x[0] for x in cases))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_u = None
    t_val = None
    slope = None
    if n_cases > 0:
        u = np.array([x[1] for x in cases])
        f = np.array([x[2] for x in cases])
        days = np.array([x[0] for x in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby(days).sum().values
        G = len(dev)
        if G > 1:
            var = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_val = float(mean_u / se) if se > 0 else None
        if n_cases > 1 and np.std(f) > 0:
            slope = float(np.polyfit(f, u, 1)[0])

    slope_pass = None if slope is None else bool(slope > 0)
    if n_cases > 0 and slope is None:
        slope_pass = False

    main = {
        "name": main_name,
        "value": mean_u,
        "statistic": None if t_val is None else {"name": "day-clustered t of the mean", "value": t_val},
        "threshold": threshold,
    }
    support = {"name": "OLS slope of unusual 5-bar move on forecast at entry", "value": slope, "passed": slope_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (
            f"The plan's minimum of 30 cases on at least 20 distinct days is not reached "
            f"({n_cases} cases on {n_days} days)."
        )
    elif t_val is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and mean_u > 0:
        if slope_pass:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 and the slope on the forecast is above 0."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the slope of the unusual move on the forecast is at or below 0, which the plan calls inconclusive."
    elif t_val <= -2 and mean_u < 0:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
