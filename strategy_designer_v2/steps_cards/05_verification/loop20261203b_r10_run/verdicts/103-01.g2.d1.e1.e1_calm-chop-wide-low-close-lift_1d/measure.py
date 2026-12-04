import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.wide_low_close.last_history_value"
    H = 2
    MIN_CASES = 100

    # ---------- 1. Situation check ----------
    # Fidelity: situation = (high - close) / mean(high - low over the prior 20 bars), graded;
    # outcome "rises" -> long. Situation holds where that measure is > 0 (close below the high).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            high = pd.to_numeric(df["high"], errors="coerce")
            low = pd.to_numeric(df["low"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            base = (high - low).rolling(20, min_periods=20).mean().shift(1)
            recomputed = (high - close) / base.replace(0, np.nan)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    mm_name = "t of the OLS slope of 2-bar excess return on the forecast, pooled, on the 2-bar grid in choppy calm"
    mm_threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; on at least 100 grid cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": mm_threshold},
            "supporting_check": None,
            "counts": {"grid cases in the regime": None},
            "decided_by": (f"Only {agreement:.1%} of the active bars are long bars where the close is below the high "
                           "(the plan's situation and side), under the 90 % required."),
            "reading": "The situation is the raw measure (high - close) / prior 20-day mean range being above 0, on the long side.",
        }

    # ---------- 2. Criterion ----------
    # Coin's mean 2-bar return over all windows (holding the coin), on each window's grid.
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys = [], []
    for coin, wins in bars.items():
        m = coin_mean.get(coin, np.nan)
        if not np.isfinite(m):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            for i in range(0, len(c) - H, H):
                if tr[i] != "choppy" or ag[i] != "calm":
                    continue
                if not np.isfinite(fc[i]):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0):
                    continue
                xs.append(fc[i])
                ys.append((c[i + H] / c[i] - 1.0) - m)

    n = len(xs)
    counts = {"grid cases in the regime": int(n)}
    reading = ("Regime bars are regime_trend 'choppy' and regime_agitation 'calm'; 'forecast recorded' means a non-missing "
               "forecast (zeros included); grid cells are positions 0, 2, 4, ... of each window with a full 2-bar return "
               "inside it; the coin's mean is that of its grid 2-bar returns over all its windows; t is the ordinary OLS slope t.")
    sc = {"agreement": None if agreement is None else float(agreement), "passed": passed}

    slope, t = None, None
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    if n >= 3 and np.std(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        t = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    main = {"name": mm_name, "value": t,
            "statistic": None if t is None else {"name": "OLS slope t", "value": t},
            "threshold": mm_threshold}

    if n < MIN_CASES:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": None, "counts": counts,
                "decided_by": f"Only {n} grid cases in the regime, under the plan's minimum of 100.",
                "reading": reading}

    if t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither rule is met."
    elif slope > 0 and t >= 2:
        status = "confirmed"
        decided = f"The slope is positive with t = {t:.2f} >= 2 on {n} grid cases (confirm rule)."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = f"The slope is negative with t = {t:.2f} <= -2 on {n} grid cases (reject rule)."
    else:
        status = "inconclusive"
        decided = f"The slope's t = {t:.2f} lies between -2 and 2 on {n} grid cases (inconclusive rule)."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": None, "counts": counts,
            "decided_by": decided, "reading": reading}
