import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    COMP = "scaled_ret20"

    def _parse_comp(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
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

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_parse_comp).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # recompute from prices where not recorded (inside this window only)
        close = df["close"].astype(float)
        r1 = close.pct_change()
        ret20 = close / close.shift(H) - 1.0
        vol = r1.rolling(H).std() * np.sqrt(H)
        rec = ret20 / vol.replace(0, np.nan)
        raw = raw.where(raw.notna(), rec)
        return raw

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_values(df)
            active = fc != 0
            n_active += int(active.sum())
            agree = active & raw.notna() & (raw != 0) & (np.sign(raw) == np.sign(fc))
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean of forecast x (20-bar forward return minus coin's mean 20-bar return), calm bars on non-overlapping 20-bar grid"
    threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 100 cases"
    reading = ("Situation check: an active bar agrees when the sign of the raw scaled_ret20 value equals the forecast's sign; "
               "the coin's mean 20-bar return is the mean of its non-overlapping grid returns over all its windows (all bars, not only calm); "
               "every calm grid bar with a forward return in its window is a case, including forecast 0; the day-clustered t uses a D/(D-1) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"non-overlapping calm cases": None},
            "decided_by": ("Fewer than 90% of active bars have a forecast whose sign matches the sign of the scaled "
                           "20-day return (the plan's situation and side: long when higher, short when lower)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin mean 20-bar return across all windows (non-overlapping grid)
    coin_mean = {}
    grid_data = []
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            n = len(df)
            for p in range(0, n, H):
                if p + H < n:
                    r = close[p + H] / close[p] - 1.0
                    if np.isfinite(r):
                        all_rets.append(r)
                        grid_data.append((coin, w, df, p, r))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    vals = []
    days = []
    for coin, w, df, p, r in grid_data:
        reg = df["regime_agitation"].iloc[p]
        if reg != "calm":
            continue
        fc = pd.to_numeric(pd.Series([df["forecast"].iloc[p]]), errors="coerce").iloc[0]
        m = coin_mean.get(coin, np.nan)
        if not np.isfinite(fc) or not np.isfinite(m):
            continue
        vals.append(float(fc) * (r - m))
        days.append(pd.to_datetime(df["timestamp"].iloc[p], utc=True).floor("D"))

    n = len(vals)
    n_days = len(set(days))
    counts = {"non-overlapping calm cases": n, "days": n_days}

    mean = float(np.mean(vals)) if n > 0 else None
    t = None
    if n > 1:
        v = np.asarray(vals)
        dev = pd.Series(v - v.mean(), index=pd.Index(days))
        S = dev.groupby(level=0).sum().values
        D = len(S)
        if D > 1:
            var = (S ** 2).sum() * D / (D - 1) / (n ** 2)
            se = np.sqrt(var)
            t = float(v.mean() / se) if se > 0 else None

    stat = {"name": "t of the mean, cases of one day summed", "value": t} if t is not None else None

    if n < 100:
        status = "not observable"
        decided = "Fewer than 100 non-overlapping calm cases (%d), the plan's minimum." % n
    elif t is not None and mean > 0 and t >= 2:
        status = "confirmed"
        decided = "Confirm: the mean of forecast x excess forward return is above 0 with t >= 2 over at least 100 cases."
    elif t is not None and mean < 0 and t <= -2:
        status = "rejected"
        decided = "Reject: the mean is below 0 with t <= -2 over at least 100 cases."
    else:
        status = "inconclusive"
        decided = "Inconclusive: t is strictly between -2 and 2 (or not computable) with at least 100 cases."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean, "statistic": stat, "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
