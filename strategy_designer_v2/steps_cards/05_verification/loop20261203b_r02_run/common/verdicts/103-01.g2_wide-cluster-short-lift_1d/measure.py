import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW_COL = "debug_info.components.range_widening.last_history_value"

    def _raw_from_prices(df):
        rng = (df["high"].astype(float) - df["low"].astype(float))
        short = rng.rolling(3, min_periods=3).mean()
        long_ = rng.rolling(20, min_periods=20).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            val = short / long_ - 1.0
        return val.replace([np.inf, -np.inf], np.nan)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW_COL in df.columns:
                raw = pd.to_numeric(df[RAW_COL], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rec = _raw_from_prices(df)
            raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {
                "name": "OLS slope of excess 3-bar return on forecast",
                "value": None,
                "statistic": None,
                "threshold": "slope t >= 2 confirms (with positive supporting difference); t <= -2 rejects",
            },
            "supporting_check": None,
            "counts": {"grid cases with forecast > 0": 0, "grid cases with forecast 0": 0},
            "decided_by": "The forecast is never non-zero, so no case with forecast > 0 exists (minimum of 100 not reached).",
            "reading": "With no active bar the situation agreement cannot be computed; the minimum count decides.",
        }

    agreement = n_agree / n_active
    passed = agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": (
                f"Only {agreement:.1%} of active bars are long bars where the 3-day mean range exceeds the 20-day mean "
                "range (raw MeanBarRangeRatio > 0), below the 90 % the plan's situation requires."
            ),
            "reading": "Situation taken as raw range-widening ratio > 0 with a long (positive) forecast, regime excluded from this check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).str.strip().str.lower().values
            ra = df["regime_agitation"].astype(str).str.strip().str.lower().values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                coin_rows.append((r, fc[i], rt[i] == "choppy" and ra[i] == "calm"))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for r, f, inreg in coin_rows:
            if inreg and np.isfinite(f):
                rows.append((r - mu, float(f)))

    if rows:
        arr = np.array(rows, dtype=float)
        ex, f = arr[:, 0], arr[:, 1]
    else:
        ex = np.array([]); f = np.array([])

    pos = ex[f > 0]
    zer = ex[f == 0]
    n_pos, n_zero = int(len(pos)), int(len(zer))
    counts = {
        "grid cases in regime": int(len(ex)),
        "grid cases with forecast > 0": n_pos,
        "grid cases with forecast 0": n_zero,
    }

    slope = None; slope_t = None
    if len(ex) >= 3 and np.var(f) > 0:
        lr = stats.linregress(f, ex)
        slope = float(lr.slope)
        if lr.stderr and lr.stderr > 0:
            slope_t = float(lr.slope / lr.stderr)

    diff = None; welch_t = None
    if n_pos >= 1 and n_zero >= 1:
        diff = float(np.mean(pos) - np.mean(zer))
        if n_pos >= 2 and n_zero >= 2:
            tt = stats.ttest_ind(pos, zer, equal_var=False)
            welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None

    sup_passed = None if diff is None else bool(diff > 0)

    main = {
        "name": "OLS slope of excess 3-bar return on forecast (choppy calm grid cases)",
        "value": slope,
        "statistic": None if slope_t is None else {"name": "slope t (OLS)", "value": slope_t},
        "threshold": "slope t >= 2 with positive supporting difference confirms; t <= -2 rejects; otherwise inconclusive",
    }
    support = {
        "name": "mean excess return forecast>0 minus forecast 0" + ("" if welch_t is None else f" (Welch t {welch_t:.2f})"),
        "value": diff,
        "passed": sup_passed,
    }
    reading = ("Cases are grid bars (positions 0,3,6,... of each window) with regime_trend 'choppy' and regime_agitation "
               "'calm' and a full 3-bar forward return; the coin's mean is over all its grid 3-bar returns in all windows "
               "regardless of regime; the slope uses all such cases; the plan's 'fewer than 100 -> inconclusive' is reported "
               "as 'not observable'.")

    if n_pos < 100 or n_zero < 100:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_pos} grid cases with forecast > 0 and {n_zero} with forecast 0 "
                   "in the regime, the plan needs at least 100 of each.")
    elif slope_t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope_t >= 2 and sup_passed:
        status = "confirmed"
        decided = f"The slope's t is {slope_t:.2f} (>= 2) and the supporting difference is above 0."
    elif slope_t <= -2:
        status = "rejected"
        decided = f"The slope's t is {slope_t:.2f} (<= -2): wider recent ranges are followed by smaller excess 3-day returns."
    elif slope_t >= 2:
        status = "inconclusive"
        decided = f"The slope's t is {slope_t:.2f} (>= 2) but the supporting difference is at or below 0."
    else:
        status = "inconclusive"
        decided = f"The slope's t is {slope_t:.2f}, between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
