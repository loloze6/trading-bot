import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    EPS = 1e-9
    GAP_COL = "debug_info.components.behind.last_history_value"

    def _ts(s):
        if pd.api.types.is_numeric_dtype(s):
            return pd.to_datetime(s, unit="ms", utc=True)
        return pd.to_datetime(s, utc=True)

    def _other_close_cols(df):
        cols = [c for c in df.columns if c.startswith("other_close_")]
        return sorted(cols, key=lambda c: int(c.split("_")[-1]))

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    n_unevaluable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if "forecast" not in df.columns:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            gap = (pd.to_numeric(df[GAP_COL], errors="coerce").values.astype(float)
                   if GAP_COL in df.columns else np.full(len(df), np.nan))
            n = len(df)
            coin_lm = np.full(n, np.nan)
            if n > H:
                with np.errstate(divide="ignore", invalid="ignore"):
                    coin_lm[H:] = np.log(close[H:] / close[:-H])
            for i in range(n):
                if fc[i] == 0:
                    continue
                g = gap[i]
                m = coin_lm[i]
                if np.isfinite(g) and not np.isfinite(m):
                    # coin's 5-day move cannot be read inside the window: situation not evaluable
                    n_unevaluable += 1
                    continue
                n_active += 1
                in_sit = False
                if np.isfinite(g) and np.isfinite(m):
                    for k in (1, 2, 3):
                        if g >= k * 0.10 - EPS and m >= -k * 0.10 - EPS:
                            in_sit = True
                            break
                if in_sit and fc[i] < 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean lag: coin 5-day return minus market mean, minus coin's mean relative return"
    threshold = "confirm: mean < 0 with t <= -2 over >= 30 cases; reject: mean > 0 with t >= +2 over >= 30 cases"
    reading_sit = ("situation = raw gap >= k*0.10 and coin 5-day log move >= -k*0.10 for some k in 1..3, side short; "
                   "active bars in a window's first 5 rows (coin move unreadable) are left out of the check")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars agreeing": int(n_agree)},
            "decided_by": ("Fewer than 90% of the active forecast bars are short bars where the leaders-minus-coin "
                           "5-day gap is at least 0.10 log with the leaders' move non-negative (staircase)."),
            "reading": reading_sit,
        }

    # ---------------- 2. criterion ----------------
    rows = []  # coin, rel, is_case, gap, day
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            if n <= H:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            others = [pd.to_numeric(df[c], errors="coerce").values.astype(float)
                      for c in _other_close_cols(df)]
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            gap = (pd.to_numeric(df[GAP_COL], errors="coerce").values.astype(float)
                   if GAP_COL in df.columns else np.full(n, np.nan))
            days = _ts(df["timestamp"]).dt.floor("D")
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                r = c1 / c0 - 1.0
                mkt = [r]
                for oc in others:
                    a, b = oc[t], oc[t + H]
                    if np.isfinite(a) and np.isfinite(b) and a > 0:
                        mkt.append(b / a - 1.0)
                rel = r - float(np.mean(mkt))
                rows.append({"coin": coin, "rel": rel, "case": bool(fc[t] < 0),
                             "gap": gap[t], "day": str(days.iloc[t])})
    allr = pd.DataFrame(rows, columns=["coin", "rel", "case", "gap", "day"])
    if len(allr):
        coin_mean = allr.groupby("coin")["rel"].mean()
        allr["lag"] = allr["rel"] - allr["coin"].map(coin_mean)
        cases = allr[allr["case"]].copy()
    else:
        cases = allr.assign(lag=[])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_lag = float(cases["lag"].mean()) if n_cases else None
    t_stat = None
    if n_cases >= 2:
        dev = cases["lag"] - mean_lag
        s_day = dev.groupby(cases["day"]).sum()
        se = float(np.sqrt(np.sum(s_day.values ** 2)) / n_cases)
        if se > 0:
            t_stat = float(mean_lag / se)

    slope = None
    sub = cases[np.isfinite(cases["gap"].astype(float)) & np.isfinite(cases["lag"].astype(float))] if n_cases else cases
    if len(sub) >= 3 and np.std(sub["gap"].astype(float).values) > 0:
        slope = float(np.polyfit(sub["gap"].astype(float).values, sub["lag"].astype(float).values, 1)[0])
    sup_pass = None if slope is None else bool(slope < 0)

    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = ("Minimum not reached: fewer than 30 cases or cases on fewer than 20 distinct days "
                   f"({n_cases} cases on {n_days} days).")
    elif t_stat is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_lag < 0 and t_stat <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean lag below 0 with t <= -2 over at least 30 cases and the slope of lag on gap below 0."
        else:
            status = "inconclusive"
            decided = "Confirming t <= -2 but the slope of lag on the raw gap is not below 0."
    elif mean_lag > 0 and t_stat >= 2:
        status = "rejected"
        decided = "Mean lag above 0 with t >= +2 over at least 30 cases: the coin catches up with the market."
    else:
        status = "inconclusive"
        decided = "The day-clustered t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_lag,
                         "statistic": ({"name": "t clustered by day", "value": t_stat}
                                       if t_stat is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "OLS slope of lag on raw gap (behind) below 0",
                             "value": slope, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": (reading_sit + "; the market mean averages the coin's and every other coin's 5-day simple return "
                    "available at both ends, the coin's mean relative return is taken over its grid bars of all "
                    "windows, and the clustered t is the mean over sqrt(sum of per-day summed deviations squared)/n."),
    }
