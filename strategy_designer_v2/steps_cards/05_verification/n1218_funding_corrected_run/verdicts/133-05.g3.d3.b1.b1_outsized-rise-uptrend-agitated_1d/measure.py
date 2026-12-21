import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.scaled_rise.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): last daily rise large vs the 20-day moves (raw component > 0, graded),
    # with a positive 20-day return; side long. Agitation is the regime, checked by code, not here.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)

            # 20-day return, inside the window only
            ret20 = close / close.shift(20) - 1.0
            # Where it cannot be computed in the window, use the detector's recorded decision
            reg = d["regime"].astype(str) if "regime" in d.columns else pd.Series([""] * len(d))
            up20 = pd.Series(np.where(ret20.notna(), ret20 > 0, reg == "trending"), index=d.index)

            # The day's scaled rise: the component's raw value; recompute the day's move where not recorded
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            dayret = close / close.shift(1) - 1.0
            rise = pd.Series(np.where(raw.notna(), raw > 0, dayret > 0), index=d.index)

            active = fc != 0
            situ = up20 & rise & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "pooled OLS slope of excess 5-bar return on forecast (forecast > 0, non-overlapping 5-bar grid)"
    threshold = "slope t >= 2 with mean excess > 0 confirms; slope t <= -2 rejects; at least 30 cases"
    reading = ("The 20-day return is computed from closes inside the window, and on a window's first 20 bars "
               "the detector's recorded 'trending' decision stands in for it; cases are the grid bars "
               "(positions 0, 5, 10, ... of each window) with forecast > 0 and a full 5-bar return in the window; "
               "the coin's mean 5-bar return is taken on the same grid over all its windows; "
               "the plan's 'fewer than 30 cases' is reported as not observable, per the workflow's minimum-count rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of an up day "
                           "with a positive 20-day return, the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f > 0:
                    coin_cases.append((f, r))
        if len(all_rets) == 0 or len(coin_cases) == 0:
            continue
        mu = float(np.mean(all_rets))
        for f, r in coin_cases:
            xs.append(float(f))
            ys.append(r - mu)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))

    slope = None
    t_slope = None
    if n_cases >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        t_slope = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None
    mean_ex = float(np.mean(y)) if n_cases > 0 else None
    sup_pass = (mean_ex > 0) if mean_ex is not None else None

    counts = {"cases": n_cases, "coins": int(len(bars))}

    if n_cases < 30:
        status = "not observable"
        decided = "Fewer than 30 cases with forecast above 0 on the 5-bar grid: the minimum count is not reached."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no variation in the forecast), so it meets neither rule."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return is positive, with at least 30 cases."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 30 cases."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return is 0 or less: inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2: inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": "mean excess 5-bar return > 0", "value": mean_ex,
                             "passed": (bool(sup_pass) if sup_pass is not None else None)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
