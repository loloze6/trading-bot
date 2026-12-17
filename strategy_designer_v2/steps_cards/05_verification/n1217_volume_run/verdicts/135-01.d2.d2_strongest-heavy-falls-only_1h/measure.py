import numpy as np
import pandas as pd

RAW = "debug_info.components.heavy_fall.last_history_value"
H = 48
PERIOD = 24


def _ts(df):
    return pd.to_datetime(df["timestamp"], utc=True, errors="coerce")


def measure(bars):
    # ---------------- 1. Situation check ----------------
    active_n = 0
    agree_n = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            # fallback where the raw value is not recorded: sign of the 24h return in the window
            ret24 = np.full(len(df), np.nan)
            if len(df) > PERIOD:
                ret24[PERIOD:] = close[PERIOD:] / close[:-PERIOD] - 1.0
            fall = np.where(np.isnan(raw), ret24 < 0, raw < 0)
            act = (fc.fillna(0).values != 0)
            active_n += int(act.sum())
            agree_n += int((act & fall & (fc.fillna(0).values > 0)).sum())

    agreement = float(agree_n / active_n) if active_n > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "forecast-weighted mean excess 48-bar return over the coin's mean 48-bar return"
    threshold = "confirm: > 0 with t >= 2 (and top-minus-bottom third > 0); reject: < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the active bars are long bars after a 24h fall "
                           "(raw component < 0, forecast > 0)" if active_n > 0
                           else "The forecast is never active, so no bar shows the plan's situation."),
            "reading": "The situation is read as a 24h fall (raw component value below 0, or the 24h return below 0 where it is not recorded), on the long side.",
        }

    # ---------------- 2. Criterion ----------------
    cases = []
    for coin in sorted(bars):
        grid_rets = []
        coin_cases = []
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            n = len(df)
            if n <= H:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = _ts(df)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            for i in range(0, n - H, H):
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                grid_rets.append(r)
                f = fc[i]
                if (np.isfinite(f) and f > 0 and rt[i] == "falling" and ra[i] == "agitated"
                        and not pd.isna(ts.iloc[i])):
                    coin_cases.append((coin, f, r, ts.iloc[i].floor("D")))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for (c, f, r, d) in coin_cases:
            cases.append({"coin": c, "f": f, "x": r - mu, "day": d})

    n_cases = len(cases)
    n_days = len(set(c["day"] for c in cases))
    counts = {"cases": n_cases, "distinct days": n_days}

    value = None
    tstat = None
    diff = None
    if n_cases > 0:
        f = np.array([c["f"] for c in cases], float)
        x = np.array([c["x"] for c in cases], float)
        days = np.array([c["day"] for c in cases])
        m = float(np.sum(f * x) / np.sum(f))
        value = m
        dev = pd.Series(f * (x - m)).groupby(pd.Series(days)).sum().values
        D = len(dev)
        if D > 1:
            se = np.sqrt(np.sum(dev ** 2) * D / (D - 1)) / np.sum(f)
            tstat = float(m / se) if se > 0 else None
        k = n_cases // 3
        if k >= 1:
            order = np.argsort(f, kind="mergesort")
            diff = float(np.mean(x[order[-k:]]) - np.mean(x[order[:k]]))

    sup_pass = None if diff is None else bool(diff > 0)
    result = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": value,
                         "statistic": None if tstat is None else
                         {"name": "t of the weighted mean, cases of one day taken together", "value": tstat},
                         "threshold": threshold},
        "supporting_check": {"name": "top third minus bottom third by forecast, mean excess 48-bar return",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "reading": ("Cases are grid bars (0, 48, 96, ... per window) with forecast > 0 and regime_trend 'falling' "
                    "and regime_agitation 'agitated'; the coin's mean is over all its grid 48-bar returns; the t "
                    "sums weighted deviations per UTC day (cluster-robust); thirds are the n//3 cases with the "
                    "largest and smallest forecasts, compared by unweighted mean excess."),
    }

    if n_cases < 100 or n_days < 30:
        result["status"] = "not observable"
        result["decided_by"] = (f"The plan's minimum of 100 cases over at least 30 distinct days is not reached "
                                f"({n_cases} cases over {n_days} days).")
        return result

    if tstat is not None and value > 0 and tstat >= 2 and sup_pass:
        result["status"] = "confirmed"
        result["decided_by"] = "The weighted mean excess return is > 0 with t >= 2 and the top-minus-bottom third difference is > 0."
    elif tstat is not None and value < 0 and tstat <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "The weighted mean excess return is < 0 with t <= -2."
    else:
        result["status"] = "inconclusive"
        if tstat is not None and value > 0 and tstat >= 2:
            result["decided_by"] = "A confirming t whose supporting check (top minus bottom third > 0) fails is inconclusive."
        else:
            result["decided_by"] = "The t lies between -2 and 2, which neither confirms nor rejects."
    return result
