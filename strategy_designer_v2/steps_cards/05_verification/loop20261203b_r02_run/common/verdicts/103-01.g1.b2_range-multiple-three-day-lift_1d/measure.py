import numpy as np
import pandas as pd


def measure(bars):
    LHV = "debug_info.components.range_multiple.last_history_value"
    H = 3

    def raw_value(df):
        # recorded raw value; where missing, recompute from prices inside the window
        rng = (df["high"].astype(float) - df["low"].astype(float))
        mean20 = rng.rolling(20, min_periods=20).mean()
        recomputed = rng / mean20 - 1.0
        recomputed = recomputed.where(mean20 > 0)
        if LHV in df.columns:
            rec = pd.to_numeric(df[LHV], errors="coerce")
            return rec.where(rec.notna(), recomputed)
        return recomputed

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            x = raw_value(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (x > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "t of the slope of the 3-bar excess return over holding on the day's range multiple, choppy calm grid bars, same-day cases summed"
    threshold = "confirm if slope t >= 2 with the supporting check passing; reject if slope t <= -2; inconclusive otherwise or with fewer than 100 grid cases or 60 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases": None, "distinct days in the regime": None},
            "decided_by": ("No bar has a non-zero forecast, so the config's long book on days wider than the 20-day average range cannot be matched."
                           if agreement is None else
                           f"Only {agreement:.1%} of the bars with a non-zero forecast are long on days whose range exceeds its 20-day average (raw range multiple above 0), below the 90 % required."),
            "reading": "The situation checked is a range multiple above 1 (last_history_value > 0, recomputed from high-low where not recorded) with a long forecast; the regime is left to the code.",
        }

    # ---------- 2. criterion ----------
    # coin's mean 3-bar return over all its windows (non-overlapping grid, all bars)
    rows = []
    coin_hold = {}
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            x = raw_value(df).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if tr[i] == "choppy" and ag[i] == "calm":
                    rows.append({"coin": coin, "day": ts.iloc[i].normalize(), "x": x[i],
                                 "r": r, "fc": fc[i]})
        coin_hold[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    cases = pd.DataFrame(rows, columns=["coin", "day", "x", "r", "fc"])
    if len(cases):
        cases["y"] = cases["r"] - cases["coin"].map(coin_hold)
        cases = cases[np.isfinite(cases["x"].astype(float)) & np.isfinite(cases["y"].astype(float))].copy()
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    slope = None
    t_slope = None
    if n_cases >= 3:
        xv = cases["x"].astype(float).values
        yv = cases["y"].astype(float).values
        xc = xv - xv.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (yv - yv.mean())) / sxx)
            a = yv.mean() - b * xv.mean()
            e = yv - a - b * xv
            u = pd.Series(xc * e).groupby(cases["day"].values).sum().values
            G = len(u)
            if G > 1:
                var_b = (G / (G - 1)) * float(np.sum(u ** 2)) / sxx ** 2
                if var_b > 0:
                    t_slope = b / np.sqrt(var_b)
            slope = b

    long_cases = cases[cases["fc"] > 0] if n_cases else cases
    sup_value = float(long_cases["y"].mean()) if len(long_cases) else None
    sup_passed = (sup_value is not None) and (sup_value > 0)

    counts = {"grid cases": n_cases, "distinct days in the regime": n_days,
              "grid cases with forecast above 0": int(len(long_cases))}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided_by = (f"Minimum counts not reached: {n_cases} grid cases (100 needed) and "
                      f"{n_days} distinct days (60 needed) in the choppy calm regime.")
    elif t_slope is None:
        status = "inconclusive"
        decided_by = "The slope t could not be computed (no spread in the range multiple or a single day), so neither rule is met."
    elif t_slope >= 2 and sup_passed:
        status = "confirmed"
        decided_by = "Slope t >= 2 and the mean excess return where the book is long is above 0: the confirm rule."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = "Slope t <= -2: wider days are followed by smaller 3-day returns, the reject rule."
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "Slope t >= 2 but the supporting check fails: a confirming slope with a failed check is inconclusive."
    else:
        status = "inconclusive"
        decided_by = "Slope t between -2 and 2: the inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name,
                         "value": None if t_slope is None else float(t_slope),
                         "statistic": None if t_slope is None else {"name": "slope t, day-clustered (same-day cases summed)", "value": float(t_slope)},
                         "threshold": threshold},
        "supporting_check": {"name": "mean 3-bar excess return over holding on grid cases with forecast > 0",
                             "value": sup_value, "passed": bool(sup_passed)},
        "counts": counts,
        "decided_by": decided_by,
        "reading": ("Same-day cases are summed by a day-clustered standard error of the OLS slope (per-day sums of x-deviation times residual, G/(G-1) correction); "
                    "the regime is read on the grid bar itself, holding is each coin's mean 3-bar grid return over all its windows, "
                    "distinct days count the UTC dates of the regime grid cases, missing raw values are recomputed from high-low, and the plan's 'too few cases' inconclusive is reported as not observable."),
    }
