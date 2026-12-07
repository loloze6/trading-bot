import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    RAW = "debug_info.components.climax_fade_speed.last_history_value"
    BASE = 20
    MULT = 2.0
    LAGS = range(1, 5)  # climax 1 to 4 days back

    def fnum(x):
        if x is None:
            return None
        try:
            x = float(x)
        except Exception:
            return None
        return None if not np.isfinite(x) else x

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            vol = pd.to_numeric(df["volume"], errors="coerce").to_numpy(float)
            low = pd.to_numeric(df["low"], errors="coerce").to_numpy(float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(float)
            raw = (pd.to_numeric(df[RAW], errors="coerce").to_numpy(float)
                   if RAW in df.columns else np.full(len(df), np.nan))
            n = len(df)
            # prior 20-day mean volume (bar k excluded), within the window
            prior = pd.Series(vol).shift(1).rolling(BASE, min_periods=BASE).mean().to_numpy()
            for t in range(n):
                if fc[t] == 0:
                    continue
                n_active += 1
                if fc[t] <= 0:
                    continue
                situ = False
                computable = True
                for lag in LAGS:
                    k = t - lag
                    if k < 0 or not np.isfinite(prior[k]):
                        computable = False
                        continue
                    if prior[k] > 0 and np.isfinite(vol[k]) and vol[k] >= MULT * prior[k]:
                        cl = close[k + 1:t + 1]
                        if np.all(np.isfinite(cl)) and np.all(cl >= low[k]):
                            situ = True
                            break
                if not situ and not computable:
                    # climax history before the recorded bars: use the component's raw value
                    if np.isfinite(raw[t]) and raw[t] > 0:
                        situ = True
                if situ:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean unusual 5-bar move over the bets (long)"
    threshold = "confirm: mean > 0 with t >= 2 (day-clustered) and upper-minus-lower > 0; reject: mean < 0 with t <= -2"
    reading = ("The situation is a day with volume >= 2x its prior 20-bar mean 1 to 4 bars back with every close since "
               "at or above that day's low, falling back to the component's raw value > 0 where the window's first bars "
               "lack the 20-bar history; a case is the first bet of each 5-bar grid cell (rise of the long forecast of "
               ">= 2 points from its lowest level since the last bet, from 0 after a flat); the upper half is cases with "
               "forecast above the median, the lower half at or below it; the t sums deviations per calendar day with a "
               "D/(D-1) correction; the minimum counts, when missed, give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": fnum(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars of the plan's situation "
                           "(a 2x-volume climax 1 to 4 days back with closes held above its low)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # normal drift per coin: mean 5-bar return on the non-overlapping grid of all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(float)
            for i in range(0, len(c) - H, H):
                r = c[i + H] / c[i] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, forecast, unusual)
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            ref = 0.0
            bets = []
            for t in range(n):
                f = fc[t]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND:
                    bets.append(t)
                    ref = f
                else:
                    ref = min(ref, f)
            seen = set()
            for t in bets:
                cell = t // H
                if cell in seen:
                    continue
                seen.add(cell)
                if t + H >= n:
                    continue
                r = c[t + H] / c[t] - 1.0
                d = drift.get(coin, np.nan)
                if not (np.isfinite(r) and np.isfinite(d)) or pd.isna(ts.iloc[t]):
                    continue
                cases.append((ts.iloc[t].strftime("%Y-%m-%d"), float(fc[t]), float(r - d)))

    n_cases = len(cases)
    days = sorted(set(x[0] for x in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_u = None
    t_stat = None
    if n_cases > 0:
        u = np.array([x[2] for x in cases])
        mean_u = float(u.mean())
        if n_days >= 2:
            dev = pd.Series(u - u.mean()).groupby([x[0] for x in cases]).sum().to_numpy()
            var = (dev ** 2).sum() / n_cases ** 2 * n_days / (n_days - 1)
            se = np.sqrt(var)
            t_stat = float(mean_u / se) if se > 0 else None

    diff = None
    if n_cases > 0:
        f = np.array([x[1] for x in cases])
        u = np.array([x[2] for x in cases])
        med = np.median(f)
        up, lo = u[f > med], u[f <= med]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())
    sup_pass = (diff is not None and diff > 0)

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = "The plan's minimum of 30 cases on at least 20 distinct days is not reached."
    elif mean_u is not None and t_stat is not None and mean_u > 0 and t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule: the mean unusual move is above 0 with t >= 2 and the upper-minus-lower difference is above 0."
    elif mean_u is not None and t_stat is not None and mean_u < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Reject rule: the mean unusual move is below 0 with t <= -2."
    elif mean_u is not None and t_stat is not None and mean_u > 0 and t_stat >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: a positive mean with t >= 2 but an upper-minus-lower difference of 0 or below (or not measurable)."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the t of the mean unusual move lies between -2 and 2 (or cannot be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": fnum(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": fnum(mean_u),
            "statistic": ({"name": "t of the mean, cases of one day taken together", "value": fnum(t_stat)}
                          if t_stat is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "upper-half minus lower-half mean unusual move (split at median forecast)",
            "value": fnum(diff),
            "passed": bool(sup_pass),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
