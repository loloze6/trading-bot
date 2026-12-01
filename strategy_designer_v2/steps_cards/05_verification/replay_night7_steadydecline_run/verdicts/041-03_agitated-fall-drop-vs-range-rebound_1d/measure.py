import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"
    FLAT_COL = f"debug_info.components.{COMP}.last_history_value"

    def _raw_from_components(v):
        if v is None:
            return np.nan
        if isinstance(v, float) and np.isnan(v):
            return np.nan
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        x = c.get("last_history_value")
        try:
            return float(x)
        except Exception:
            return np.nan

    def _raw_series(df):
        if FLAT_COL in df.columns:
            return pd.to_numeric(df[FLAT_COL], errors="coerce")
        if "debug_info.components" in df.columns:
            return df["debug_info.components"].apply(_raw_from_components).astype(float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- per-coin mean daily return over all windows ----------
    coin_mu = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            r = c[1:] / c[:-1] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mu[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---------- situation check and case collection ----------
    n_active = 0
    n_agree = 0
    cases = []  # (day, forecast, excess)
    for coin, wins in bars.items():
        mu = coin_mu.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_series(df).to_numpy(dtype=float)
            prev_c = np.r_[np.nan, c[:-1]]
            price_fall = np.where(np.isfinite(prev_c) & np.isfinite(c), c < prev_c, False)
            situation = np.where(np.isfinite(raw), raw > 0, price_fall)

            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (f > 0)).sum())

            trend = df["regime_trend"].astype(str).str.lower().to_numpy() if "regime_trend" in df.columns else np.array([""] * len(df))
            agit = df["regime_agitation"].astype(str).str.lower().to_numpy() if "regime_agitation" in df.columns else np.array([""] * len(df))
            in_profile = (trend == "falling") & (agit == "agitated")

            next_c = np.r_[c[1:], np.nan]
            r_next = next_c / c - 1.0
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            for i in range(len(df)):
                if not (np.isfinite(f[i]) and f[i] > 0 and in_profile[i]):
                    continue
                if not np.isfinite(r_next[i]) or not np.isfinite(mu):
                    continue
                cases.append((ts.iloc[i], float(f[i]), float(r_next[i] - mu)))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "forecast-weighted mean next-day excess return (return minus coin's all-window mean daily return)"
    threshold = "confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2"
    reading = ("Cases are bars with forecast > 0 whose regime_trend is 'falling' and regime_agitation is 'agitated', "
               "the next-day return stays inside the window (a window's last bar has none), the t clusters cases by UTC day "
               "(weighted deviations summed per day, with a G/(G-1) correction), the slope is an OLS of excess return on forecast, "
               "and the plan's minimum of 100 cases on 60 distinct days, when not reached, gives 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are one-day falls with a long forecast, "
                           "below the 90% the plan's situation (a one-day fall, long) requires."),
            "reading": reading,
        }

    n_cases = len(cases)
    if n_cases:
        cdf = pd.DataFrame(cases, columns=["day", "f", "x"])
        n_days = int(cdf["day"].nunique())
    else:
        cdf = pd.DataFrame(columns=["day", "f", "x"])
        n_days = 0
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    m = None
    t = None
    slope = None
    if n_cases > 0:
        w = cdf["f"].to_numpy(dtype=float)
        x = cdf["x"].to_numpy(dtype=float)
        sw = w.sum()
        m = float((w * x).sum() / sw)
        dev = pd.Series(w * (x - m)).groupby(cdf["day"].to_numpy()).sum().to_numpy()
        G = len(dev)
        if G > 1:
            var = (G / (G - 1)) * float((dev ** 2).sum()) / sw ** 2
            t = float(m / np.sqrt(var)) if var > 0 else None
        if n_cases > 1 and np.var(w) > 0:
            slope = float(np.cov(w, x, ddof=1)[0, 1] / np.var(w, ddof=1))

    slope_pass = None if slope is None else bool(slope > 0)
    supporting = {"name": "OLS slope of next-day excess return on forecast", "value": slope, "passed": slope_pass}
    main = {"name": main_name, "value": m,
            "statistic": None if t is None else {"name": "t of the weighted mean, cases of a day summed", "value": t},
            "threshold": threshold}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan's minimum of at least 100 cases on at least 60 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t is None or m is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, so neither the confirm nor the reject rule is met."
    elif m > 0 and t >= 2 and slope_pass:
        status = "confirmed"
        decided = "The forecast-weighted mean excess next-day return is above 0 with t >= 2 and the supporting slope is positive."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess next-day return is below 0 with t <= -2."
    elif m > 0 and t >= 2:
        status = "inconclusive"
        decided = "The mean confirms (above 0 with t >= 2) but the supporting slope is not positive, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
