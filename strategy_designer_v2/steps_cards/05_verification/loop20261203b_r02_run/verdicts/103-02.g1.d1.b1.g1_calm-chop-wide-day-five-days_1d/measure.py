import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.wide_day.last_history_value"

    def _raw_from_prices(df):
        # range = high - low ; ratio of today's range to the mean range of the last 20 bars (today included), minus 1
        rng = (df["high"].astype(float) - df["low"].astype(float))
        mean20 = rng.rolling(20, min_periods=20).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            val = rng / mean20 - 1.0
        val = val.where(mean20 > 0)
        return val

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            recomputed = _raw_from_prices(df)
            raw = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situ = raw > 0  # day's range wider than its 20-day mean range
            agree = active & situ & (fc > 0)  # long side expected (outcome: rises)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the day's "
                           "high-to-low range exceeds its 20-day mean range (raw wide_day > 0)"
                           if n_active > 0 else "The record has no bar with a non-zero forecast to compare with the plan's situation."),
            "reading": "Situation taken as raw wide_day value (range / 20-day mean range - 1) above 0 with a positive forecast; raw value recomputed from prices where not recorded.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if trend[i] == "choppy" and agit[i] == "calm" and np.isfinite(fc[i]):
                    coin_rows.append((coin, r, fc[i]))
        if len(coin_grid_rets) == 0:
            continue
        mu = float(np.mean(coin_grid_rets))
        for (c, r, f) in coin_rows:
            rows.append((c, r - mu, f))

    if rows:
        ex = np.array([r[1] for r in rows], dtype=float)
        f = np.array([r[2] for r in rows], dtype=float)
    else:
        ex = np.array([], dtype=float)
        f = np.array([], dtype=float)

    pos_mask = f > 0
    zero_mask = f == 0
    n_pos = int(pos_mask.sum())
    n_zero = int(zero_mask.sum())
    n_all = int(len(f))

    # slope t
    slope = None
    t_slope = None
    if n_all >= 3 and np.std(f) > 0:
        lr = stats.linregress(f, ex)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    # supporting: top third of positive forecasts minus zero-forecast
    diff = None
    n_top = 0
    if n_pos > 0 and n_zero > 0:
        pos_f = f[pos_mask]
        cut = np.quantile(pos_f, 2.0 / 3.0)
        top_mask = pos_mask & (f >= cut)
        n_top = int(top_mask.sum())
        diff = float(np.mean(ex[top_mask]) - np.mean(ex[zero_mask]))
    supp_pass = None if diff is None else bool(diff > 0)

    counts = {
        "grid cases with a positive forecast": n_pos,
        "grid cases with forecast 0": n_zero,
        "in-regime grid cases": n_all,
        "top-third cases": n_top,
    }

    main = {
        "name": "slope of excess 5-bar return on forecast (in-regime, non-overlapping grid)",
        "value": slope,
        "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
        "threshold": "confirm if slope t >= 2 (with top-third minus zero difference > 0); reject if slope t <= -2",
    }
    supporting = {
        "name": "mean excess 5-bar return, top third of positive forecasts minus forecast 0",
        "value": diff,
        "passed": supp_pass,
    }
    reading = ("Top third of positive forecasts taken as grid cases with forecast at or above the 2/3 quantile of the "
               "positive forecasts; the coin's mean 5-bar return is taken over its non-overlapping 5-bar grid of all bars "
               "in all its windows; in-regime means regime_trend 'choppy' and regime_agitation 'calm' on the grid bar.")

    if n_pos < 30 or n_zero < 30:
        status = "not observable"
        decided_by = ("The plan's minimum of 30 grid cases with a positive forecast and 30 with forecast 0 is not reached "
                      f"({n_pos} positive, {n_zero} zero).")
    elif t_slope is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and supp_pass:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the top-third minus zero-forecast difference is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the top-third minus zero-forecast difference is at or below 0."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is strictly between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
