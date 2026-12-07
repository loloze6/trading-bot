import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.steady_rise.last_history_value"

    # ---------- 1. Situation check: rising 20-day risk-adjusted return, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(d), np.nan)
            # fallback where the component was not recorded: sign of the 20-day return inside the window
            ret20 = np.full(len(d), np.nan)
            if len(d) > 20:
                ret20[20:] = close[20:] / close[:-20] - 1.0
            for i in range(len(d)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                v = raw[i] if np.isfinite(raw[i]) else ret20[i]
                if np.isfinite(v) and v > 0 and f > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 10-day excess return on forecast, rising-calm regime cases"
    thr_words = "slope t >= 2 confirms (with top third's mean excess > 0); t <= -2 rejects"
    sup_name = "top third of positive forecasts: mean 10-day excess return over holding"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the 20-day "
                           "volatility-scaled return is positive, as the plan's situation requires"
                           if n_active > 0 else "No bar carries a non-zero forecast, so the config never takes the plan's position."),
            "reading": "Situation taken as a positive raw 20-day volatility-scaled return (recomputed as the sign of the 20-day return where not recorded) with a positive forecast.",
        }

    # ---------- 2. Criterion ----------
    # coin's normal 10-day drift: mean of non-overlapping 10-day returns over all its windows
    coin_mean = {}
    cases = []  # (coin, day, forecast, ret)
    for coin, wins in bars.items():
        allrets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            for i in range(0, len(d) - H, H):
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                allrets.append(r)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(fc[i]):
                    cases.append((coin, ts.iloc[i].normalize(), float(fc[i]), float(r)))
        coin_mean[coin] = float(np.mean(allrets)) if allrets else np.nan

    rows = [(c, day, f, r - coin_mean[c]) for (c, day, f, r) in cases if np.isfinite(coin_mean.get(c, np.nan))]
    cdf = pd.DataFrame(rows, columns=["coin", "day", "f", "dev"])
    n_cases = int(len(cdf))
    pos = cdf[cdf["f"] > 0]
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique()) if n_pos else 0
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    counts = {
        "regime cases": n_cases,
        "regime cases with a positive forecast": n_pos,
        "distinct days of the positive-forecast cases": n_pos_days,
        "distinct days of the regime cases": n_days,
    }

    # slope with day-clustered standard error
    slope, tstat = None, None
    if n_cases >= 3 and cdf["f"].var() > 0:
        f = cdf["f"].values
        y = cdf["dev"].values
        fc_ = f - f.mean()
        sxx = float(np.sum(fc_ ** 2))
        b = float(np.sum(fc_ * (y - y.mean())) / sxx)
        a = y.mean() - b * f.mean()
        e = y - a - b * f
        sc = pd.Series(fc_ * e).groupby(cdf["day"].values).sum().values
        G = len(sc)
        if G > 1:
            var_b = float(np.sum(sc ** 2)) / sxx ** 2 * G / (G - 1)
            if var_b > 0:
                slope = b
                tstat = b / np.sqrt(var_b)
        if slope is None:
            slope = b

    # supporting check: top third of positive forecasts
    sup_val, sup_pass = None, None
    if n_pos > 0:
        k = int(np.ceil(n_pos / 3.0))
        top = pos.sort_values("f", ascending=False, kind="mergesort").iloc[:k]
        sup_val = float(top["dev"].mean())
        sup_pass = bool(sup_val > 0)

    reading = ("Cases are grid bars (0,10,20,...) in rising-calm regime including zero forecasts; the coin's mean 10-day return "
               "is taken over all its non-overlapping grid returns; the slope's t uses a day-clustered standard error (cases of one day summed); "
               "the top third is the ceil(n/3) largest positive forecasts; the 30 distinct days are counted on the positive-forecast cases; "
               "missing minimum counts give 'not observable'.")

    base = {
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name,
                         "value": None if slope is None else float(slope),
                         "statistic": None if tstat is None else {"name": "slope t (day-clustered)", "value": float(tstat)},
                         "threshold": thr_words},
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < 100 or n_pos < 50 or n_pos_days < 30:
        miss = []
        if n_cases < 100:
            miss.append(f"regime cases {n_cases} < 100")
        if n_pos < 50:
            miss.append(f"positive-forecast cases {n_pos} < 50")
        if n_pos_days < 30:
            miss.append(f"distinct days {n_pos_days} < 30")
        base["status"] = "not observable"
        base["decided_by"] = "Minimum count not reached: " + "; ".join(miss) + "."
        return base

    if tstat is None:
        base["status"] = "inconclusive"
        base["decided_by"] = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
        return base

    if tstat >= 2:
        if sup_pass:
            base["status"] = "confirmed"
            base["decided_by"] = "The slope's t is 2 or more and the top third's mean excess return is above 0."
        else:
            base["status"] = "inconclusive"
            base["decided_by"] = "The slope's t is 2 or more but the top third's mean excess return is 0 or less."
    elif tstat <= -2:
        base["status"] = "rejected"
        base["decided_by"] = "The slope's t is -2 or less."
    else:
        base["status"] = "inconclusive"
        base["decided_by"] = "The slope's t is between -2 and 2."
    return base
