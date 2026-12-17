import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_DAYS = 30
    PERIOD, SIDE, CLUSTER_BAND, MIN_TOUCHES = 90, 2, 0.02, 3
    HCOL = "debug_info.components.height_above_low20.last_history_value"

    def touches_count(low, close, t):
        # SwingHighClusterCountComponent, pivot low, level above, form count, side 2, period 90, band 2 %.
        start = t - PERIOD + 1
        piv = []
        for i in range(max(start, SIDE), t - SIDE + 1):
            seg = low[i - SIDE:i + SIDE + 1]
            if np.isnan(low[i]) or np.any(np.isnan(seg)):
                continue
            if low[i] <= np.min(seg) and low[i] < np.min(low[i - SIDE:i]):
                piv.append(low[i])
        if not piv:
            return 0
        piv = np.array(piv)
        above = piv[piv > close[t]]
        if above.size == 0:
            return 0
        level = above.min()
        return int(np.sum(np.abs(piv - level) / level <= CLUSTER_BAND))

    n_active = 0
    n_agree = 0
    cases = []
    drift = {}

    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            n = len(df)
            for p in range(0, n - H, H):
                if close[p] > 0 and np.isfinite(close[p]) and np.isfinite(close[p + H]):
                    grid_rets.append(close[p + H] / close[p] - 1)
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            close = df["close"].astype(float).values
            low = df["low"].astype(float).values
            fc = df["forecast"].astype(float).fillna(0.0).values
            reg = df["regime"].astype(str).values
            hval = df[HCOL].astype(float).values if HCOL in df.columns else np.full(n, np.nan)
            ts = pd.to_datetime(df["timestamp"], utc=True)

            # --- situation check ---
            for t in range(n):
                if fc[t] == 0:
                    continue
                n_active += 1
                if t >= PERIOD - 1:
                    in_sit = touches_count(low, close, t) >= MIN_TOUCHES
                else:
                    in_sit = reg[t] == "trending"
                graded_ok = not (np.isfinite(hval[t]) and hval[t] < 0)
                if in_sit and fc[t] < 0 and graded_ok:
                    n_agree += 1

            # --- bets (rise of the short forecast of at least the band) ---
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for t in range(n):
                m = -fc[t] if fc[t] < 0 else 0.0
                if m == 0:
                    ref = 0.0
                    continue
                ref = min(ref, m)
                if m - ref >= BAND:
                    bet[t] = True
                    ref = m

            # --- one case per 10-bar grid cell ---
            for c0 in range(0, n, H):
                for t in range(c0, min(c0 + H, n)):
                    if bet[t] and reg[t] == "trending":
                        if t + H < n and np.isfinite(close[t]) and np.isfinite(close[t + H]) \
                                and np.isfinite(drift[coin]):
                            r = close[t + H] / close[t] - 1
                            cases.append({
                                "day": ts.iloc[t].strftime("%Y-%m-%d"),
                                "x": -(r - drift[coin]),
                                "absf": abs(fc[t]),
                            })
                        break

    agreement = n_agree / n_active if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9
    reading = ("A case is the first bar of each 10-bar grid cell (from each window's first row) where the detector's "
               "regime is 'trending' and the short forecast rises at least 2 points from its lowest level since its last bet; "
               "the t clusters deviations by UTC day with a G/(G-1) correction; the supporting check splits at the median "
               "|forecast| with ties in the lower half; the 90-day touch count is recomputed from prices where the window holds "
               "90 bars, otherwise the recorded detector regime stands in for it.")
    threshold = "confirm: mean > 0 with t >= 2 and check > 0; reject: mean < 0 with t <= -2; at least 30 distinct case days"
    mm_name = "mean short-side 10-bar excess move over holding, per case"

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct case days": 0, "cases": 0},
            "decided_by": "The forecast is never active, so there are fewer than 30 distinct case days.",
            "reading": reading,
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct case days": None, "cases": None},
            "decided_by": ("Fewer than 90 % of the active bars are short bars with the close under a swing low touched "
                           "3+ times within 2 % in 90 days (and above its 20-day low)."),
            "reading": reading,
        }

    cdf = pd.DataFrame(cases, columns=["day", "x", "absf"])
    n_cases = len(cdf)
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"distinct case days": n_days, "cases": n_cases}

    mean = float(cdf["x"].mean()) if n_cases else None
    tstat = None
    if n_cases >= 2:
        dev = cdf["x"] - mean
        D = dev.groupby(cdf["day"]).sum().values
        G = len(D)
        if G >= 2:
            var = np.sum(D ** 2) / n_cases ** 2 * G / (G - 1)
            if var > 0:
                tstat = float(mean / np.sqrt(var))

    check_val = None
    check_pass = None
    if n_cases >= 2:
        med = cdf["absf"].median()
        up = cdf.loc[cdf["absf"] > med, "x"]
        lo = cdf.loc[cdf["absf"] <= med, "x"]
        if len(up) > 0 and len(lo) > 0:
            check_val = float(up.mean() - lo.mean())
            check_pass = bool(check_val > 0)
        else:
            check_pass = False

    main = {"name": mm_name, "value": mean,
            "statistic": {"name": "t with cases summed per day", "value": tstat} if tstat is not None else None,
            "threshold": threshold}
    sup = {"name": "upper minus lower |forecast| half, mean excess move", "value": check_val, "passed": check_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case days, below the plan's minimum of 30."
    elif tstat is not None and mean > 0 and tstat >= 2 and check_pass:
        status = "confirmed"
        decided = "The mean is above 0 with t >= 2 and the supporting check is above 0."
    elif tstat is not None and mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "The mean is below 0 with t <= -2: the coin rises beyond its drift after such breaks."
    elif tstat is not None and mean > 0 and tstat >= 2:
        status = "inconclusive"
        decided = "A confirming t with the supporting check at or below 0."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
