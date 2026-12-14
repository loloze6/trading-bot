import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 7
    RAW = "debug_info.components.fall20.last_history_value"

    # ---------- 1. Situation check: a 20-day fall (raw value < 0) -> short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # recompute the 20-bar return from prices, inside the window, where not recorded
            recomputed = close / close.shift(20) - 1.0
            raw = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & raw.notna() & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 7-bar forward excess return (r7 minus coin drift) on recorded forecast, regime grid bars pooled"
    threshold = "confirm: slope t >= 2 with supporting check > 0; reject: slope t <= -2"
    check_name = "|forecast|-weighted mean of -(r7 - drift) over grid cases with forecast < 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars (forecast != 0) are short bars on which the coin is down "
                           "over its last 20 days, the plan's situation and side."
                           if n_active > 0 else "The record has no active bar, so the forecast never takes the plan's short on a 20-day fall."),
            "reading": "The situation is a negative raw 20-day return (last_history_value, recomputed from closes inside the window where missing) with a short forecast; the regime is left to code.",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin drift: mean 7-bar return on the non-overlapping grid of all its windows
        all_r = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            idx = np.arange(0, n - H, H)
            idx = idx[idx + H < n]
            if len(idx) == 0:
                continue
            r = close[idx + H] / close[idx] - 1.0
            all_r.extend([x for x in r if np.isfinite(x)])
            per_window.append((d, idx, r))
        if len(all_r) == 0:
            continue
        drift = float(np.mean(all_r))
        for d, idx, r in per_window:
            fc = pd.to_numeric(d["forecast"], errors="coerce").values[idx]
            tr = d["regime_trend"].astype(str).values[idx]
            ag = d["regime_agitation"].astype(str).values[idx]
            for k in range(len(idx)):
                if tr[k] != "falling" or ag[k] != "agitated":
                    continue
                if not (np.isfinite(r[k]) and np.isfinite(fc[k])):
                    continue
                xs.append(float(fc[k]))
                ys.append(float(r[k] - drift))

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_cases = int(len(x))
    neg = x < 0
    n_neg = int(neg.sum())

    slope = None
    t_slope = None
    if n_cases >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        if res.stderr is not None and np.isfinite(res.stderr) and res.stderr > 0:
            t_slope = float(res.slope / res.stderr)

    wmean = None
    if n_neg > 0:
        wts = np.abs(x[neg])
        if wts.sum() > 0:
            wmean = float(np.sum(-y[neg] * wts) / np.sum(wts))
    check_pass = None if wmean is None else bool(wmean > 0)

    counts = {
        "independent grid cases with a forecast below 0": n_neg,
        "regime grid cases in the regression": n_cases,
    }

    if n_neg < 30:
        status = "not observable"
        decided_by = f"Only {n_neg} independent grid cases with a forecast below 0, under the plan's minimum of 30."
    elif t_slope is None:
        status = "inconclusive"
        decided_by = "The slope's t cannot be computed (no variation in the forecast), so it meets neither the confirm nor the reject rule."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = "The slope has t <= -2: deeper falls are followed by higher excess returns."
    elif t_slope >= 2 and check_pass:
        status = "confirmed"
        decided_by = "The slope has t >= 2 and the |forecast|-weighted short-side excess return is above 0."
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "The slope has t >= 2 but the supporting check's weighted mean is not above 0."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": threshold,
        },
        "supporting_check": {"name": check_name, "value": wmean, "passed": check_pass},
        "counts": counts,
        "decided_by": decided_by,
        "reading": ("Regime bars are grid bars (positions 0, 7, 14, ... of each window with a full 7-bar forward return) "
                    "whose regime_trend is 'falling' and regime_agitation 'agitated', including those with forecast 0 in the "
                    "regression; the drift is each coin's mean 7-bar return on that grid over all its windows; the slope's t "
                    "is the ordinary least-squares t; the minimum of 30 counts grid cases with a forecast below 0."),
    }
