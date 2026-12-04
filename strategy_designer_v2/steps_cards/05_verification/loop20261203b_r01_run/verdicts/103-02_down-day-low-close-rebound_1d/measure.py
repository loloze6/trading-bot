import numpy as np
import pandas as pd


def measure(bars):
    REGIME_TREND = "choppy"
    REGIME_AGIT = "agitated"
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- collect per-coin, per-window frames ----------
    frames = []
    coin_mean = {}
    for coin, wins in bars.items():
        rets_all = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            if "timestamp" in d.columns:
                d = d.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            prev_close = close.shift(1)          # inside the window only
            next_close = close.shift(-1)         # inside the window only
            nxt = next_close / close - 1.0
            rets_all.append(nxt.dropna().values)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            out = pd.DataFrame({
                "coin": coin,
                "window": wname,
                "day": ts.dt.floor("D"),
                "forecast": fc,
                "close": close,
                "prev_close": prev_close,
                "next_ret": nxt,
                "trend": d["regime_trend"].astype(str) if "regime_trend" in d.columns else "unknown",
                "agit": d["regime_agitation"].astype(str) if "regime_agitation" in d.columns else "unknown",
            })
            frames.append(out)
        if rets_all:
            allr = np.concatenate(rets_all)
            coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan
        else:
            coin_mean[coin] = np.nan

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": True},
            "main_measure": {"name": "slope of excess next-day return on forecast (forecast > 0 bars)",
                             "value": None, "statistic": None,
                             "threshold": "slope t >= 2 confirms (with top-third mean > 0); t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"down-day cases in the regime": 0, "distinct days": 0},
            "decided_by": "No bars in the record: the minimum of 100 down-day cases on 60 days is not reached.",
            "reading": "none",
        }

    allb = pd.concat(frames, ignore_index=True)

    # ---------- situation check: down day (close < prior close), long side ----------
    active = allb[(allb["forecast"].notna()) & (allb["forecast"] != 0)]
    active_det = active[active["prev_close"].notna() & active["close"].notna()]
    n_active = len(active_det)
    if n_active > 0:
        good = (active_det["close"] < active_det["prev_close"]) & (active_det["forecast"] > 0)
        agreement = float(good.mean())
    else:
        agreement = None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Situation check on active bars whose prior close is in the same window (a window's first bar is left "
               "out); main measure on all forecast > 0 bars with a next close in the window, excess return against the "
               "coin's mean next-day return over all its windows, slope t with residual scores summed per UTC day "
               "(clustered, G/(G-1) correction); cases counted as those bars that are down days with regime_trend "
               "'choppy' and regime_agitation 'agitated'; top third = forecast at or above its 2/3 quantile.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "slope of excess next-day return on forecast (forecast > 0 bars)",
                             "value": None, "statistic": None,
                             "threshold": "slope t >= 2 confirms (with top-third mean > 0); t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Only %.1f%% of the active bars are long positions on down days (close below the prior "
                           "close), below the 90%% the plan's Fidelity requires." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- main measure ----------
    s = allb[(allb["forecast"] > 0) & allb["next_ret"].notna() & allb["day"].notna()].copy()
    s["cmean"] = s["coin"].map(coin_mean)
    s = s[s["cmean"].notna()]
    s["excess"] = s["next_ret"] - s["cmean"]

    in_reg = (s["trend"] == REGIME_TREND) & (s["agit"] == REGIME_AGIT)
    down = s["prev_close"].notna() & (s["close"] < s["prev_close"])
    cases = s[in_reg & down]
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique())

    slope = None
    t_val = None
    G = int(s["day"].nunique())
    if len(s) >= 3 and G >= 2:
        x = s["forecast"].values.astype(float)
        y = s["excess"].values.astype(float)
        xm = x.mean()
        ym = y.mean()
        sxx = float(np.sum((x - xm) ** 2))
        if sxx > 0:
            b = float(np.sum((x - xm) * (y - ym)) / sxx)
            a = ym - b * xm
            resid = y - a - b * x
            score = pd.Series(resid * (x - xm)).groupby(s["day"].values).sum().values
            var_b = (G / (G - 1.0)) * float(np.sum(score ** 2)) / (sxx ** 2)
            slope = b
            if var_b > 0:
                t_val = float(b / np.sqrt(var_b))

    top_mean = None
    if len(s) > 0:
        q = float(np.quantile(s["forecast"].values, 2.0 / 3.0))
        top = s[s["forecast"] >= q]
        if len(top) > 0:
            top_mean = float(top["excess"].mean())
    top_pass = None if top_mean is None else bool(top_mean > 0)

    counts = {
        "down-day cases in the regime": n_cases,
        "distinct days": n_days,
        "forecast > 0 bars measured": int(len(s)),
        "days in the regression": G,
    }

    main = {
        "name": "slope of excess next-day return on forecast (forecast > 0 bars, pooled)",
        "value": slope,
        "statistic": None if t_val is None else {"name": "slope t, cases summed per day", "value": t_val},
        "threshold": "slope t >= 2 confirms (with top-third mean > 0); t <= -2 rejects; between is inconclusive",
    }
    support = {"name": "top-third forecast mean excess next-day return > 0",
               "value": top_mean, "passed": top_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The minimum of 100 down-day cases in the regime on at least 60 distinct days is not reached "
                   "(%d cases on %d days)." % (n_cases, n_days))
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and top_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third mean excess return is positive."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-third mean excess return is not positive."
    elif t_val <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
