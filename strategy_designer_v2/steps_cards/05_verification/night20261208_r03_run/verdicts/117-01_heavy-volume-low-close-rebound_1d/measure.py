import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.low_close_heavy_volume.last_history_value"
    VOL_PERIOD = 20

    # ---------- per coin: collect frames, coin mean daily return over all windows ----------
    frames = []
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            d = df.copy().reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            nxt = close.shift(-1) / close - 1.0  # inside the window only
            rets.append(nxt.dropna())
        allr = pd.concat(rets) if rets else pd.Series(dtype=float)
        coin_mean[coin] = float(allr.mean()) if len(allr) else np.nan

    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.copy().reset_index(drop=True)
            for c in ["open", "high", "low", "close", "volume", "forecast"]:
                d[c] = pd.to_numeric(d[c], errors="coerce")
            close = d["close"]
            prev = close.shift(1)
            d["down"] = np.where(prev.notna() & close.notna(), (close < prev).astype(float), np.nan)
            # raw component: recorded value, else recomputed from prices
            rng = d["high"] - d["low"]
            loc = np.where(rng > 0, (d["high"] - close) / rng.replace(0, np.nan), 0.0)
            vmean = d["volume"].shift(1).rolling(VOL_PERIOD, min_periods=VOL_PERIOD).mean()
            recomputed = pd.Series(loc, index=d.index) * d["volume"] / vmean
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            d["raw"] = raw
            d["next_ret"] = close.shift(-1) / close - 1.0
            d["excess"] = d["next_ret"] - coin_mean[coin]
            d["day"] = pd.to_datetime(d["timestamp"], utc=True).dt.floor("D")
            d["coin"] = coin
            d["window"] = w
            frames.append(d[["coin", "window", "day", "forecast", "down", "raw", "next_ret", "excess"]])

    if not frames:
        return {"status": "not observable", "situation_check": {"agreement": None, "passed": False},
                "main_measure": None, "supporting_check": None, "counts": {"down-day cases": 0, "top fifth cases": 0},
                "decided_by": "No bars in the record.", "reading": "none"}

    all_bars = pd.concat(frames, ignore_index=True)

    # ---------- situation check ----------
    active = all_bars[all_bars["forecast"].notna() & (all_bars["forecast"] != 0)]
    checkable = active[active["down"].notna()]
    if len(checkable) == 0:
        agreement = None
        passed = False
    else:
        situ = (checkable["down"] == 1.0) & (checkable["raw"] > 0) & (checkable["forecast"] > 0)
        agreement = float(situ.mean())
        passed = agreement >= 0.90

    reading = ("Situation = close below the prior close in the same window with the raw component above 0 (close below "
               "the high, volume above 0) and a long forecast, active bars on a window's first row (no prior close) "
               "left out of the check; cases = down-day bars with forecast > 0 and a next close in the window; the top "
               "fifth = cases with forecast at or above the 80th percentile of case forecasts; slope from OLS with "
               "intercept, t with day-clustered standard errors (CR1 small-sample correction); below the plan's minimum "
               "counts the status is 'not observable'.")

    if not passed:
        return {"status": "mismatch",
                "situation_check": {"agreement": agreement, "passed": False},
                "main_measure": None, "supporting_check": None, "counts": {},
                "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are down-close bars with the close "
                               "below the high and a long forecast, so the config does not trade the plan's situation."),
                "reading": reading}

    # ---------- criterion ----------
    cases = all_bars[(all_bars["down"] == 1.0) & (all_bars["forecast"] > 0) & all_bars["excess"].notna()].copy()
    n = int(len(cases))
    if n > 0:
        q80 = float(np.quantile(cases["forecast"].values, 0.8))
        top = cases[cases["forecast"] >= q80]
    else:
        top = cases
    n_top = int(len(top))
    top_mean = float(top["excess"].mean()) if n_top else None
    n_days = int(cases["day"].nunique()) if n else 0

    slope = None
    t = None
    if n >= 3 and cases["forecast"].nunique() > 1:
        x = cases["forecast"].values.astype(float)
        y = cases["excess"].values.astype(float)
        X = np.column_stack([np.ones(n), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        scores = pd.DataFrame(X * u[:, None], columns=["a", "b"])
        scores["day"] = cases["day"].values
        S = scores.groupby("day")[["a", "b"]].sum().values
        G = S.shape[0]
        meat = S.T @ S
        k = X.shape[1]
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if G > 1 and n > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = float(slope / se) if se and np.isfinite(se) and se > 0 else None

    sup_passed = (top_mean is not None) and (top_mean > 0)
    counts = {"down-day cases": n, "top fifth cases": n_top, "days of cases (clusters)": n_days}

    main = {"name": "slope of next-day excess return on forecast, pooled, day-clustered",
            "value": slope,
            "statistic": {"name": "t (day-clustered SE)", "value": t} if t is not None else None,
            "threshold": "confirm: t >= 2 with top-fifth mean excess > 0; reject: t <= -2; otherwise inconclusive"}
    sup = {"name": "mean next-day excess return of top-fifth forecast cases", "value": top_mean,
           "passed": bool(sup_passed) if top_mean is not None else None}

    if n < 300 or n_top < 60:
        status = "not observable"
        decided = (f"The plan needs at least 300 down-day cases and 60 in the top fifth; the record has {n} and {n_top}.")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-fifth mean excess return is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-fifth mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {"status": status,
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main,
            "supporting_check": sup,
            "counts": counts,
            "decided_by": decided,
            "reading": reading}
