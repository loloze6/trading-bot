import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.range_pos3.last_history_value"

    # ---------- collect per-window frames ----------
    frames = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True).copy()
            d["_coin"] = coin
            d["_win"] = w
            frames.append(d)

    def _in_regime(d):
        return (d["regime_trend"].astype(str) == "rising") & (d["regime_agitation"].astype(str) == "agitated")

    # ---------- the scale factor sf of the raw position ----------
    sf_vals = []
    for d in frames:
        if RAW in d.columns:
            v = pd.to_numeric(d[RAW], errors="coerce").abs().dropna()
            if len(v):
                sf_vals.append(v.max())
    sf = float(max(sf_vals)) if sf_vals else 1.0
    if not np.isfinite(sf) or sf <= 0:
        sf = 1.0

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for d in frames:
        fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
        active = fc != 0
        if not active.any():
            continue
        raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
        sit = _in_regime(d) & (raw > 0) & (fc > 0)
        n_active += int(active.sum())
        n_agree += int((active & sit).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "slope t of excess 3-bar forward return on raw 3-day range position (in-regime, non-overlapping, day-clustered)"
    threshold = "t >= 2 (with top-third minus bottom-third > 0) confirms; t <= -2 rejects"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars: the config never takes the plan's long position in the rising agitated regime with the close above the 3-day range's middle."
                           if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars in the rising agitated regime with the close in the upper half of the 3-day range."),
            "reading": "Situation = regime_trend rising and regime_agitation agitated and raw range position > 0, expected side long (forecast > 0).",
        }

    # ---------- 2. coin mean 3-bar return (all windows, non-overlapping grid) ----------
    coin_rets = {}
    for d in frames:
        c = pd.to_numeric(d["close"], errors="coerce").values
        n = len(c)
        for i in range(0, n - H, H):
            if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                coin_rets.setdefault(d["_coin"].iloc[0], []).append(c[i + H] / c[i] - 1.0)
    coin_mean = {k: float(np.mean(v)) for k, v in coin_rets.items() if len(v)}

    # ---------- cases ----------
    xs, ys, days = [], [], []
    for d in frames:
        coin = d["_coin"].iloc[0]
        if coin not in coin_mean:
            continue
        c = pd.to_numeric(d["close"], errors="coerce").values
        hi = pd.to_numeric(d["high"], errors="coerce").values
        lo = pd.to_numeric(d["low"], errors="coerce").values
        raw = pd.to_numeric(d[RAW], errors="coerce").values if RAW in d.columns else np.full(len(d), np.nan)
        reg = _in_regime(d).values
        ts = pd.to_datetime(d["timestamp"], utc=True)
        n = len(d)
        for i in range(0, n - H, H):
            if not reg[i]:
                continue
            if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                continue
            x = raw[i]
            if not np.isfinite(x):
                # component not recorded on this bar: recompute from prices inside the window
                if i >= H - 1:
                    hh = np.nanmax(hi[i - H + 1:i + 1])
                    ll = np.nanmin(lo[i - H + 1:i + 1])
                    if np.isfinite(hh) and np.isfinite(ll):
                        x = 0.0 if hh == ll else sf * (2.0 * (c[i] - ll) / (hh - ll) - 1.0)
            if not np.isfinite(x):
                continue
            y = c[i + H] / c[i] - 1.0 - coin_mean[coin]
            xs.append(float(x))
            ys.append(float(y))
            days.append(ts.iloc[i].normalize())

    x = np.array(xs)
    y = np.array(ys)
    n_cases = int(len(x))
    n_days = int(len(set(days)))
    counts = {"non-overlapping in-regime cases": n_cases, "distinct days": n_days}
    reading = ("Raw position is the recorded last_history_value (recomputed from the window's prices as sf*(2*(close-low3)/(high3-low3)-1) where not recorded), "
               "sf is taken as the largest |raw| in the record, the slope's t uses day-clustered standard errors (each day's score summed), "
               "and the top-minus-bottom check is a plain difference of case means.")

    # ---------- slope with day-clustered SE ----------
    slope, t_val = None, None
    if n_cases >= 3:
        xm, ym = x.mean(), y.mean()
        Sxx = float(np.sum((x - xm) ** 2))
        if Sxx > 0:
            b = float(np.sum((x - xm) * (y - ym)) / Sxx)
            a = ym - b * xm
            resid = y - a - b * x
            sc = pd.Series((x - xm) * resid).groupby(pd.Series(days)).sum().values
            G = len(sc)
            if G > 1:
                var = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / Sxx ** 2
                if var > 0:
                    slope = b
                    t_val = float(b / np.sqrt(var))
            if slope is None:
                slope = b

    # ---------- supporting check ----------
    top = y[x > sf / 3.0] if n_cases else np.array([])
    bot = y[x < -sf / 3.0] if n_cases else np.array([])
    diff = float(top.mean() - bot.mean()) if (len(top) and len(bot)) else None
    sup_passed = None if diff is None else bool(diff > 0)

    main = {"name": main_name,
            "value": slope,
            "statistic": None if t_val is None else {"name": "slope t (day-clustered)", "value": t_val},
            "threshold": threshold}
    support = {"name": "mean excess return top third minus bottom third", "value": diff, "passed": sup_passed}
    sc_out = {"agreement": float(agreement), "passed": True}

    if n_cases < 150 or n_days < 100:
        return {"status": "not observable", "situation_check": sc_out, "main_measure": main,
                "supporting_check": support, "counts": counts,
                "decided_by": "The plan's minimum of 150 non-overlapping in-regime cases on at least 100 distinct days is not reached.",
                "reading": reading}

    if t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third minus bottom-third difference is positive."
    elif t_val <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: closes nearer the top of the 3-day range are followed by weaker 3-day returns."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "A confirming t with a top-minus-bottom difference at or below 0 (or not measurable) is inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {"status": status, "situation_check": sc_out, "main_measure": main,
            "supporting_check": support, "counts": counts,
            "decided_by": decided, "reading": reading}
