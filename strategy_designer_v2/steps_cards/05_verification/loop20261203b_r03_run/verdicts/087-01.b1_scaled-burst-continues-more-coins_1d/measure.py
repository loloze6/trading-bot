import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_push"
    H = 3
    MIN_CASES = 100

    def _raw_from_components(df):
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" not in df.columns:
            return out
        vals = []
        for v in df["debug_info.components"].values:
            x = np.nan
            try:
                d = v
                if isinstance(d, str):
                    d = json.loads(d)
                if isinstance(d, dict) and COMP in d:
                    c = d[COMP]
                    if isinstance(c, str):
                        c = json.loads(c)
                    if isinstance(c, dict) and c.get("last_history_value") is not None:
                        x = float(c["last_history_value"])
            except Exception:
                x = np.nan
            vals.append(x)
        return pd.Series(vals, index=df.index, dtype=float)

    def _raw_recomputed(close):
        # VolatilityScaledReturnComponent(3, 30): 3-day return / (30-day std of daily returns * sqrt(3))
        r1 = close.pct_change()
        vol = r1.rolling(30).std() * np.sqrt(3)
        return (close / close.shift(3) - 1) / vol

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_from_components(df)
            rec = _raw_recomputed(close)
            raw = raw.where(raw.notna(), rec)
            active = fc != 0
            n_active += int(active.sum())
            ok = active & (raw > 0) & (fc > 0)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "forecast-weighted mean excess 3-bar forward return of positive-forecast grid cases"
    main_thr = "confirm: > 0 with day-clustered t >= 2; reject: < 0 with t <= -2; else inconclusive"
    sup_name = "mean excess 3-bar return, upper half minus lower half of positive forecasts (median split)"
    reading = ("Situation checked as a positive raw 3-day scaled return (recomputed from closes where the component is "
               "not recorded) with a positive forecast, regime left to code; cases are forecast>0 bars on each window's "
               "grid at rows 0,3,6,... with a full 3-bar forward return, the coin mean is over all its grid returns in all "
               "windows, 'independent cases' is the count of such grid cases, the t clusters weighted deviations by UTC "
               "day, and the median split puts forecast > median in the upper half and forecast <= median in the lower half.")

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": {"positive-forecast grid cases": 0, "days": 0},
            "decided_by": "No bar has a non-zero forecast, so fewer than 100 positive-forecast grid cases exist.",
            "reading": reading,
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {},
            "decided_by": ("Fewer than 90% of the active bars are long bars after a positive swing-scaled 3-day return, "
                           "as the plan's situation (a 3-day rise, long) requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f > 0 and not pd.isna(ts.iloc[i]):
                    coin_cases.append((r, float(f), ts.iloc[i].floor("D")))
        if coin_rets:
            mu = float(np.mean(coin_rets))
            for r, f, d in coin_cases:
                rows.append({"coin": coin, "excess": r - mu, "f": f, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "excess", "f", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"positive-forecast grid cases": n_cases, "days": n_days}

    value = None
    tval = None
    diff = None
    sup_pass = None
    if n_cases > 0:
        sf = cases["f"].sum()
        value = float((cases["f"] * cases["excess"]).sum() / sf)
        dev = cases["f"] * (cases["excess"] - value)
        S = dev.groupby(cases["day"]).sum().values
        G = len(S)
        if G > 1:
            var = (G / (G - 1)) * float(np.sum(S ** 2)) / (sf ** 2)
            se = np.sqrt(var)
            tval = float(value / se) if se > 0 else None
        med = cases["f"].median()
        up = cases.loc[cases["f"] > med, "excess"]
        lo = cases.loc[cases["f"] <= med, "excess"]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())
            sup_pass = bool(diff > 0)
        else:
            sup_pass = False

    stat = {"name": "t of forecast-weighted mean, cases of one day clustered", "value": tval} if tval is not None else None

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} positive-forecast grid cases, fewer than the plan's minimum of 100."
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, so it does not meet the confirm or reject rule."
    elif value > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "Weighted mean excess return above 0 with t >= 2 and the upper-minus-lower difference above 0."
    elif value < 0 and tval <= -2:
        status = "rejected"
        decided = "Weighted mean excess return below 0 with t <= -2."
    elif value > 0 and tval >= 2:
        status = "inconclusive"
        decided = "Main t >= 2 but the upper-minus-lower difference is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": value, "statistic": stat, "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
