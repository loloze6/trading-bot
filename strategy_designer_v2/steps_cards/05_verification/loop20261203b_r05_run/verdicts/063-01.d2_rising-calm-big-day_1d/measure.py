import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.scaled_rise.last_history_value"

    # ---------- 1. Situation check: a one-day rise (raw scaled return > 0), long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # where the component is not recorded, recompute its sign from prices (1-day return)
            ret1 = close / close.shift(1) - 1.0
            sit_val = raw.where(raw.notna(), ret1)
            situation = sit_val > 0
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else 1.0
    passed = bool(agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars on a one-day rise "
                          "(raw scaled return above 0), the plan's situation and side.",
            "reading": "Situation = raw scaled_rise value above 0 (recomputed as the 1-day return where not recorded), side long.",
        }

    # ---------- 2. Criterion ----------
    # coin mean 5-day return over all windows, on the non-overlapping grid of every window
    coin_mean = {}
    case_rows = []
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            trend = d["regime_trend"].astype(str).values
            agit = d["regime_agitation"].astype(str).values
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                f = fc[i]
                if (trend[i] == "rising" and agit[i] == "calm"
                        and np.isfinite(f) and f > 0 and not pd.isna(ts.iloc[i])):
                    case_rows.append((coin, ts.iloc[i].normalize(), float(f), r))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "f", "r"])
    if len(cases):
        cases["excess"] = cases["r"] - cases["coin"].map(coin_mean)
        cases = cases.dropna(subset=["excess", "f"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    reading = ("Cases are grid bars (positions 0,5,10,... of each window, with a 5-bar forward close in the window) "
               "where regime_trend is 'rising', regime_agitation is 'calm' and forecast > 0; the coin's mean is the mean "
               "5-day return on the same grid over all its windows; the slope is OLS with intercept and its t uses a "
               "day-clustered sandwich variance without small-sample correction; a day is the UTC date of the bar.")

    mm_name = "OLS slope of excess 5-day forward return on forecast, rising calm, forecast > 0"
    mm_thr = "t >= 2 confirms (with check), t <= -2 rejects, else inconclusive"

    if n_cases < 100 or n_days < 60:
        miss = []
        if n_cases < 100:
            miss.append(f"{n_cases} cases < 100")
        if n_days < 60:
            miss.append(f"{n_days} distinct days < 60")
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": mm_thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum of 100 cases over 60 distinct days is not reached (" + "; ".join(miss) + ").",
            "reading": reading,
        }

    f = cases["f"].values.astype(float)
    y = cases["excess"].values.astype(float)
    X = np.column_stack([np.ones_like(f), f])
    XtX = X.T @ X
    slope = None
    t_val = None
    try:
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        meat = np.zeros((2, 2))
        day_codes = pd.factorize(cases["day"])[0]
        for g in np.unique(day_codes):
            m = day_codes == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        V = XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        t_val = float(slope / se) if np.isfinite(se) and se > 0 else None
    except np.linalg.LinAlgError:
        pass

    wmean = float(np.sum(y * f) / np.sum(f)) if np.sum(f) > 0 else None
    check_pass = bool(wmean is not None and wmean > 0)

    if t_val is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no variation in the forecast), so neither confirm nor reject holds."
    elif t_val >= 2 and check_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess 5-day return is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the forecast-weighted mean excess 5-day return is not above 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": mm_name,
            "value": slope,
            "statistic": ({"name": "day-clustered t of slope", "value": t_val} if t_val is not None else None),
            "threshold": mm_thr,
        },
        "supporting_check": {"name": "forecast-weighted mean excess 5-day return > 0",
                             "value": wmean, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
