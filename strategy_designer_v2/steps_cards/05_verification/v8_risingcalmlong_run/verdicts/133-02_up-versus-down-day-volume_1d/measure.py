import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    MIN_CASES = 30
    RAW = "debug_info.components.updown_vol.last_history_value"
    PERIOD = 20

    def recompute_raw(df):
        # log(mean volume of up days / mean volume of down days) over the last 20 bars, inside the window
        close = df["close"].astype(float).values
        vol = df["volume"].astype(float).values
        n = len(df)
        out = np.full(n, np.nan)
        diff = np.full(n, np.nan)
        diff[1:] = close[1:] - close[:-1]
        for i in range(PERIOD, n):
            d = diff[i - PERIOD + 1:i + 1]
            v = vol[i - PERIOD + 1:i + 1]
            up = v[d > 0]
            dn = v[d < 0]
            if len(up) == 0 or len(dn) == 0:
                continue
            mu, md = up.mean(), dn.mean()
            if mu > 0 and md > 0:
                out[i] = np.log(mu / md)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            if not active.any():
                continue
            raw_v = raw.values.copy()
            if np.isnan(raw_v[active.values]).any():
                rec = recompute_raw(df)
                miss = np.isnan(raw_v)
                raw_v[miss] = rec[miss]
            situ = raw_v > 0  # up-day volume heavier than down-day volume
            agree = active.values & situ & (fc.values > 0)  # long side
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "OLS slope of 5-day excess return on forecast, rising calm grid bars"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; on at least 30 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars where the 20-day up-day mean volume exceeds the down-day mean volume (log ratio > 0), so the config does not do what the plan's situation says.",
            "reading": "Situation taken as raw log up/down mean-volume ratio > 0 with a positive forecast; raw values recomputed from prices only where the record lacks them.",
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's mean 5-day return over all windows (non-overlapping grid)
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            grid = np.arange(0, n, H)
            grid = grid[grid + H < n]
            fwd = close[grid + H] / close[grid] - 1.0
            ok = np.isfinite(fwd)
            all_rets.extend(fwd[ok].tolist())
            per_window.append((df, grid, fwd))
        if len(all_rets) == 0:
            continue
        coin_mean = float(np.mean(all_rets))
        for df, grid, fwd in per_window:
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            for k, t in enumerate(grid):
                if rt[t] == "rising" and ra[t] == "calm" and np.isfinite(fc[t]) and np.isfinite(fwd[k]):
                    xs.append(float(fc[t]))
                    ys.append(float(fwd[k] - coin_mean))

    n_cases = len(xs)
    counts = {"cases": n_cases}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}
    reading = ("Grid of positions 0,5,10,... per window keeping only bars with 5 bars ahead in the window, zero forecasts in the regime "
               "included as recorded forecasts, coin mean = mean of all its grid 5-day returns over all windows, slope t from ordinary "
               "least squares with intercept, and fewer than 30 cases treated as not observable.")

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_cases} rising-calm grid cases, below the plan's minimum of 30.",
            "reading": reading,
        }

    x = np.array(xs)
    y = np.array(ys)
    if np.std(x) == 0:
        return {
            "status": "inconclusive",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The forecast does not vary across the cases, so no slope or t can be formed; neither the confirm nor the reject rule is met.",
            "reading": reading,
        }

    res = stats.linregress(x, y)
    slope = float(res.slope)
    t = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else float("nan")

    if np.isfinite(t) and slope > 0 and t >= 2:
        status = "confirmed"
        decided = f"Slope positive with t = {t:.2f} >= 2 on {n_cases} cases (>= 30): the confirm rule."
    elif np.isfinite(t) and slope < 0 and t <= -2:
        status = "rejected"
        decided = f"Slope negative with t = {t:.2f} <= -2 on {n_cases} cases (>= 30): the reject rule."
    else:
        status = "inconclusive"
        decided = f"t = {t:.2f} lies between -2 and 2 on {n_cases} cases: the inconclusive rule."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t", "value": t},
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
