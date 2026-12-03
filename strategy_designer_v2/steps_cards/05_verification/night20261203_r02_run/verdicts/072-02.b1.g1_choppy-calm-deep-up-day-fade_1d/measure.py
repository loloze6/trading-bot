import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.depth.last_history_value"
    T_CONF = 2.0
    T_REJ = -2.0
    CASE_LEVEL = -2.0
    MIN_DAYS = 50

    reading = ("Up day = close[t] > close[t-1] inside the window (a window's first bar has no prior close "
               "and is left out of the situation check); 'below the 20-day high' = recorded raw depth < 0; "
               "the coin's mean daily return is the mean of all its in-window 1-bar returns over all windows; "
               "the t clusters cases by UTC calendar day (deviations summed per day); the median split puts "
               "|forecast| > median in the deeper half and <= median in the shallower half, comparing raw "
               "(unsigned) mean excess next-day returns.")

    # ---------- per-coin preparation ----------
    frames = []
    coin_mean = {}
    for coin, wins in bars.items():
        rets_all = []
        per = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True).copy()
            close = pd.to_numeric(d["close"], errors="coerce")
            d["prev_close"] = close.shift(1)
            d["next_ret"] = close.shift(-1) / close - 1.0
            d["coin"] = coin
            d["window"] = w
            rets_all.append(d["next_ret"].dropna())
            per.append(d)
        if not per:
            continue
        allr = pd.concat(rets_all) if rets_all else pd.Series(dtype=float)
        coin_mean[coin] = float(allr.mean()) if len(allr) else np.nan
        for d in per:
            d["coin_mean"] = coin_mean[coin]
            frames.append(d)

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "short-side mean excess next-day return", "value": None,
                             "statistic": None, "threshold": "t >= 2 confirms (with check), t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"distinct case-days": 0, "cases": 0},
            "decided_by": "No bars in the record.",
            "reading": reading,
        }

    data = pd.concat(frames, ignore_index=True)
    data["forecast"] = pd.to_numeric(data["forecast"], errors="coerce")
    data["close"] = pd.to_numeric(data["close"], errors="coerce")
    raw = pd.to_numeric(data[RAW], errors="coerce") if RAW in data.columns else pd.Series(np.nan, index=data.index)

    # ---------- situation check ----------
    active = data["forecast"].notna() & (data["forecast"] != 0)
    checkable = active & data["prev_close"].notna()
    up_day = data["close"] > data["prev_close"]
    below_high = raw < 0
    short_side = data["forecast"] < 0
    ok = checkable & up_day & below_high & short_side
    n_check = int(checkable.sum())
    if n_check == 0:
        agreement = None
        passed = False
    else:
        agreement = float(ok.sum()) / n_check
        passed = bool(agreement >= 0.9)

    if n_check > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "short-side mean excess next-day return", "value": None,
                             "statistic": None, "threshold": "t >= 2 confirms (with check), t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"distinct case-days": None, "cases": None},
            "decided_by": ("Fewer than 90% of active bars are up days closing below the 20-day high with a short "
                           "forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- main measure ----------
    cases = data[(data["forecast"] <= CASE_LEVEL) & data["next_ret"].notna() & data["coin_mean"].notna()].copy()
    cases["excess"] = cases["next_ret"] - cases["coin_mean"]
    cases["signed"] = -cases["excess"]
    cases["day"] = pd.to_datetime(cases["timestamp"], utc=True).dt.floor("D")
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_val = float(cases["signed"].mean()) if n_cases else None
    t_val = None
    if n_cases and n_days >= 2:
        dev = cases["signed"] - mean_val
        D = dev.groupby(cases["day"]).sum()
        J = len(D)
        var_mean = float((D ** 2).sum()) / (n_cases ** 2) * J / (J - 1)
        if var_mean > 0:
            t_val = mean_val / np.sqrt(var_mean)

    # ---------- supporting check ----------
    sup_val = None
    sup_pass = None
    if n_cases:
        af = cases["forecast"].abs()
        med = float(af.median())
        deep = cases.loc[af > med, "excess"]
        shallow = cases.loc[af <= med, "excess"]
        if len(deep) and len(shallow):
            sup_val = float(deep.mean() - shallow.mean())
            sup_pass = bool(sup_val < 0)
        else:
            sup_pass = False

    counts = {"distinct case-days": n_days, "cases": n_cases}
    main = {"name": "short-side mean excess next-day return (cases: forecast <= -2)",
            "value": mean_val,
            "statistic": ({"name": "t of the mean, cases clustered by day", "value": float(t_val)}
                          if t_val is not None else None),
            "threshold": "t >= 2 confirms (with deeper half falling more); t <= -2 rejects"}
    supporting = {"name": "deeper-half minus shallower-half mean excess next-day return (must be < 0)",
                  "value": sup_val, "passed": sup_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case-days, fewer than the plan's minimum of 50."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed (no dispersion), so neither confirm nor reject is met."
    elif t_val >= T_CONF and sup_pass:
        status = "confirmed"
        decided = "The short-side mean excess move has t >= 2 and the deeper half falls more than the shallower half."
    elif t_val <= T_REJ:
        status = "rejected"
        decided = "The short-side mean excess move has t <= -2: the coin rises more than its drift after these up days."
    elif t_val >= T_CONF:
        status = "inconclusive"
        decided = "The t is >= 2 but the deeper half does not fall more than the shallower half."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": bool(passed)},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
