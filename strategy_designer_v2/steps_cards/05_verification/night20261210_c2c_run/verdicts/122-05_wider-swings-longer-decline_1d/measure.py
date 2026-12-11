import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 7
    RAW = "debug_info.components.swings.last_history_value"

    def in_regime(df):
        rt = df["regime_trend"].astype(str) if "regime_trend" in df.columns else pd.Series("", index=df.index)
        ra = df["regime_agitation"].astype(str) if "regime_agitation" in df.columns else pd.Series("", index=df.index)
        return (rt == "falling") & (ra == "agitated")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # fallback: recompute the 20-day std of daily returns (percent), inside the window only
            recomputed = close.pct_change().rolling(20).std() * 100.0
            raw = raw.where(raw.notna(), recomputed)
            situation = in_regime(df) & raw.notna() & (raw > 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 7-bar excess return (vs holding) on |forecast|"
    threshold = "confirm: slope < 0 with t <= -2 and weighted mean excess < 0; reject: slope > 0 with t >= +2; else inconclusive; fewer than 30 grid cases in regime: not enough"
    sup_name = "|forecast|-weighted mean excess 7-bar return below 0"
    reading = ("Cases are the bars at positions 0, 7, 14, ... of each window with a non-zero forecast, the regime columns "
               "showing falling agitated and a 7-bar forward return inside the window; holding is the coin's mean 7-bar "
               "return on the same grid over all its windows; the slope's t is the OLS t (slope / its standard error); "
               "the plan's minimum of 30 cases is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars in the falling agitated "
                           "regime with a positive 20-day swing value: the config's forecast does not follow the plan's situation and side."
                           if n_active > 0 else "No bar has a non-zero forecast: the test does not take the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's mean 7-bar return over all its windows (non-overlapping grid)
        all_rets = []
        frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    all_rets.append(close[i + H] / close[i] - 1.0)
            frames.append(df)
        if not all_rets:
            continue
        hold = float(np.mean(all_rets))
        for df in frames:
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            reg = in_regime(df).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                f = fc[i]
                if not np.isfinite(f) or f == 0 or not reg[i]:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                xs.append(abs(float(f)))
                ys.append(r - hold)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    counts = {"independent grid cases in the regime": n_cases}

    slope = None
    t = None
    if n_cases >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    wmean = float(np.sum(y * x) / np.sum(x)) if n_cases > 0 and np.sum(x) > 0 else None
    sup_pass = (wmean < 0) if wmean is not None else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold}
    sup = {"name": sup_name, "value": wmean, "passed": sup_pass}

    if n_cases < 30:
        status = "not observable"
        decided = f"Only {n_cases} independent grid cases in the regime, below the plan's minimum of 30."
    elif slope is None or t is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no spread in |forecast|), so no rule is met: inconclusive."
    elif slope < 0 and t <= -2 and sup_pass:
        status = "confirmed"
        decided = "The slope is negative with t <= -2 and the weighted mean excess return is below 0: confirm."
    elif slope > 0 and t >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: reject."
    elif slope < 0 and t <= -2:
        status = "inconclusive"
        decided = "The slope is negative with t <= -2 but the weighted mean excess return is not below 0: inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2: inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
