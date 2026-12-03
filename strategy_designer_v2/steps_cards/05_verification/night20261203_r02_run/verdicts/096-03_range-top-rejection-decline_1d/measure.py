import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    PERIOD = 30
    MIN_DAYS = 30

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    n_active_uncheckable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            high = pd.to_numeric(d["high"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            prior_high = high.shift(1).rolling(PERIOD, min_periods=PERIOD).max()
            situation = (high >= prior_high) & (close < prior_high)
            active = fc != 0
            checkable = prior_high.notna() & high.notna() & close.notna()
            n_active_uncheckable += int((active & ~checkable).sum())
            act_chk = active & checkable
            n_active += int(act_chk.sum())
            n_agree += int((act_chk & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    reading = (
        "The situation is rebuilt per window from prices (high at or above the max high of the prior 30 bars, close below it), "
        "active bars without 30 prior bars in their window are left out of the agreement; a case is a short bet "
        "(forecast deepening on the short side by at least 2 points from its shallowest level since the last bet, from 0 after flat), "
        "the first such bet in each cell of a 3-bar grid counted from each window's first row, with its 3-bar return from that bar's close "
        "inside the window; the drift is the coin's mean 3-bar return on the same grid over all its windows; the t clusters cases by UTC day; "
        "the median split puts cases with |forecast| above the median in the upper half and the rest in the lower half; "
        "fewer than 30 case-days is reported as not observable."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active,
                       "active bars without 30 prior bars": n_active_uncheckable},
            "decided_by": ("Fewer than 90 % of the active bars are short bars where the high reached the prior 30-day high "
                           "and the close fell back below it, so the forecast does not follow the plan's situation and side."
                           if agreement is not None else
                           "No active bar could be checked against the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    cases = []  # (coin, day, return, |forecast|)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            # drift grid
            for p in range(0, n - H, H):
                c0, c1 = close[p], close[p + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)
            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                m = -fc[i] if fc[i] < 0 else 0.0
                if m <= 0:
                    ref = 0.0
                    continue
                if m - ref >= BAND:
                    bet[i] = True
                    ref = m
                else:
                    ref = min(ref, m)
            # once per grid cell
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                coin_cases.append((coin, ts.iloc[t].floor("D"), c1 / c0 - 1.0, abs(fc[t])))
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan
        cases.extend(coin_cases)

    rows = [(c, day, -(r - drift[c]), af) for (c, day, r, af) in cases if np.isfinite(drift.get(c, np.nan))]
    n_cases = len(rows)
    days = pd.Series([r[1] for r in rows])
    n_days = int(days.nunique()) if n_cases else 0

    mean_u = None
    t_main = None
    if n_cases > 0:
        u = np.array([r[2] for r in rows], dtype=float)
        mean_u = float(u.mean())
        dev = pd.Series(u - u.mean()).groupby(days.values).sum()
        g = len(dev)
        if g >= 2:
            var = (dev.values ** 2).sum() * g / (g - 1) / (n_cases ** 2)
            se = np.sqrt(var)
            t_main = float(mean_u / se) if se > 0 else None

    sup_t = None
    sup_diff = None
    if n_cases > 0:
        af = np.array([r[3] for r in rows], dtype=float)
        u = np.array([r[2] for r in rows], dtype=float)
        med = np.median(af)
        up = u[af > med]
        lo = u[af <= med]
        if len(up) >= 2 and len(lo) >= 2:
            sup_diff = float(up.mean() - lo.mean())
            tt = stats.ttest_ind(up, lo, equal_var=False)
            if np.isfinite(tt.statistic):
                sup_t = float(tt.statistic)
    sup_passed = (sup_t > 0) if sup_t is not None else None

    counts = {"independent case-days": n_days, "cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent case-days, under the plan's minimum of 30."
    elif t_main is None:
        status = "inconclusive"
        decided = "The main t could not be computed, which meets neither the confirm nor the reject rule."
    elif t_main >= 2 and mean_u > 0:
        if sup_t is not None and sup_t > 0:
            status = "confirmed"
            decided = "The main t is 2 or more with a positive mean and the supporting Welch t is above 0."
        elif sup_t is not None and sup_t <= -2:
            status = "rejected"
            decided = "The main t is 2 or more but the supporting Welch t is -2 or less: longer shadows are followed by smaller falls."
        else:
            status = "inconclusive"
            decided = "The main t is 2 or more but the supporting check does not pass, so the result is inconclusive."
    elif t_main <= -2:
        status = "rejected"
        decided = "The main t is -2 or less: the coin rises more than its drift after these days."
    else:
        status = "inconclusive"
        decided = "The main t is between -2 and 2 (or its mean is not positive), meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "mean short-direction unusual 3-bar move per case",
            "value": mean_u,
            "statistic": ({"name": "t of the mean, cases clustered by day", "value": t_main}
                          if t_main is not None else None),
            "threshold": "confirm: t >= 2 with positive mean; reject: t <= -2",
        },
        "supporting_check": {
            "name": "upper minus lower |forecast| half, Welch t",
            "value": sup_t,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
