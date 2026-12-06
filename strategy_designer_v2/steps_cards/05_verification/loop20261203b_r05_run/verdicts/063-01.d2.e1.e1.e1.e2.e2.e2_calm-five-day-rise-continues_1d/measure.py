import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.scaled_rise_5d.last_history_value"
    POST = "debug_info.components.scaled_rise_5d.post_pipeline_value"

    # ---------- 1. Situation check ----------
    # Situation: a coin's 5-day rise in its usual daily swing (raw value > 0); side long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # Recompute the raw value from prices where it is not recorded.
            r1 = close.pct_change()
            vol = r1.rolling(20, min_periods=20).std()
            rec = (close / close.shift(H) - 1) / vol * np.sqrt(H)
            raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & (raw > 0)
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.9

    main_name = "slope of 5-bar excess return on forecast (post_pipeline_value), day-clustered"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; min 100 cases on 60 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars after a positive "
                          "swing-scaled 5-day rise, as the plan's situation requires.",
            "reading": "Situation taken as the raw VolatilityScaledReturnComponent value above 0 with a positive "
                       "forecast; raw recomputed from closes where not recorded.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        all_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            post = (pd.to_numeric(df[POST], errors="coerce").values
                    if POST in df.columns else np.full(n, np.nan))
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H])) or close[i] == 0:
                    continue
                ret = close[i + H] / close[i] - 1
                all_grid_rets.append(ret)
                if (np.isfinite(fc[i]) and fc[i] > 0 and trend[i] == "rising" and agit[i] == "calm"
                        and np.isfinite(post[i])):
                    coin_cases.append((ret, float(post[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        if not all_grid_rets:
            continue
        drift = float(np.mean(all_grid_rets))
        for ret, x, day in coin_cases:
            rows.append((ret - drift, x, day))

    n_cases = len(rows)
    days = sorted(set(r[2] for r in rows))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    reading = ("Cases are grid bars (positions 0,5,10,... of each window) with forecast > 0, regime_trend 'rising' and "
               "regime_agitation 'calm' and a full 5-bar forward return in the window; the coin's drift is the mean "
               "5-bar grid return over all its windows; 'cases on the same day combined' is read as an OLS slope with "
               "a day-clustered (CR1) standard error; the plan's 'fewer than 100 cases / 60 days' is reported as not "
               "observable per the workflow's minimum-count rule.")

    slope = None
    tval = None
    if n_cases >= 3:
        y = np.array([r[0] for r in rows], dtype=float)
        x = np.array([r[1] for r in rows], dtype=float)
        d = np.array([r[2] for r in rows])
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            slope = float(np.sum(xc * (y - y.mean())) / sxx)
            intercept = y.mean() - slope * x.mean()
            resid = y - intercept - slope * x
            s = pd.Series(xc * resid).groupby(d).sum().values
            G = len(s)
            meat = float(np.sum(s ** 2))
            if G > 1 and n_cases > 2:
                corr = (G / (G - 1)) * ((n_cases - 1) / (n_cases - 2))
            else:
                corr = 1.0
            var = corr * meat / sxx ** 2
            if var > 0:
                tval = float(slope / np.sqrt(var))

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "t (day-clustered)", "value": tval} if tval is not None else None),
            "threshold": threshold}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"Minimum not reached: {n_cases} cases (need 100) on {n_days} distinct days (need 60).")
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no variation in the forecast or residuals)."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "Confirm rule met: positive slope with t >= 2 from at least 100 cases on at least 60 days."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject rule met: negative slope with t <= -2 from at least 100 cases on at least 60 days."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule met: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
