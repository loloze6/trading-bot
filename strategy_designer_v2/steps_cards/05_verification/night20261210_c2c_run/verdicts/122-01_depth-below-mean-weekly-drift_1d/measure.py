import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 7
    RAW = "debug_info.components.depth_below_sma200.last_history_value"

    # ---------- 1. Situation check: close below its 200-day SMA (raw distance < 0), short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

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
            "main_measure": None,
            "supporting_check": None,
            "counts": {"non-overlapping cases": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are bars where the close is below its "
                           "200-day SMA (raw percent distance < 0) with a short (negative) forecast, as the Fidelity requires."),
            "reading": "The situation is the raw component value below 0 (close below the 200-day SMA) with a negative forecast; the regime is not part of this check; an active bar without a recorded raw value counts as not agreeing.",
        }

    # ---------- 2. Criterion ----------
    # Coin's mean 7-day return over all its windows (non-overlapping grid of every window)
    coin_mean = {}
    case_rows = []  # (coin, forecast, ret)
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if rt[i] == "falling" and ra[i] == "agitated" and np.isfinite(fc[i]) and fc[i] < 0:
                    case_rows.append((coin, float(fc[i]), r))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    xs, ys = [], []
    for coin, f, r in case_rows:
        m = coin_mean.get(coin, np.nan)
        if np.isfinite(m):
            xs.append(f)
            ys.append(r - m)
    xs = np.array(xs, dtype=float)
    ys = np.array(ys, dtype=float)
    n_cases = int(len(xs))

    slope = None
    t = None
    if n_cases >= 3 and np.std(xs) > 0:
        lr = stats.linregress(xs, ys)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t = float(lr.slope / lr.stderr)

    mean_excess_signed = float(-np.mean(ys)) if n_cases > 0 else None
    check_passed = (mean_excess_signed > 0) if mean_excess_signed is not None else None

    threshold = ("confirm: slope > 0 with t >= 2 (and check passes); reject: slope < 0 with t <= -2; "
                 "otherwise inconclusive; at least 30 non-overlapping cases")

    if n_cases < 30:
        status = "not observable"
        decided_by = f"Only {n_cases} non-overlapping cases over all coins and windows, below the plan's minimum of 30."
    elif slope is None or t is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed (no variation in the forecast across cases), so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2:
        if check_passed:
            status = "confirmed"
            decided_by = "The slope is positive with t >= 2 and the short-signed mean excess 7-day return is above 0: confirm."
        else:
            status = "inconclusive"
            decided_by = "The slope is positive with t >= 2 but the supporting check (short-signed mean excess return > 0) fails: inconclusive."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided_by = "The slope is negative with t <= -2: deeper closes are followed by higher excess returns: reject."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and 2: inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": bool(passed)},
        "main_measure": {
            "name": "OLS slope of 7-day excess return on forecast",
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 7-day return x short sign (-1) > 0",
            "value": mean_excess_signed,
            "passed": (bool(check_passed) if check_passed is not None else None),
        },
        "counts": {"non-overlapping cases": n_cases},
        "decided_by": decided_by,
        "reading": ("Cases are grid bars (positions 0, 7, 14, ... of each window, with the 7-bar return inside the window) where "
                    "regime_trend is 'falling', regime_agitation is 'agitated' and forecast < 0; the coin's mean 7-day return "
                    "is taken over the same non-overlapping grid of all its windows; the slope's t is the ordinary OLS t; the "
                    "plan's minimum of 30 cases is applied as 'not observable'."),
    }
