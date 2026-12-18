import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    BAND = 2.0
    VOLP = 20
    MIN_CASES = 30
    MIN_DAYS = 20

    def _sharp_fall_variants(close):
        # VolatilityScaledReturnComponent(period 1, vol_period 20, lag 2):
        # the 1-bar return of bar t-2 over the std of daily returns over 20 bars.
        r = close.pct_change()
        sd_incl = r.rolling(VOLP, min_periods=VOLP).std(ddof=1)
        sd_excl = sd_incl.shift(1)
        z_incl = (r / sd_incl).shift(2)
        z_excl = (r / sd_excl).shift(2)
        return z_incl, z_excl

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            z1, z2 = _sharp_fall_variants(close)
            slide = close / close.shift(2) - 1.0
            for i in range(len(d)):
                if fc.iloc[i] == 0:
                    continue
                a, b, s = z1.iloc[i], z2.iloc[i], slide.iloc[i]
                if (pd.isna(a) and pd.isna(b)) or pd.isna(s):
                    continue  # not computable from the window's own prices
                n_active += 1
                sharp = (not pd.isna(a) and a <= -2.0) or (not pd.isna(b) and b <= -2.0)
                if sharp and s < 0 and fc.iloc[i] < 0:
                    n_agree += 1

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "abs(forecast)-weighted mean short-side 20-bar unusual move over new short bets"
    threshold = "confirm: > 0 with t >= 2 and supporting slope > 0; reject: < 0 with t <= -2"
    reading = ("The sharp fall is recomputed from closes as bar t-2's simple return over the 20-bar std of "
               "daily returns (window ending at or just before that bar, either counted), bars whose value "
               "cannot be computed inside the window are left out of the check, and the slide is close[t] < "
               "close[t-2]; a case is a new short bet (a rise of abs(forecast) of at least 2 points from its "
               "lowest level since the last bet, from 0 after a flat) taken once per 20-bar grid cell of each "
               "window (the first one), the drift is the coin's mean 20-bar return on the grid of all its windows, "
               "the t sums weighted deviations per day, the slope is an unweighted OLS, and the plan's minimum "
               "counts (30 cases, 20 days) give 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": ("Fewer than 90% of the active bars are bars two days after a sharp fall (<= -2 usual "
                           "moves) with the close below the fall day's close and a short forecast"
                           if agreement is not None else
                           "No active bar on which the plan's situation could be checked"),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, abs_fc, ret)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] != 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            ref = 0.0
            prev_side = 0
            used_cells = set()
            for i in range(n):
                f = fc[i]
                side = -1 if f < 0 else (1 if f > 0 else 0)
                if side != -1:
                    ref = 0.0
                    prev_side = side
                    continue
                m = abs(f)
                if prev_side != -1:
                    ref = 0.0
                prev_side = -1
                if m - ref >= BAND:
                    ref = m
                    cell = i // H
                    if cell in used_cells:
                        continue
                    used_cells.add(cell)
                    if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] != 0:
                        if pd.isna(ts.iloc[i]):
                            continue
                        cases.append((coin, ts.iloc[i].normalize(), m, close[i + H] / close[i] - 1.0))
                else:
                    ref = min(ref, m)

    rows = [(c, day, a, -(r - drift[c])) for (c, day, a, r) in cases if np.isfinite(drift.get(c, np.nan))]
    n_cases = len(rows)
    days = sorted(set(r[1] for r in rows))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    value = None
    tval = None
    slope = None
    if n_cases > 0:
        wts = np.array([r[2] for r in rows], dtype=float)
        u = np.array([r[3] for r in rows], dtype=float)
        sw = wts.sum()
        if sw > 0:
            value = float(np.sum(wts * u) / sw)
            dser = pd.Series(wts * (u - value), index=[r[1] for r in rows])
            s_d = dser.groupby(level=0).sum().values
            G = len(s_d)
            if G > 1:
                var = (G / (G - 1.0)) * np.sum(s_d ** 2) / sw ** 2
                if var > 0:
                    tval = float(value / np.sqrt(var))
        if n_cases >= 3 and np.ptp(wts) > 0:
            slope = float(stats.linregress(wts, u).slope)

    slope_pass = None if slope is None else bool(slope > 0)
    stat = {"name": "t of the weighted mean, clustered by day", "value": tval} if tval is not None else None
    main = {"name": main_name, "value": value, "statistic": stat, "threshold": threshold}
    supp = {"name": "OLS slope of short-side unusual move on abs(forecast)", "value": slope, "passed": slope_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (need 30) and {n_days} distinct days "
                   f"(need 20).")
    elif tval is None or value is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tval >= 2 and slope_pass:
        status = "confirmed"
        decided = "Confirm: the weighted mean short-side unusual move is above 0 with t >= 2 and the supporting slope is positive."
    elif value < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject: the weighted mean short-side unusual move is below 0 with t <= -2."
    elif tval >= 2:
        status = "inconclusive"
        decided = "Inconclusive: t >= 2 with a supporting slope at or below 0 (or not computable)."
    else:
        status = "inconclusive"
        decided = "Inconclusive: t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
