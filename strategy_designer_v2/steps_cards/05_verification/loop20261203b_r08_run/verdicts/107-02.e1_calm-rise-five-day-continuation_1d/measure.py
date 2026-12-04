import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.rise5.last_history_value"

    # ---------- 1. Situation check: active bars must follow a 5-bar rise, on the long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            # The 5-bar price change in percent, recomputed inside the window.
            recomputed = (close / close.shift(5) - 1.0) * 100.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "t of the OLS slope of 10-bar excess return on the recorded forecast, rising-calm grid cases"
    threshold_txt = "confirm if t >= 2 and forecast-weighted excess > 0; reject if t <= -2; else inconclusive"
    supp_name = "forecast-weighted mean excess 10-bar return of cases with forecast > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation on the long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars after a positive "
                           "5-bar price change, which is what the Fidelity situation (long only after a 5-day rise) requires."),
            "reading": "The situation is a positive raw 5-bar price change (rise5 last_history_value, recomputed from closes where missing) with a positive forecast; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    # Coin's mean 10-bar return over all windows: non-overlapping grid (positions 0, 10, 20, ...) of every window.
    coin_mean = {}
    case_rows = []
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            trend = d["regime_trend"].astype(str).to_numpy()
            agit = d["regime_agitation"].astype(str).to_numpy()
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if trend[i] == "rising" and agit[i] == "calm":
                    case_rows.append((coin, r, fc[i]))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    ex_list, f_list = [], []
    for coin, r, f in case_rows:
        m = coin_mean.get(coin, np.nan)
        if not np.isfinite(m) or not np.isfinite(f):
            continue
        ex_list.append(r - m)
        f_list.append(f)
    ex = np.asarray(ex_list, dtype=float)
    f = np.asarray(f_list, dtype=float)

    n_cases = int(len(ex))
    n_pos = int((f > 0).sum())

    # Slope t
    slope = None
    t_slope = None
    if n_cases >= 3 and np.std(f) > 0:
        lr = stats.linregress(f, ex)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    # Supporting check
    pos = f > 0
    supp_val = None
    if pos.sum() > 0 and f[pos].sum() > 0:
        supp_val = float(np.sum(ex[pos] * f[pos]) / np.sum(f[pos]))
    supp_passed = None if supp_val is None else bool(supp_val > 0)

    counts = {
        "grid cases in rising calm": n_cases,
        "grid cases in rising calm with forecast > 0": n_pos,
    }
    reading = ("Cases are the bars at positions 0, 10, 20, ... of each window with regime_trend 'rising' and "
               "regime_agitation 'calm' and a full 10-bar forward return inside the window; the coin's mean "
               "10-bar return is taken on the same non-overlapping grid over all its windows and all regimes; "
               "the t is the ordinary OLS slope over its standard error; the plan's 'fewer cases -> inconclusive' "
               "minimum is reported as 'not observable' as the workflow requires.")

    result = {
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": threshold_txt,
        },
        "supporting_check": {"name": supp_name, "value": supp_val, "passed": supp_passed},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < 60 or n_pos < 30:
        result["status"] = "not observable"
        result["decided_by"] = (f"The plan's minimum of 60 rising-calm grid cases with at least 30 having forecast > 0 "
                                f"is not reached ({n_cases} cases, {n_pos} with forecast > 0).")
        return result

    if t_slope is None:
        result["status"] = "inconclusive"
        result["decided_by"] = "The slope's t could not be computed (no variation in the forecast), so neither confirm nor reject is met."
        return result

    if t_slope >= 2:
        if supp_passed:
            result["status"] = "confirmed"
            result["decided_by"] = "The slope's t is >= 2 and the forecast-weighted excess 10-bar return of the forecast > 0 cases is above 0."
        else:
            result["status"] = "inconclusive"
            result["decided_by"] = "The slope's t is >= 2 but the forecast-weighted excess 10-bar return is <= 0, which the plan calls inconclusive."
    elif t_slope <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "The slope's t is <= -2: larger 5-day rises are followed by weaker 10-day returns."
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "The slope's t lies between -2 and 2."
    return result
