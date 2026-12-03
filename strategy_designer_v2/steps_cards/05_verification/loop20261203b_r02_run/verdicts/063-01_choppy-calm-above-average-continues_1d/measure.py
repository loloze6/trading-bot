import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.stretch.last_history_value"
    MIN_CASES = 100

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. Situation check: close above its 20-day SMA (raw distance > 0), long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = _num(d["forecast"]) if "forecast" in d.columns else pd.Series(np.nan, index=d.index)
            close = _num(d["close"])
            if RAW in d.columns:
                raw = _num(d[RAW])
            else:
                raw = pd.Series(np.nan, index=d.index)
            # where the component is not recorded, recompute its sign from prices (close vs 20-bar SMA, inside the window)
            sma = close.rolling(20, min_periods=20).mean()
            recomputed = close - sma
            raw_filled = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            situation = raw_filled > 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean of forecast/10 x excess 10-bar return on in-regime grid cases with forecast > 0"
    threshold_txt = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 100 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the close is above its "
                           "20-day average with a positive (long) forecast"
                           + (" (no active bars)." if agreement is None else ".")),
            "reading": "The situation is the raw stretch value above 0 (close above its 20-day SMA), side long; the regime is left out of this check.",
        }

    # ---------- 2. Criterion ----------
    case_rows = []  # (day, forecast, excess)
    for coin, wins in bars.items():
        grid_rets = []
        cand = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = _num(d["close"]).values
            fc = _num(d["forecast"]).values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            trend = d["regime_trend"].astype(str).values
            agit = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if trend[i] == "choppy" and agit[i] == "calm" and np.isfinite(fc[i]) and fc[i] > 0 and pd.notna(ts.iloc[i]):
                    cand.append((ts.iloc[i].normalize(), float(fc[i]), r))
        if not grid_rets:
            continue
        mean_r = float(np.mean(grid_rets))
        for day, f, r in cand:
            case_rows.append((day, f, r - mean_r))

    n_cases = len(case_rows)
    counts = {"cases": n_cases}
    if n_cases == 0:
        counts["days"] = 0
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": {"name": "OLS slope of excess 10-bar return on forecast", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "Fewer than 100 cases (none), the plan's minimum count, so the data could not show the idea.",
            "reading": "Cases are grid bars (positions 0,10,20,... of each window) with a full 10-bar forward return in the window; the coin's mean 10-bar return is taken on the same grid over all its windows; the t sums the cases' deviations from the mean per UTC day.",
        }

    cdf = pd.DataFrame(case_rows, columns=["day", "f", "ex"])
    vals = cdf["f"].values / 10.0 * cdf["ex"].values
    cdf["v"] = vals
    mean_v = float(np.mean(vals))
    cdf["dev"] = cdf["v"] - mean_v
    day_dev = cdf.groupby("day")["dev"].sum().values
    D = len(day_dev)
    counts["days"] = int(D)
    t_val = None
    if D > 1:
        se = np.sqrt(np.sum(day_dev ** 2) * D / (D - 1)) / n_cases
        if se > 0:
            t_val = float(mean_v / se)

    x = cdf["f"].values
    y = cdf["ex"].values
    slope = None
    if n_cases >= 2 and np.var(x) > 0:
        slope = float(np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2))
    slope_pass = None if slope is None else bool(slope > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} cases, fewer than the plan's minimum of 100."
    elif t_val is not None and mean_v > 0 and t_val >= 2 and slope_pass:
        status = "confirmed"
        decided = "The main mean is above 0 with t >= 2 and the slope is above 0 (confirm rule)."
    elif t_val is not None and mean_v < 0 and t_val <= -2:
        status = "rejected"
        decided = "The main mean is below 0 with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        if t_val is not None and t_val >= 2:
            decided = "t >= 2 but the slope is at or below 0 (inconclusive rule)."
        else:
            decided = "t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_v,
            "statistic": None if t_val is None else {"name": "t of the mean, cases summed per day", "value": t_val},
            "threshold": threshold_txt,
        },
        "supporting_check": {"name": "OLS slope of excess 10-bar return on forecast", "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": "Cases are grid bars (positions 0,10,20,... of each window) with a full 10-bar forward return in the window, regime read as regime_trend 'choppy' and regime_agitation 'calm'; the coin's mean 10-bar return is taken on the same grid over all its windows; the value is the mean over cases and its t sums the cases' deviations from that mean per UTC day (with a D/(D-1) correction); the 100-case minimum counts cases, not days.",
    }
