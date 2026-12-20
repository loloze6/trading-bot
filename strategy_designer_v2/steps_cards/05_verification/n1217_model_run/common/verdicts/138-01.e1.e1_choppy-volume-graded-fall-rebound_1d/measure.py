import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    FC = "forecast"
    TREND = "regime_trend"

    # ---------- 1. Situation check: a down day (1-day close-to-close return < 0), long side ----------
    n_active = 0
    n_agree = 0
    n_active_undetermined = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d[FC], errors="coerce").fillna(0.0).values
            ret1 = np.full(len(d), np.nan)
            if len(d) > 1:
                ret1[1:] = close[1:] / close[:-1] - 1.0
            for i in range(len(d)):
                if fc[i] == 0:
                    continue
                if not np.isfinite(ret1[i]):
                    # first bar of a window: no previous close inside the window
                    n_active_undetermined += 1
                    continue
                n_active += 1
                if ret1[i] < 0 and fc[i] > 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Situation check uses the in-window close-to-close return (active first bars of a window, "
               "whose previous close is not in the window, are left out of the share); a case is a bar on "
               "positions 0,2,4,... of each window with forecast > 0, regime_trend == 'choppy', a 1-day return "
               "below 0 and close[t+2] in the same window; the coin's mean 2-day return is taken over all its "
               "grid bars of all windows; the slope's t is OLS with standard errors clustered by calendar day "
               "(CR1 correction); the top third is the cases whose forecast is at or above the 2/3 quantile of "
               "the cases' forecasts; the plan's 'fewer than 100 cases or 60 days' is applied as the minimum "
               "counts, giving 'not observable'.")

    main_name = "OLS slope of excess 2-day forward return on forecast, choppy down-day cases"
    threshold = "confirm: slope > 0 with t >= 2 and top-third mean excess > 0; reject: slope < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the active bars (forecast != 0) are down days with a positive "
                           "forecast: the config's positions do not follow the plan's down-day, long-only situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d[FC], errors="coerce").values
            trend = d[TREND].astype(str).values if TREND in d.columns else np.array([""] * len(d))
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                grid_rets.append(r)
                if i == 0:
                    continue
                r1 = close[i] / close[i - 1] - 1.0
                f = fc[i]
                if (np.isfinite(f) and f > 0 and trend[i] == "choppy"
                        and np.isfinite(r1) and r1 < 0):
                    coin_cases.append((f, r, ts.iloc[i].normalize()))
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for f, r, day in coin_cases:
            rows.append((coin, float(f), r - mu, day))

    n_cases = len(rows)
    days = [r[3] for r in rows]
    n_days = len(set(days))
    counts = {"independent cases": int(n_cases), "distinct days": int(n_days)}

    slope = None
    tstat = None
    top_mean = None
    if n_cases >= 3:
        x = np.array([r[1] for r in rows])
        y = np.array([r[2] for r in rows])
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = float(y.mean() - b * x.mean())
            e = y - a - b * x
            g = pd.Series(xc * e).groupby(pd.Series(days).astype(str).values).sum().values
            G = len(g)
            var = float(np.sum(g ** 2)) / sxx ** 2
            if G > 1 and n_cases > 2:
                var *= (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
            se = np.sqrt(var)
            slope = b
            tstat = float(b / se) if se > 0 else None
        q = np.quantile(x, 2.0 / 3.0)
        top = y[x >= q]
        if len(top) > 0:
            top_mean = float(np.mean(top))
        counts["top-third cases"] = int(len(top))

    sup_passed = None if top_mean is None else bool(top_mean > 0)
    main = {"name": main_name, "value": slope,
            "statistic": None if tstat is None else {"name": "OLS t, clustered by day", "value": tstat},
            "threshold": threshold}
    support = {"name": "mean excess 2-day return of top-third forecast cases",
               "value": top_mean, "passed": sup_passed}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan's minimum counts are not reached ({n_cases} cases, need 100; "
                   f"{n_days} distinct days, need 60).")
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in the forecast), so neither rule is met."
    elif slope > 0 and tstat >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the top-third cases have a mean excess return above 0."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope > 0 and tstat >= 2 and not sup_passed:
        status = "inconclusive"
        decided = "A positive slope with t >= 2 but a top-third mean excess not above 0 neither confirms nor rejects."
    else:
        status = "inconclusive"
        decided = "The slope has |t| < 2, which neither confirms nor rejects."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
