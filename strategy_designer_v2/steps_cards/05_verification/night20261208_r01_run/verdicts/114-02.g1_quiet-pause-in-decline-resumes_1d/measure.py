import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.quiet_week.last_history_value"

    def quietness_from_prices(close):
        # 1 / (1 + W), W = range of the 5 closes before the bar / prior close / mean |daily return| over 30 days
        c = close.astype(float)
        prev = c.shift(1)
        rng = prev.rolling(5, min_periods=5).max() - prev.rolling(5, min_periods=5).min()
        usual = c.pct_change().abs().rolling(30, min_periods=30).mean()
        W = (rng / prev) / usual
        return 1.0 / (1.0 + W)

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
            raw = raw.where(raw.notna(), quietness_from_prices(df["close"]))
            falling = df["regime_trend"].astype(str) == "falling"
            situation = falling & raw.notna() & np.isfinite(raw)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "OLS slope of y (short's 10-bar excess gain over holding) on abs(forecast)"
    threshold = "confirm: slope t >= +2 and mean y > 0; reject: slope t <= -2; otherwise inconclusive; at least 30 independent cases"
    reading = ("Situation bars are falling-regime bars with a finite quietness value (graded, so any value counts) and the expected side is short; "
               "the grid is positions 0,10,20,... of each window with a forward close inside the window, holding is the coin's mean 10-bar return "
               "on that grid over all its windows, the slope's t is the ordinary OLS t, and fewer than 30 cases gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent cases": 0, "active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are falling-regime bars with a short forecast"
                           if n_active > 0 else "The forecast is never non-zero, so the config never takes the plan's short in the falling regime."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_rows = []
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            reg = df["regime_trend"].astype(str).values
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                grid_rows.append((r, fc[i], reg[i]))
        if not all_rets:
            continue
        hold = float(np.mean(all_rets))
        for r, f, rg in grid_rows:
            if rg == "falling" and np.isfinite(f) and f != 0:
                xs.append(abs(f))
                ys.append(-(r - hold))

    n = len(ys)
    x = np.asarray(xs, float)
    y = np.asarray(ys, float)
    mean_y = float(np.mean(y)) if n > 0 else None
    slope, t = None, None
    if n >= 3 and np.std(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        if res.stderr is not None and res.stderr > 0:
            t = float(res.slope / res.stderr)

    supp_pass = (mean_y > 0) if mean_y is not None else None

    if n < 30:
        status = "not observable"
        decided = f"Only {n} independent cases, fewer than the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (abs(forecast) does not vary), so it is not +2 or more nor -2 or less."
    elif t >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is +2 or more and the mean of y is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: quieter weeks are followed by smaller falls than holding."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is +2 or more but the mean of y is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t", "value": t} if t is not None else None,
            "threshold": threshold,
        },
        "supporting_check": {"name": "mean of y above 0", "value": mean_y, "passed": supp_pass},
        "counts": {"independent cases": int(n)},
        "decided_by": decided,
        "reading": reading,
    }
