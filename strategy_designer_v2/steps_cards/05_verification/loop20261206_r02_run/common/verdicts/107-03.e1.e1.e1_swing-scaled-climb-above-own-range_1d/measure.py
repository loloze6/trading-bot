import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.scaled_return_z.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation: the swing-scaled return z stands above its own 60-day mean (raw z > 0).
    # Expected side: long (forecast > 0).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & raw.notna() & (raw > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 10-bar excess return on forecast (rising calm, non-overlapping grid)"
    threshold = "confirm: slope t >= 2 with supporting check passing; reject: slope t <= -2"

    if not passed:
        if agreement is None:
            decided = ("The backtest has no bar with a non-zero forecast, so it never takes the plan's "
                       "long position when the swing-scaled return z stands above its 60-day mean.")
        else:
            decided = (f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars where the "
                       "raw swing-scaled return z is above 0, under the 90% required.")
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": decided,
            "reading": ("Situation taken as raw z (last_history_value) > 0 with forecast > 0; an active bar "
                        "without a recorded raw value counts as not agreeing."),
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        coin_rets = []
        sample_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if tr[i] == "rising" and ag[i] == "calm" and np.isfinite(fc[i]):
                    sample_rows.append((fc[i], r))
        if len(coin_rets) == 0:
            continue
        mu = float(np.mean(coin_rets))
        for f, r in sample_rows:
            xs.append(f)
            ys.append(r - mu)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_grid = int(len(x))
    pos = x > 0
    n_pos = int(pos.sum())

    slope = None
    t_slope = None
    if n_grid >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        if res.stderr is not None and np.isfinite(res.stderr) and res.stderr > 0:
            t_slope = float(res.slope / res.stderr)

    sup_val = float(np.mean(y[pos])) if n_pos > 0 else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    counts = {
        "grid bars with forecast > 0": n_pos,
        "grid bars in rising calm regime": n_grid,
    }

    if n_pos < 30:
        status = "not observable"
        decided = f"Only {n_pos} grid bars with forecast > 0 in the rising calm regime, under the plan's minimum of 30."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return on forecast > 0 grid bars is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails (mean excess return on forecast > 0 bars not above 0)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 10-bar return on grid bars with forecast > 0",
            "value": sup_val,
            "passed": None if sup_pass is None else bool(sup_pass),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("The grid is positions 0, 10, 20, ... of each window, and only grid bars with a full 10-bar "
                    "forward return inside the window count. The coin's mean 10-bar return is taken over all its "
                    "grid bars in all windows, whatever their regime. Slope and t come from one pooled OLS over all "
                    "coins, using the rising calm grid bars and including those with forecast 0. Fewer than 30 "
                    "forecast > 0 grid bars is reported as not observable, per the workflow's minimum-count rule."),
    }
