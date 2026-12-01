import numpy as np
import pandas as pd


def measure(bars):
    BAND = 2.0
    MIN_CASE_DAYS = 30
    FALL_COL = "debug_info.components.prior_fall.last_history_value"
    TOL = 1e-9

    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    n_undetermined = 0

    # ---------------- 2. Collect cases and drift ----------------
    case_rows = []   # (coin, day, next_ret, forecast)
    coin_rets = {}   # coin -> list of all bar-to-bar returns inside windows

    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float)
            high = pd.to_numeric(d["high"], errors="coerce").astype(float)
            low = pd.to_numeric(d["low"], errors="coerce").astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).astype(float)

            # Situation components from raw values and prices (within the window only)
            ret1 = close / close.shift(1) - 1.0
            rng = high - low
            rng_mean = rng.rolling(20, min_periods=20).mean()  # includes current bar (exclude_current = 0)
            wide = rng / rng_mean

            # fall5: recorded raw value of the identical component when present, else recomputed
            if FALL_COL in d.columns:
                fall_rec = pd.to_numeric(d[FALL_COL], errors="coerce").astype(float)
            else:
                fall_rec = pd.Series(np.nan, index=d.index)
            r5_lag = close.shift(1) / close.shift(6) - 1.0
            vol20 = ret1.shift(1).rolling(20, min_periods=20).std(ddof=1)
            fall_calc = r5_lag / (vol20 * np.sqrt(5.0))
            fall5 = fall_rec.where(fall_rec.notna(), fall_calc)

            for i in range(len(d)):
                f = fc.iloc[i]
                if f == 0:
                    continue
                u, wd, fl = ret1.iloc[i], wide.iloc[i], fall5.iloc[i]
                if pd.isna(u) or pd.isna(wd) or pd.isna(fl):
                    n_undetermined += 1
                    continue
                n_active += 1
                situ = (u > 0) and (wd > 1.0) and (fl <= -1.0 + TOL)
                if situ and f < 0:
                    n_agree += 1

            # next-bar returns inside the window (horizon 1: every bar is its own grid cell)
            nxt = close.shift(-1) / close - 1.0
            rets_all.extend([x for x in nxt.values if np.isfinite(x)])

            # cases: the forecast moving on the short side by at least the band from its
            # lowest short level since the last bet (from 0 after flat or change of side)
            ref = 0.0
            for i in range(len(d)):
                f = fc.iloc[i]
                m = -f if f < 0 else 0.0
                if m <= 0:
                    ref = 0.0
                    continue
                if m - ref >= BAND - TOL:
                    r = nxt.iloc[i]
                    if np.isfinite(r):
                        case_rows.append((coin, d["timestamp"].iloc[i].floor("D"), float(r), float(f)))
                    ref = m
                else:
                    ref = min(ref, m)
        coin_rets[coin] = rets_all

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Wide is the bar's range over the mean range of the last 20 bars including the current one "
               "(exclude_current = 0), fall5 is the recorded prior_fall raw value (recomputed from closes where absent) "
               "and active bars whose situation cannot be computed from the window's own bars are left out of the "
               "agreement; a case is a forecast move of at least 2 points further short from its lowest short level "
               "since the last bet, the t clusters cases by UTC day, and the supporting check splits cases into size "
               "strictly above the median versus at or below it.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars undetermined": int(n_undetermined)},
            "decided_by": ("Fewer than 90 % of the active bars are short bars on an up day with range ratio above 1 "
                           "and a prior 5-day vol-scaled return at most -1, as the Fidelity's situation requires."
                           if agreement is not None else
                           "No active bar on which the plan's situation could be checked."),
            "reading": reading,
        }

    drift = {c: (float(np.mean(v)) if len(v) else 0.0) for c, v in coin_rets.items()}

    if case_rows:
        cases = pd.DataFrame(case_rows, columns=["coin", "day", "ret", "fc"])
        cases["unusual"] = -(cases["ret"] - cases["coin"].map(drift))
    else:
        cases = pd.DataFrame(columns=["coin", "day", "ret", "fc", "unusual"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_u = float(cases["unusual"].mean()) if n_cases else None
    t_val = None
    if n_cases and n_days > 1:
        dev = cases["unusual"] - mean_u
        s_d = dev.groupby(cases["day"]).sum().values
        var = (n_days / (n_days - 1.0)) * np.sum(s_d ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_val = float(mean_u / se)

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        size = cases["fc"].abs()
        med = float(size.median())
        big = cases.loc[size > med, "unusual"]
        small = cases.loc[size <= med, "unusual"]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"case-days": n_days, "cases": n_cases}

    if n_days < MIN_CASE_DAYS:
        status = "not observable"
        decided = f"Only {n_days} case-days, fewer than the plan's minimum of 30."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither confirm nor reject is met."
    elif t_val >= 2 and mean_u > 0:
        if sup_pass:
            status = "confirmed"
            decided = ("The mean unusual move in the short direction is positive with t >= 2 on at least 30 "
                       "case-days and the larger-size half beats the smaller-size half.")
        else:
            status = "inconclusive"
            decided = "t >= 2 but the supporting check (larger-size half minus smaller-size half above 0) fails."
    elif t_val <= -2 and mean_u < 0:
        status = "rejected"
        decided = ("The mean unusual move in the short direction is negative with t <= -2 on at least 30 "
                   "case-days: the next day rises more than the coin's drift.")
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "mean next-day unusual move on the cases, short direction",
            "value": mean_u,
            "statistic": ({"name": "t of the mean, cases pooled by day", "value": t_val}
                          if t_val is not None else None),
            "threshold": "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; on at least 30 case-days",
        },
        "supporting_check": {
            "name": "mean unusual move, larger-size half minus smaller-size half",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
