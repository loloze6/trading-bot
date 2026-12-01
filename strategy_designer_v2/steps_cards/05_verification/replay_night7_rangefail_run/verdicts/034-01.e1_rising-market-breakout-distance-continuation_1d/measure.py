import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    MIN_DAYS = 30
    COMP = "dist_above_high"
    RAW_COL = f"debug_info.components.{COMP}.last_history_value"

    def _raw_values(df):
        """Raw value of the strategy component, read from the record (NaN where not recorded)."""
        n = len(df)
        out = np.full(n, np.nan)
        if RAW_COL in df.columns:
            out = pd.to_numeric(df[RAW_COL], errors="coerce").to_numpy(dtype=float)
            return out
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].tolist()
            for i, v in enumerate(col):
                try:
                    if isinstance(v, str):
                        import json
                        v = json.loads(v)
                    if isinstance(v, dict) and COMP in v and isinstance(v[COMP], dict):
                        x = v[COMP].get("last_history_value")
                        if x is not None:
                            out[i] = float(x)
                except Exception:
                    pass
        return out

    def _price_distance(close):
        """Close minus the highest close of the prior 20 bars, inside the window (NaN without 20 prior bars)."""
        s = pd.Series(close)
        prior_high = s.shift(1).rolling(20, min_periods=20).max()
        return (s - prior_high).to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            pdist = _price_distance(close)
            for i in range(len(df)):
                if not np.isfinite(f[i]) or f[i] == 0:
                    continue
                n_active += 1
                if np.isfinite(raw[i]):
                    situ = raw[i] > 0
                elif np.isfinite(pdist[i]):
                    situ = pdist[i] > 0
                else:
                    situ = False
                if situ and f[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "forecast-weighted mean 3-bar excess return (over coin's normal 3-bar drift) on forecast>0 grid bars"
    main_thr = "confirm: mean > 0 with t >= 2 (same-day cases pooled) and positive slope; reject: mean < 0 with t <= -2"
    reading = ("Situation = raw dist_above_high (last_history_value, or the price-recomputed close minus prior 20-bar closing high "
               "inside the window when unrecorded) > 0 with forecast > 0; cases are grid bars (positions 0,3,6,... of each window) "
               "with forecast > 0 and a 3-bar forward return inside the window, the drift is the coin's mean over the same grid "
               "across all its windows, the weighted t sums the weighted deviations per UTC day with a K/(K-1) correction, and "
               "'cases on distinct days' is the number of distinct UTC days among the cases.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars where the close stands above "
                           "its prior 20-day closing high, as the Fidelity's situation and long side require."
                           if n_active > 0 else "No bar has a non-zero forecast, so the plan's long situation is never traded."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        all_r = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").to_numpy()
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_r.append(r)
                if np.isfinite(f[i]) and f[i] > 0:
                    coin_cases.append((days[i], f[i], r))
        if len(all_r) == 0:
            continue
        drift = float(np.mean(all_r))
        for d, fv, r in coin_cases:
            rows.append((d, fv, r - drift))

    n_cases = len(rows)
    if n_cases > 0:
        cdf = pd.DataFrame(rows, columns=["day", "f", "e"])
        n_days = int(cdf["day"].nunique())
    else:
        cdf = pd.DataFrame(columns=["day", "f", "e"])
        n_days = 0

    counts = {"cases": int(n_cases), "cases on distinct days": int(n_days)}

    wmean = None
    t = None
    slope = None
    if n_cases > 0:
        fw = cdf["f"].to_numpy(dtype=float)
        e = cdf["e"].to_numpy(dtype=float)
        sw = fw.sum()
        wmean = float(np.sum(fw * e) / sw)
        dev = fw * (e - wmean) / sw
        D = pd.Series(dev).groupby(cdf["day"].to_numpy()).sum().to_numpy()
        K = len(D)
        if K > 1:
            se = np.sqrt(np.sum(D ** 2) * K / (K - 1))
            t = float(wmean / se) if se > 0 else None
        if n_cases >= 2 and np.unique(fw).size >= 2:
            slope = float(np.polyfit(fw, e, 1)[0])

    stat = {"name": "t of the forecast-weighted mean, same-day cases pooled", "value": t} if t is not None else None
    slope_passed = (slope > 0) if slope is not None else None
    supporting = {"name": "OLS slope of 3-bar excess return on forecast", "value": slope, "passed": slope_passed}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} cases on distinct days, fewer than the plan's minimum of 30."
    elif t is None or wmean is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, so neither the confirm nor the reject rule is met."
    elif wmean > 0 and t >= 2 and slope_passed:
        status = "confirmed"
        decided = "The forecast-weighted mean excess return is above 0 with t >= 2 and the slope on the forecast is positive."
    elif wmean < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return is below 0 with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the slope on the forecast is not positive, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": wmean, "statistic": stat, "threshold": main_thr},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
