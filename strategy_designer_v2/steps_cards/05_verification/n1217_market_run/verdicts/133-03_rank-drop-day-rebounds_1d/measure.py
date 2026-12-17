import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.place_drop.last_history_value"

    # ---------- 1. Situation check ----------
    # Plan: coin_rank (period 1) below 0 (the place dropped that day); outcome a rise, so long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # Fallback to the aux feed column when the component is not recorded on a bar,
            # but only if that column is on the component's own scale (-0.5..+0.5).
            if "coin_rank" in df.columns:
                cr = pd.to_numeric(df["coin_rank"], errors="coerce")
                crv = cr.dropna()
                if len(crv) > 0 and crv.min() >= -0.5 - 1e-9 and crv.max() <= 0.5 + 1e-9:
                    raw = raw.fillna(cr)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situ = raw.notna() & (raw < 0)
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess 3-bar return of forecast>0 grid cases over the coin's mean 3-bar return"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and slope check passes; reject: mean < 0 with t <= -2"
    reading = ("Cases are grid bars (positions 0,3,6,... of each window) with forecast > 0 and a close 3 bars later "
               "in the same window; the coin's mean 3-bar return is over the same grid on all its windows; the t of "
               "the mean sums the deviations of cases of one UTC day (cluster-robust, G/(G-1) correction); the slope t "
               "is the ordinary OLS t; the plan's minimum of 100 cases over 60 days, if missed, gives 'not observable'.")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases": 0, "distinct days": 0},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the coin's one-day rank "
                           "is below the middle with a long forecast, as the Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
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
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((r, float(fc[i]), ts.iloc[i].normalize()))
        if len(coin_rets) == 0:
            continue
        mu = float(np.mean(coin_rets))
        for r, f, d in coin_cases:
            rows.append({"coin": coin, "excess": r - mu, "forecast": f, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "excess", "forecast", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases > 0 else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}

    mean_ex = float(cases["excess"].mean()) if n_cases > 0 else None
    t_main = None
    if n_cases > 1 and n_days > 1:
        dev = cases["excess"] - mean_ex
        g = dev.groupby(cases["day"]).sum().values
        G = len(g)
        var = (G / (G - 1)) * np.sum(g ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_main = float(mean_ex / se)

    slope = None
    t_slope = None
    slope_pass = None
    if n_cases > 2 and cases["forecast"].nunique() > 1:
        lr = stats.linregress(cases["forecast"].values, cases["excess"].values)
        slope = float(lr.slope)
        if lr.stderr and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)
        slope_pass = bool(slope > 0 and t_slope is not None and t_slope >= 1)
    elif n_cases > 0:
        slope_pass = False

    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": ({"name": "t of the mean, cases of one day together", "value": t_main}
                      if t_main is not None else None),
        "threshold": threshold,
    }
    support = {"name": "OLS slope of excess return on forecast (t >= 1, positive)",
               "value": slope, "passed": slope_pass}
    sc = {"agreement": float(agreement) if agreement is not None else None, "passed": passed}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan's minimum of 100 grid cases over 60 distinct days is not reached "
                   f"({n_cases} cases, {n_days} days).")
    elif t_main is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_main >= 2:
        if slope_pass:
            status = "confirmed"
            decided = ("The mean excess 3-bar return is above 0 with t >= 2 and the slope on the forecast is "
                       "positive with t >= 1.")
        else:
            status = "inconclusive"
            decided = "The mean excess 3-bar return is above 0 with t >= 2, but the slope check fails."
    elif mean_ex < 0 and t_main <= -2:
        status = "rejected"
        decided = "The mean excess 3-bar return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess 3-bar return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
