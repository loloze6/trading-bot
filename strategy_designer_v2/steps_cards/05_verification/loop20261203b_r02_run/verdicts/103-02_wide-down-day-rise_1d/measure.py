import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30
    RAW_COL = "debug_info.components.wide_day.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float)
            f = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            ret1 = close / close.shift(1) - 1.0  # inside the window only
            rng_abs = (d["high"].astype(float) - d["low"].astype(float))
            rng_fallback = rng_abs / rng_abs.rolling(21, min_periods=21).mean() - 1.0
            if RAW_COL in d.columns:
                raw = pd.to_numeric(d[RAW_COL], errors="coerce")
                raw = raw.where(raw.notna(), rng_fallback)
            else:
                raw = rng_fallback
            active = f != 0
            for i in np.where(active.values)[0]:
                r = ret1.iloc[i]
                x = raw.iloc[i]
                if pd.isna(r) or pd.isna(x):
                    continue  # situation cannot be evaluated on this bar
                n_active += 1
                if (r < 0) and (x > 0) and (f.iloc[i] > 0):
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("The situation is checked on active bars where the 1-day return (prior close in the same window) "
               "and the range expansion (recorded wide_day raw value, recomputed from high-low over 21 bars when missing) "
               "can be evaluated; a case is the first bet (forecast rise of at least 2 points on its side from its lowest "
               "level since the last bet) in each 5-bar grid cell of each window, its excess return is its 5-bar return "
               "minus the coin's mean 5-bar return on the non-overlapping grid of all its windows, the t clusters cases "
               "by calendar day, the slope is OLS of excess return on the forecast at the case, and unmet minimum counts "
               "give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of active bars are long bars on a down day (1-day return below 0) with a range "
                           "above its 21-bar mean, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin holding mean 5-bar return over all windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).values
            for p in range(0, len(c) - H, H):
                if c[p] > 0 and np.isfinite(c[p]) and np.isfinite(c[p + H]):
                    rets.append(c[p + H] / c[p] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (excess, forecast, day)
    for coin, wins in bars.items():
        mu = coin_mean.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            c = d["close"].astype(float).values
            f = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            side = 0
            low = 0.0
            bet_bars = []
            for i in range(n):
                s = 1 if f[i] > 0 else (-1 if f[i] < 0 else 0)
                if s == 0:
                    side = 0
                    low = 0.0
                    continue
                mag = abs(f[i])
                if s != side:
                    side = s
                    low = 0.0
                if mag - low >= BAND:
                    bet_bars.append((i, s))
                    low = mag
                else:
                    low = min(low, mag)
            seen_cells = set()
            for i, s in bet_bars:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if s <= 0:
                    continue  # long-only idea: only long bets are cases
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                ex = (c[i + H] / c[i] - 1.0) - mu
                cases.append((float(ex), float(f[i]), ts.iloc[i].normalize()))

    n_cases = len(cases)
    n_days = len(set(cc[2] for cc in cases))
    counts = {"cases": int(n_cases), "different days": int(n_days)}

    mean_ex = None
    t_val = None
    slope = None
    if n_cases > 0:
        ex = np.array([cc[0] for cc in cases])
        fc = np.array([cc[1] for cc in cases])
        days = pd.Series([cc[2] for cc in cases])
        m = float(ex.mean())
        mean_ex = m
        dev = pd.Series(ex - m)
        summed = dev.groupby(days.values).sum().values
        G = len(summed)
        if G > 1:
            var_mean = (G / (G - 1.0)) * float(np.sum(summed ** 2)) / (n_cases ** 2)
            if var_mean > 0:
                t_val = float(m / np.sqrt(var_mean))
        if n_cases > 2 and np.var(fc) > 0:
            slope = float(np.polyfit(fc, ex, 1)[0])

    slope_passed = None if slope is None else bool(slope > 0)

    main = {
        "name": "mean excess 5-bar return of the cases over holding",
        "value": mean_ex,
        "statistic": ({"name": "t of the mean, cases of one day as one", "value": t_val}
                      if t_val is not None else None),
        "threshold": "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; else inconclusive",
    }
    support = {"name": "slope of 5-bar excess return on forecast size", "value": slope, "passed": slope_passed}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided_by = (f"The plan needs at least {MIN_CASES} cases on at least {MIN_DAYS} different days; "
                      f"the record has {n_cases} cases on {n_days} days.")
    elif t_val is None:
        status = "inconclusive"
        decided_by = "The t of the mean excess return could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_val >= 2:
        if slope_passed:
            status = "confirmed"
            decided_by = "The mean excess 5-bar return is positive with t >= 2 and the slope on forecast size is above 0."
        else:
            status = "inconclusive"
            decided_by = "t >= 2 but the slope on forecast size is at or below 0 (or not computable): inconclusive by the plan."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided_by = "The mean excess 5-bar return is negative with t <= -2."
    else:
        status = "inconclusive"
        decided_by = "The t of the mean excess 5-bar return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
