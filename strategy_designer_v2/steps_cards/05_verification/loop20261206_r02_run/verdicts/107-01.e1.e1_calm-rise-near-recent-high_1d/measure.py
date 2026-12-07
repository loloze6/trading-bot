import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    MIN_CASES = 60
    RAW = "debug_info.components.near_high.last_history_value"

    def _regime_mask(df):
        tr = df["regime_trend"].astype(str).str.strip().str.lower() if "regime_trend" in df else pd.Series("", index=df.index)
        ag = df["regime_agitation"].astype(str).str.strip().str.lower() if "regime_agitation" in df else pd.Series("", index=df.index)
        return ((tr == "rising") & (ag == "calm")).to_numpy()

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the 20-day closing-high proximity, measured on every bar; side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy()
            else:
                raw = np.full(len(df), np.nan)
            # fallback where the raw value is not recorded: recompute from closes inside the window
            hi = close.rolling(20, min_periods=20).max()
            d_pct = (hi - close) / hi * 100.0
            recomputed = (1.0 / (1.0 + d_pct)).to_numpy()
            prox = np.where(np.isfinite(raw), raw, recomputed)
            active = fc != 0
            situation = np.isfinite(prox) & (prox > 0) & (prox <= 1.0 + 1e-9)
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90

    main_name = "OLS slope of 10-bar excess forward return on forecast (rising calm, forecast > 0, non-overlapping grid)"
    thr = "confirm: slope > 0 with t >= 2 (and top-minus-bottom third > 0); reject: slope < 0 with t <= -2; at least 60 grid cases"
    reading = ("Situation taken as every bar with a defined 20-day closing-high proximity on the long side; "
               "regime = regime_trend 'rising' and regime_agitation 'calm'; grid = positions 0,10,20,... of each window "
               "with the forward close inside the window; thirds = floor(n/3) lowest and highest forecasts after a stable sort; "
               "the plan's 60-case minimum, when not reached, gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with a defined 20-day "
                           "closing-high proximity" if n_active > 0 else "No bar carries a non-zero forecast"),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # coin's holding mean 10-bar return over all its windows (non-overlapping grid)
    hold_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            for i in range(0, len(c) - H, H):
                r = c[i + H] / c[i] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        hold_mean[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys = [], []
    for coin, wins in bars.items():
        hm = hold_mean.get(coin, np.nan)
        if not np.isfinite(hm):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            reg = _regime_mask(df)
            for i in range(0, len(c) - H, H):
                if not reg[i]:
                    continue
                f = fc[i]
                if not np.isfinite(f) or f <= 0:
                    continue
                r = c[i + H] / c[i] - 1.0
                if not np.isfinite(r):
                    continue
                xs.append(float(f))
                ys.append(float(r - hm))

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n = int(len(x))
    counts = {"grid cases in the regime": n}

    slope = None
    t_slope = None
    if n >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else (0.0 if lr.slope == 0 else float(np.sign(lr.slope) * np.inf))

    diff = None
    welch_t = None
    if n >= 3:
        order = np.argsort(x, kind="mergesort")
        k = n // 3
        if k >= 2:
            bot = y[order[:k]]
            top = y[order[-k:]]
            diff = float(np.mean(top) - np.mean(bot))
            tt = stats.ttest_ind(top, bot, equal_var=False)
            welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
        elif k == 1:
            diff = float(y[order[-1]] - y[order[0]])
    sup_passed = bool(diff is not None and diff > 0)
    counts["top third cases"] = int(n // 3)
    counts["bottom third cases"] = int(n // 3)

    main = {
        "name": main_name,
        "value": slope,
        "statistic": {"name": "OLS slope t", "value": t_slope} if t_slope is not None else None,
        "threshold": thr,
    }
    support = {
        "name": "top-third minus bottom-third mean excess 10-bar return" + (f" (Welch t {welch_t:.3f})" if welch_t is not None else ""),
        "value": diff,
        "passed": sup_passed if n >= MIN_CASES else (sup_passed if diff is not None else None),
    }

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} grid cases in the rising calm regime with a forecast above 0, fewer than the 60 the plan requires."
    elif slope is None or t_slope is None:
        status = "inconclusive"
        decided = "The slope cannot be estimated (no spread in the forecast), so neither the confirm nor the reject rule is met."
    elif slope > 0 and t_slope >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The slope is above 0 with t >= 2 and the top-third minus bottom-third difference is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming slope (above 0, t >= 2) whose top-minus-bottom difference is not above 0."
    elif slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "The slope is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
