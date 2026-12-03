import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_DAYS = 30

    def _ts(df):
        ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
        if ts.isna().all():
            ts = pd.to_datetime(df["timestamp"], unit="ms", utc=True, errors="coerce")
        return ts

    # ---------- 1. situation check: forecast active only after a 3-day fall, on the short side ----------
    n_active = 0
    n_agree = 0
    n_active_unknown = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            fall3 = np.full(n, np.nan)
            if n > 3:
                fall3[3:] = close[3:] / close[:-3] - 1.0
            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                if not np.isfinite(fall3[i]):
                    # 3-day return needs bars before the window's first recorded bar: not checkable
                    n_active_unknown += 1
                    continue
                n_active += 1
                if fall3[i] < 0 and f < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual short-side 10-bar move per case (vs coin's mean 10-bar return)"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passing; reject: mean < 0 with t <= -2"
    reading = ("Situation check uses the 3-day close-to-close return recomputed from prices inside each window "
               "(active bars in a window's first 3 bars, where it cannot be computed, are left out); "
               "cases are short bets (forecast more negative by >= 2 points from its lowest short level since the last bet, "
               "reset at flat) on bars whose recorded regime is rising and agitated, the first such bet in each "
               "10-bar grid cell from each window's first row, unusual move = -(r10 - coin mean grid 10-bar return over "
               "all windows), t with day-clustered standard error (G/(G-1) correction), and the median split puts "
               "|forecast| above the median in the upper half and at or below it in the lower half.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars agreeing": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars after a 3-day fall "
                           "(3-day return below 0), as the plan's Fidelity requires."
                           if n_active > 0 else "No active bar could be checked against the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin drift: mean of non-overlapping grid 10-bar returns over all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(close) - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, unusual, abs forecast)
    for coin, wins in bars.items():
        mu = drift.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            rt = df["regime_trend"].astype(str).str.lower().to_numpy()
            ra = df["regime_agitation"].astype(str).str.lower().to_numpy()
            days = _ts(df).dt.floor("D")
            n = len(df)
            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                f = fc[i]
                if f < 0:
                    m = -f
                    if m - ref >= BAND:
                        bet[i] = True
                        ref = m
                    else:
                        ref = min(ref, m)
                else:
                    ref = 0.0
            for start in range(0, n, H):
                for i in range(start, min(start + H, n)):
                    if bet[i] and rt[i] == "rising" and ra[i] == "agitated":
                        if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) \
                                and close[i] > 0 and np.isfinite(mu):
                            r = close[i + H] / close[i] - 1.0
                            cases.append((days.iloc[i], -(r - mu), abs(fc[i])))
                        break

    n_cases = len(cases)
    if n_cases:
        cdf = pd.DataFrame(cases, columns=["day", "u", "absf"]).dropna(subset=["u"])
    else:
        cdf = pd.DataFrame(columns=["day", "u", "absf"])
    n_cases = len(cdf)
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    mean_u = float(cdf["u"].mean()) if n_cases else None
    t_val = None
    if n_cases and n_days >= 2:
        dev = cdf["u"] - mean_u
        s = dev.groupby(cdf["day"]).sum().to_numpy()
        G = len(s)
        var = (G / (G - 1.0)) * np.sum(s ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        t_val = float(mean_u / se) if se > 0 else None

    sup_val, sup_pass = None, None
    if n_cases:
        med = cdf["absf"].median()
        up = cdf.loc[cdf["absf"] > med, "u"]
        lo = cdf.loc[cdf["absf"] <= med, "u"]
        if len(up) and len(lo):
            sup_val = float(up.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"independent days carrying cases": n_days, "cases": int(n_cases)}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than {MIN_DAYS} independent days carry cases ({n_days}), the plan's minimum."
    elif t_val is not None and mean_u > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual short-side move is positive with t >= 2 and the upper |forecast| half beats the lower half."
    elif t_val is not None and mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual short-side move is negative with t <= -2: the coins rebound or rise more than usual."
    elif t_val is not None and t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails (upper |forecast| half does not beat the lower half)."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual short-side move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, day-clustered SE", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "upper minus lower |forecast| half mean unusual move",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
