import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.ma_dist.last_history_value"
    POST = "debug_info.components.ma_dist.post_pipeline_value"
    H = 15
    MIN_CASES = 100

    def _is_rising_calm(df):
        tr = df["regime_trend"].astype(str).str.strip().str.lower() if "regime_trend" in df.columns else pd.Series("", index=df.index)
        ag = df["regime_agitation"].astype(str).str.strip().str.lower() if "regime_agitation" in df.columns else pd.Series("", index=df.index)
        return ((tr == "rising") & (ag == "calm")).to_numpy()

    # ---------- 1. Situation check ----------
    # Fidelity: situation = the close's percent distance from its 20-day SMA, over its whole range (graded);
    # outcome: higher above the average -> rises, so the expected side is the sign of the distance
    # (above -> long, below -> short). Regime is not part of this check.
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
            # where the component is not recorded, recompute from prices (inside the window only)
            sma = close.rolling(20, min_periods=20).mean()
            recomputed = ((close / sma - 1.0) * 100.0).to_numpy()
            dist = np.where(np.isnan(raw), recomputed, raw)
            active = fc != 0
            n_active += int(active.sum())
            exp_side = np.sign(dist)
            ok = active & ~np.isnan(dist) & (exp_side != 0) & (np.sign(fc) == exp_side)
            n_agree += int(ok.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "slope t of 15-bar excess return on forecast", "value": None,
                             "statistic": None, "threshold": "slope > 0 with t >= 2 (confirm), slope < 0 with t <= -2 (reject), over >= 100 grid cases"},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of active bars have a forecast whose sign equals the sign of the close's distance from its 20-day average, as the plan's graded situation requires.",
            "reading": "The expected side on each bar is the sign of the raw distance (last_history_value, recomputed from closes where missing); the regime is left to the regime columns.",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's mean 15-bar return over all windows (non-overlapping grid, all bars)
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(df)
            grid = np.arange(0, n, H)
            grid = grid[grid + H < n]
            fwd = close[grid + H] / close[grid] - 1.0
            good = np.isfinite(fwd)
            all_rets.extend(fwd[good].tolist())
            rc = _is_rising_calm(df)[grid]
            post = pd.to_numeric(df[POST], errors="coerce").to_numpy()[grid] if POST in df.columns else np.full(len(grid), np.nan)
            per_window.append((fwd, rc, post))
        if not all_rets:
            continue
        drift = float(np.mean(all_rets))
        for fwd, rc, post in per_window:
            sel = rc & np.isfinite(fwd) & np.isfinite(post)
            xs.extend(post[sel].tolist())
            ys.extend((fwd[sel] - drift).tolist())

    n_cases = len(xs)
    slope = None
    t = None
    if n_cases >= 3 and np.ptp(np.asarray(xs)) > 0:
        res = stats.linregress(np.asarray(xs, float), np.asarray(ys, float))
        slope = float(res.slope)
        t = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; over at least 100 rising calm grid cases"
    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} rising calm grid cases, fewer than the plan's minimum of 100."
    elif slope is None or t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed on the grid cases, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2:
        status = "confirmed"
        decided = "The slope of the 15-bar excess return on the forecast is positive with t >= 2 over at least 100 grid cases."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope of the 15-bar excess return on the forecast is negative with t <= -2 over at least 100 grid cases."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2 (or its sign disagrees with t's threshold side), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": "OLS slope of 15-bar excess return on ma_dist forecast",
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": {"rising calm grid cases": int(n_cases), "active bars": int(n_active)},
        "decided_by": decided,
        "reading": "Grid bars are positions 0, 15, 30, ... of each window with a full 15-bar forward return inside the window, the coin's drift is the mean of those grid returns over all its windows and all regimes, the slope's t is the ordinary OLS t (scipy linregress), and the plan's 'fewer than 100 cases' is reported as not observable per the minimum-count rule.",
    }
