import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.scaled_fall.last_history_value"
    H = 1

    # ---------- 1. Situation check: on active bars, the last day was a fall (raw > 0) and the side is long ----------
    n_active = 0
    n_agree = 0
    case_rows = []      # (day, forecast, next-day return, coin)
    coin_means = {}

    for coin, wins in bars.items():
        all_rets = []
        per_window = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            # one-bar return ending at t (inside the window), used if the raw value is missing
            prev_ret = close / close.shift(1) - 1.0
            # next-day return from t (inside the window)
            nxt = close.shift(-H) / close - 1.0
            all_rets.append(nxt.dropna().values)

            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)

            # situation: the day's fall, graded in std units (> 0 only on down days)
            fall = pd.Series(np.nan, index=d.index)
            has_raw = raw.notna()
            fall[has_raw] = (raw[has_raw] > 0).astype(float)
            no_raw = ~has_raw & prev_ret.notna()
            fall[no_raw] = (prev_ret[no_raw] < 0).astype(float)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (fall == 1.0) & (fc > 0)).sum())

            per_window.append((d, fc, nxt))
        if all_rets:
            allr = np.concatenate(all_rets) if len(all_rets) else np.array([])
            coin_means[coin] = float(np.mean(allr)) if len(allr) else np.nan
        else:
            coin_means[coin] = np.nan

        # ---------- cases: in-regime (agitated) bars with forecast > 0 ----------
        for d, fc, nxt in per_window:
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            agit = d["regime_agitation"].astype(str) == "agitated"
            sel = agit & fc.notna() & (fc > 0) & nxt.notna() & ts.notna()
            for i in np.where(sel.values)[0]:
                case_rows.append((ts.iloc[i].strftime("%Y-%m-%d"), float(fc.iloc[i]),
                                  float(nxt.iloc[i]), coin))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    threshold_txt = ("confirm if slope t >= 2 and mean excess return > 0; reject if slope t <= -2; "
                     "otherwise inconclusive; at least 150 cases on at least 80 distinct days")
    reading = ("Cases are bars with regime_agitation == 'agitated' and forecast > 0 and a next-day return inside "
               "the same window; the coin's mean daily return is over all its in-window close-to-close returns; "
               "'cases of the same day summed into one observation' is read as an OLS slope (with intercept) of excess "
               "return on forecast whose standard error sums the score (centred forecast x residual) per UTC day "
               "(day-clustered, G/(G-1) correction); the supporting check is the plain mean over all cases.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "slope of next-day excess return on forecast", "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars following a down day "
                           "(the plan's 'last day's fall' on the long side): the config's forecast does not follow "
                           "the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    if case_rows:
        cdf = pd.DataFrame(case_rows, columns=["day", "x", "r", "coin"])
        cdf["y"] = cdf["r"] - cdf["coin"].map(coin_means)
        cdf = cdf.dropna(subset=["y", "x"])
    else:
        cdf = pd.DataFrame(columns=["day", "x", "r", "coin", "y"])

    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    slope = None
    t = None
    mean_excess = float(cdf["y"].mean()) if n_cases else None
    if n_cases >= 3:
        x = cdf["x"].values.astype(float)
        y = cdf["y"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = float(y.mean() - b * x.mean())
            e = y - a - b * x
            g = pd.Series(xc * e).groupby(cdf["day"].values).sum().values
            G = len(g)
            if G > 1:
                V = float(np.sum(g ** 2)) / sxx ** 2 * G / (G - 1)
                if V > 0:
                    slope = b
                    t = float(b / np.sqrt(V))
            if slope is None:
                slope = b

    sup_pass = None if mean_excess is None else bool(mean_excess > 0)
    supporting = {"name": "mean excess next-day return over cases", "value": mean_excess, "passed": sup_pass}
    main = {"name": "slope of next-day excess return on forecast",
            "value": slope,
            "statistic": ({"name": "slope t, cases of one day summed", "value": t} if t is not None else None),
            "threshold": threshold_txt}

    if n_cases < 150 or n_days < 80:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (need 150) on {n_days} distinct days (need 80).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or a single day), so neither rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: the slope's t is 2 or more and the mean excess next-day return is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t is 2 or more but the mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
