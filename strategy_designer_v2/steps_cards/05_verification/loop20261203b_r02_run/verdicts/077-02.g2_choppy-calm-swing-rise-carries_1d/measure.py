import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 20
    RAW_COL = "debug_info.components.swing_scaled_rise.last_history_value"

    # ---------- 1. Situation check: raw swing-scaled 14-day return > 0, side long ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if RAW_COL in df.columns:
                raw = pd.to_numeric(df[RAW_COL], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                n_active += 1
                r = raw[i]
                if np.isnan(r):
                    # component not recorded: recompute the sign of the 14-day return from prices (same window)
                    if i >= 14 and close[i - 14] > 0:
                        r = close[i] / close[i - 14] - 1.0
                    else:
                        r = np.nan
                situation = (not np.isnan(r)) and r > 0
                if situation and fc[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are bars with a positive "
                           "14-day swing-scaled return and a long forecast, as the plan's situation and side require."),
            "reading": "none",
        }

    # ---------- 2. Coin drift: mean 7-bar return on the non-overlapping grid of all windows ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            close = df["close"].astype(float).values
            for i in range(0, len(close), H):
                if i + H < len(close) and close[i] > 0:
                    rets.append(close[i + H] / close[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. Cases: bets (forecast rise >= 2 from its lowest long level since last bet), once per grid cell ----------
    cases = []  # (day, unusual, forecast)
    for coin, wins in bars.items():
        if np.isnan(drift[coin]):
            continue
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            ref = 0.0
            bet = np.zeros(len(df), dtype=bool)
            for i in range(len(df)):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                ref = min(ref, f)
                if f - ref >= BAND:
                    bet[i] = True
                    ref = f
            for start in range(0, len(df), H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= len(df) or not (close[t] > 0):
                    continue
                ret = close[t + H] / close[t] - 1.0
                if np.isnan(ret):
                    continue
                cases.append((ts.iloc[t].strftime("%Y-%m-%d"), ret - drift[coin], float(fc[t])))

    n = len(cases)
    days = sorted(set(c[0] for c in cases))
    G = len(days)
    counts = {"cases": int(n), "distinct days": int(G)}

    mean_u = None
    t_stat = None
    diff = None
    support_passed = None
    if n > 0:
        u = np.array([c[1] for c in cases], dtype=float)
        d = np.array([c[0] for c in cases])
        f = np.array([c[2] for c in cases], dtype=float)
        mean_u = float(u.mean())
        dev = u - mean_u
        sums = pd.Series(dev).groupby(d).sum().values
        if G > 1:
            var_mean = (G / (G - 1.0)) * np.sum(sums ** 2) / (n ** 2)
            se = np.sqrt(var_mean)
            t_stat = float(mean_u / se) if se > 0 else None
        med = float(np.median(f))
        upper = u[f > med]
        lower = u[f <= med]
        if len(upper) > 0 and len(lower) > 0:
            diff = float(upper.mean() - lower.mean())
            support_passed = bool(diff > 0)
        else:
            support_passed = False

    main = {
        "name": "mean unusual 7-bar move after a bet (return minus coin's mean 7-bar return)",
        "value": mean_u,
        "statistic": {"name": "t of the mean, cases of one day taken together", "value": t_stat} if t_stat is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 over at least 30 cases; reject: mean < 0 with t <= -2 over at least 30 cases",
    }
    support = {
        "name": "upper-half minus lower-half mean unusual move (split at median forecast)",
        "value": diff,
        "passed": support_passed,
    }

    if n < MIN_CASES or G < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum count not reached: {n} cases (minimum 30) and {G} distinct days (minimum 20).")
    elif t_stat is not None and mean_u > 0 and t_stat >= 2 and support_passed:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 over at least 30 cases and the upper half's mean exceeds the lower half's."
    elif t_stat is not None and mean_u < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2 over at least 30 cases."
    else:
        status = "inconclusive"
        if t_stat is not None and t_stat >= 2:
            decided = "t >= 2 but the upper half's mean unusual move does not exceed the lower half's."
        else:
            decided = "t lies between -2 and 2."

    reading = ("Situation = raw swing_scaled_rise value > 0 (recomputed as the 14-day return's sign where not recorded) with a long forecast; "
               "a bet is a forecast rise >= 2 from its lowest positive level since the last bet (reset to 0 when flat), "
               "the first bet in each 7-bar cell from each window's first row is the case, cases without 7 bars ahead in the window are dropped; "
               "the day-clustered t uses per-day summed deviations with a G/(G-1) correction; "
               "the upper half is forecast > median, the lower half forecast <= median; "
               "fewer than 30 cases or 20 distinct days is treated as a minimum count (not observable).")

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": passed},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
