import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.shadow.last_history_value"
    POST = "debug_info.components.shadow.post_pipeline_value"
    POS = "postRebalance_current_allocation"
    MIN_CASES = 100

    # ---------- 1. Situation check ----------
    # Situation: the close sits below the high (raw high-to-close distance > 0); side: short (forecast < 0).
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
            # Where the component is not recorded, recompute the sign of the distance from prices
            price_dist = pd.to_numeric(df["high"], errors="coerce") - pd.to_numeric(df["close"], errors="coerce")
            situation = np.where(raw.notna(), raw > 0, price_dist > 0)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & pd.Series(situation, index=df.index) & (fc < 0)).sum())

    if n_active == 0:
        agreement = None
        check_passed = True
    else:
        agreement = n_agree / n_active
        check_passed = bool(agreement >= 0.9)

    main_name = "OLS slope of 3-day excess return on |standardised shadow| (in-regime, non-overlapping grid)"
    threshold = "confirm: slope t <= -2 with supporting check passing; reject: slope t >= +2; otherwise inconclusive"

    if not check_passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent in-regime grid cases": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars on which the close sits below the high, so the config does not do what the Fidelity's situation and short side say.",
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    # Coin mean 3-day return over all windows: non-overlapping grid (positions 0, 3, 6, ...) of every window.
    coin_mean = {}
    per_window = {}
    for coin, wins in bars.items():
        all_rets = []
        per_window[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            n = len(d)
            grid = np.arange(0, n, H)
            grid = grid[grid + H < n]
            fwd = close[grid + H] / close[grid] - 1.0
            per_window[coin][w] = (d, grid, fwd)
            all_rets.extend([r for r in fwd if np.isfinite(r)])
        coin_mean[coin] = float(np.mean(all_rets)) if len(all_rets) > 0 else np.nan

    xs, ys, pos_ex = [], [], []
    for coin, wd in per_window.items():
        m = coin_mean[coin]
        if not np.isfinite(m):
            continue
        for w, (d, grid, fwd) in wd.items():
            if len(grid) == 0:
                continue
            trend = d["regime_trend"].astype(str).to_numpy()
            agit = d["regime_agitation"].astype(str).to_numpy()
            post = pd.to_numeric(d[POST], errors="coerce").to_numpy(dtype=float) if POST in d.columns else np.full(len(d), np.nan)
            pos = pd.to_numeric(d[POS], errors="coerce").to_numpy(dtype=float) if POS in d.columns else np.full(len(d), np.nan)
            for gi, t in enumerate(grid):
                if not (trend[t] == "choppy" and agit[t] == "calm"):
                    continue
                r = fwd[gi]
                x = post[t]
                if not (np.isfinite(r) and np.isfinite(x)):
                    continue
                ex = r - m
                xs.append(abs(x))
                ys.append(ex)
                pos_ex.append(pos[t] * ex if np.isfinite(pos[t]) else np.nan)

    n_cases = len(xs)
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    pe = np.asarray(pos_ex, dtype=float)
    pe = pe[np.isfinite(pe)]

    slope = None
    t_slope = None
    if n_cases >= 3 and np.std(xs) > 0:
        lr = stats.linregress(xs, ys)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    sup_value = float(np.mean(pe)) if len(pe) > 0 else None
    sup_passed = (sup_value > 0) if sup_value is not None else None

    reading = ("In-regime means regime_trend 'choppy' and regime_agitation 'calm' on the grid bar; the grid is rows 0, 3, 6, ... "
               "of each window with a full 3-bar forward return inside the window; the coin's mean 3-day return is the mean over "
               "that grid in all its windows; the position is postRebalance_current_allocation on the grid bar; the plan's "
               "'fewer than 100 cases' minimum is treated as not observable per the workflow's rule.")

    counts = {"independent in-regime grid cases": int(n_cases)}
    stat = {"name": "OLS slope t", "value": t_slope} if t_slope is not None else None
    main = {"name": main_name, "value": slope, "statistic": stat, "threshold": threshold}
    sup = {"name": "mean of position x 3-day excess return > 0", "value": sup_value, "passed": sup_passed}
    sc = {"agreement": agreement, "passed": True}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} independent in-regime grid cases, below the plan's minimum of 100."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in shadow size), so neither the confirm nor the reject rule is met."
    elif t_slope <= -2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is -2 or lower and the short beats holding the coin (supporting check passes)."
    elif t_slope >= 2:
        status = "rejected"
        decided = "The slope's t is +2 or higher: a longer shadow is followed by a higher excess return."
    elif t_slope <= -2:
        status = "inconclusive"
        decided = "The slope's t is -2 or lower but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
