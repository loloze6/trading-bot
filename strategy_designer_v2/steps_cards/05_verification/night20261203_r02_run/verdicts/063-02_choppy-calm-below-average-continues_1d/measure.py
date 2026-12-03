import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    MIN_CASES = 50
    RAW = "debug_info.components.stretch.last_history_value"

    # ---------- 1. Situation check: close below its 20-day average -> short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # fallback on bars where the component is not recorded: sign of close - SMA20, inside the window
            sma = close.rolling(20, min_periods=20).mean()
            below_fallback = close < sma
            below = pd.Series(np.where(raw.notna(), raw < 0,
                                       np.where(sma.notna(), below_fallback, False)),
                              index=d.index).astype(bool)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & below & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of the 10-bar excess return on the forecast (regime bars with forecast < 0, non-overlapping 10-bar grid)"
    threshold = "confirm: slope t >= 2 with deepest-third mean excess return < 0; reject: slope t <= -2"
    support_name = "mean 10-bar excess return of the deepest third of forecasts below 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars with the close below its "
                           "20-day average (raw stretch < 0), so the config does not do what the Fidelity's situation and side say."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "Situation taken as raw stretch value < 0 (close below SMA20) with forecast < 0; regime not part of this check.",
        }

    # ---------- 2. Criterion ----------
    xs, ys_raw, coins_of = [], [], []
    coin_means = {}
    for coin, wins in bars.items():
        all_r = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            tr = d["regime_trend"].astype(str).str.lower().values
            ag = d["regime_agitation"].astype(str).str.lower().values
            n = len(d)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_r.append(r)
                if tr[t] == "choppy" and ag[t] == "calm" and np.isfinite(fc[t]) and fc[t] < 0:
                    cases.append((fc[t], r))
        if len(all_r) == 0:
            continue
        m = float(np.mean(all_r))
        coin_means[coin] = m
        for f, r in cases:
            xs.append(float(f))
            ys_raw.append(r - m)
            coins_of.append(coin)

    x = np.array(xs, dtype=float)
    y = np.array(ys_raw, dtype=float)
    n_cases = int(len(x))
    counts = {"independent cases (grid bars in the regime with forecast < 0)": n_cases}

    reading = ("Cases pooled over all coins and windows on each window's grid 0,10,20,... (a grid bar without a close 10 bars "
               "later in the same window is dropped); the coin's mean 10-bar return is taken over all its grid bars in all "
               "windows; the deepest third is the floor(n/3) most negative forecasts; the plan's 'fewer than 50 cases' is "
               "reported as not observable.")

    slope = None
    t_slope = None
    if n_cases >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        t_slope = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    k = n_cases // 3
    deep_mean = None
    if k >= 1:
        order = np.argsort(x, kind="mergesort")
        deep_mean = float(np.mean(y[order[:k]]))
    support_passed = (deep_mean < 0) if deep_mean is not None else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold}
    support = {"name": support_name, "value": deep_mean, "passed": support_passed}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main,
            "supporting_check": support,
            "counts": counts,
            "decided_by": f"Only {n_cases} independent cases, below the plan's minimum of 50.",
            "reading": reading,
        }

    if t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and support_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the deepest third's mean excess return is below 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: a deeper stretch is followed by a move back up toward the average."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the deepest third's mean excess return is not below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
