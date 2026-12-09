import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "scaled_fall"

    def _comp_raw(row_val):
        # debug_info.components may be a dict or a JSON string
        if row_val is None or (isinstance(row_val, float) and np.isnan(row_val)):
            return np.nan
        d = row_val
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _window_frame(df):
        df = df.copy()
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.sort_values("timestamp").reset_index(drop=True)
        close = df["close"].astype(float)
        ret = close / close.shift(1) - 1.0
        # raw component: recorded value, else recomputed from prices
        flat_col = "debug_info.components.%s.last_history_value" % COMP
        if flat_col in df.columns:
            raw = pd.to_numeric(df[flat_col], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_comp_raw).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        sd = ret.rolling(20, min_periods=20).std()
        recomputed = (-ret / sd).clip(lower=0.0)
        raw = raw.where(raw.notna(), recomputed)
        df["_raw"] = raw
        df["_fc"] = pd.to_numeric(df["forecast"], errors="coerce")
        df["_next"] = close.shift(-1) / close - 1.0
        df["_day"] = df["timestamp"].dt.floor("D")
        return df

    frames = []
    coin_mean = {}
    for coin, wins in bars.items():
        all_next = []
        cf = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = _window_frame(df)
            f["_coin"] = coin
            f["_win"] = w
            cf.append(f)
            all_next.append(f["_next"].dropna().values)
        if not cf:
            continue
        allr = np.concatenate(all_next) if all_next else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if allr.size else np.nan
        frames.extend(cf)

    if not frames:
        data = pd.DataFrame(columns=["_raw", "_fc", "_next", "_day", "_coin", "regime_trend"])
    else:
        data = pd.concat(frames, ignore_index=True)

    # ---- 1. Situation check: active bars must be down-day bars (raw > 0), long ----
    active = data[data["_fc"].notna() & (data["_fc"] != 0)]
    n_active = int(len(active))
    if n_active > 0:
        agree = (active["_raw"] > 0) & (active["_fc"] > 0)
        agreement = float(agree.mean())
    else:
        agreement = None
    passed = True if agreement is None else bool(agreement >= 0.90)

    threshold_txt = "confirm: positive with day-clustered t >= 2 and supporting check passes; reject: negative with t <= -2"
    main_name = "forecast-weighted mean next-day excess return, rising regime, forecast > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are long bars after a down day (raw scaled fall > 0), as the Fidelity's situation and side require.",
            "reading": "Situation taken as raw scaled_fall > 0 (recomputed from closes where not recorded), side long; regime left out of the check.",
        }

    # ---- 2. Criterion ----
    sel = data[(data["regime_trend"] == "rising") & (data["_fc"] > 0) & data["_next"].notna()].copy()
    sel["_cm"] = sel["_coin"].map(coin_mean)
    sel = sel[sel["_cm"].notna()]
    sel["_x"] = sel["_next"] - sel["_cm"]

    n_cases = int(len(sel))
    n_days = int(sel["_day"].nunique()) if n_cases else 0
    counts = {"bars with forecast > 0": n_cases, "distinct days": n_days}

    value = None
    t_main = None
    if n_cases > 0:
        w = sel["_fc"].values.astype(float)
        x = sel["_x"].values.astype(float)
        W = w.sum()
        m = float((w * x).sum() / W)
        value = m
        dev = pd.Series(w * (x - m), index=sel.index).groupby(sel["_day"].values).sum().values
        G = len(dev)
        if G > 1:
            var = (G / (G - 1.0)) * float((dev ** 2).sum()) / (W ** 2)
            se = np.sqrt(var)
            t_main = float(m / se) if se > 0 else None

    sup_val = None
    sup_t = None
    sup_pass = None
    if n_cases >= 6:
        s = sel.sort_values(["_fc", "timestamp", "_coin"], kind="mergesort")
        k = n_cases // 3
        bot = s["_x"].values[:k]
        top = s["_x"].values[-k:]
        sup_val = float(np.mean(top) - np.mean(bot))
        if k >= 2:
            tt = stats.ttest_ind(top, bot, equal_var=False)
            sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
        sup_pass = bool(sup_t is not None and sup_t >= 1.0)

    supporting = {
        "name": "top third minus bottom third by forecast, mean next-day excess return (Welch t)",
        "value": sup_t,
        "passed": sup_pass,
    }

    if n_cases < 200 or n_days < 100:
        status = "not observable"
        decided = "Minimum count not reached: the plan needs at least 200 bars with forecast > 0 on at least 100 distinct days (got %d bars on %d days)." % (n_cases, n_days)
    elif t_main is not None and value > 0 and t_main >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main measure is positive with t >= 2 and the supporting check passes (Welch t >= 1)."
    elif t_main is not None and value < 0 and t_main <= -2:
        status = "rejected"
        decided = "The main measure is negative with t <= -2."
    else:
        status = "inconclusive"
        if t_main is not None and value > 0 and t_main >= 2:
            decided = "The main measure meets the confirm rule but the supporting check fails, which the plan calls inconclusive."
        else:
            decided = "The main measure's t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": value,
            "statistic": {"name": "t of the weighted mean, cases summed per day", "value": t_main} if t_main is not None else None,
            "threshold": threshold_txt,
        },
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": "Cases and the minimum counts are the bars with regime_trend 'rising', forecast > 0 and a next close in the same window, the excess uses each coin's mean next-day return over all its windows, the t sums the weighted deviations per UTC day, and the thirds are n//3 bars from each end ranked by forecast with ties broken by time then coin.",
    }
