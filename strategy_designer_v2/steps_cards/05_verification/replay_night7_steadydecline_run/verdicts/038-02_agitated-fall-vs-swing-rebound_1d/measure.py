import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "scaled_fall"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_debug(cell):
        # debug_info.components may be a dict or a JSON string
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(cell, str):
            try:
                d = json.loads(cell)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_debug).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # fallback: recompute from prices inside the window (1-bar return / std of last 30 returns)
        close = pd.to_numeric(df["close"], errors="coerce")
        r = close / close.shift(1) - 1.0
        vol = r.rolling(30, min_periods=30).std()
        rec = r / vol.replace(0, np.nan)
        return raw.where(raw.notna(), rec)

    # ---- coin mean daily return over all windows ----
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            rr = c[1:] / c[:-1] - 1.0
            rets.append(rr[np.isfinite(rr)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---- situation check + case collection ----
    n_active = 0
    n_agree = 0
    xs, ys = [], []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True) if "timestamp" in df.columns else df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            raw = _raw_series(df).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                if np.isfinite(raw[i]) and raw[i] < 0 and f > 0:
                    n_agree += 1
            for i in range(len(df) - 1):
                f = fc[i]
                if not np.isfinite(f) or f <= 0:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + 1]) and close[i] != 0):
                    continue
                m = coin_mean.get(coin, np.nan)
                if not np.isfinite(m):
                    continue
                ys.append(close[i + 1] / close[i] - 1.0 - m)
                xs.append(f)

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of next-day excess return on forecast, bars with forecast > 0"
    thr = "slope t >= 2 (with mean excess > 0 and >= 100 cases) confirms; slope t <= -2 or mean excess t <= -2 (>= 100 cases) rejects"
    reading = ("Situation bars are those whose raw scaled_fall value is below 0 (a fall), expected side long; "
               "cases are all bars of all coins pooled with forecast > 0 and a next bar in the same window, "
               "regressed by OLS with intercept, and the coin's mean daily return is the mean of all its 1-bar returns over all windows.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars on a fall "
                           "(raw 1-bar return over 30-bar std below 0)"
                           if n_active > 0 else "No bar has a non-zero forecast, so the situation cannot be matched."),
            "reading": reading,
        }

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n = int(len(y))

    slope = None
    slope_t = None
    if n >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        slope_t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    mean_ex = float(np.mean(y)) if n > 0 else None
    mean_t = None
    if n >= 2:
        sd = float(np.std(y, ddof=1))
        if sd > 0:
            mean_t = float(mean_ex / (sd / np.sqrt(n)))
    supp_pass = None if mean_ex is None else bool(mean_ex > 0)

    counts = {"cases with forecast > 0": n}

    if n < 100:
        status = "not observable"
        decided = "Fewer than 100 cases with forecast > 0, the plan's minimum count."
    elif slope_t is not None and slope_t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less with at least 100 cases."
    elif mean_t is not None and mean_t <= -2:
        status = "rejected"
        decided = "The mean next-day excess return on the forecast > 0 bars has a t of -2 or less (further declines after falls)."
    elif slope_t is not None and slope_t >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more, the mean excess return is above 0, with at least 100 cases."
    elif slope_t is not None and slope_t >= 2:
        status = "inconclusive"
        decided = "A slope t of 2 or more with a mean excess return of 0 or less."
    else:
        status = "inconclusive"
        decided = "A slope t between -2 and 2 (or not computable) with at least 100 cases."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": slope_t} if slope_t is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean next-day excess return above 0 (t %s)" % (
                "n/a" if mean_t is None else "%.3f" % mean_t),
            "value": mean_ex,
            "passed": supp_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
