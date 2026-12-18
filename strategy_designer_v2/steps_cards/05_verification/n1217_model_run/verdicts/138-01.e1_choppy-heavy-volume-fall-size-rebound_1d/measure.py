import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    BAND = 2.0
    MIN_DAYS = 30
    PPV = "debug_info.components.scaled_fall.post_pipeline_value"

    def fnum(x):
        if x is None:
            return None
        try:
            x = float(x)
        except Exception:
            return None
        return None if not np.isfinite(x) else x

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            vol = pd.to_numeric(d["volume"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            prior_mean = vol.shift(1).rolling(20, min_periods=20).mean()
            vol_ratio = vol / prior_mean
            day_move = close / close.shift(1) - 1.0
            active = fc != 0
            computable = vol_ratio.notna() & day_move.notna() & np.isfinite(vol_ratio)
            situation = (vol_ratio >= 1.5 - 1e-9) & (day_move < 0)
            sel = active & computable
            n_active += int(sel.sum())
            n_agree += int((sel & situation & (fc > 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": fnum(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are down closes on volume at least 1.5x the prior 20-bar mean with a positive (long) forecast, so the config does not do what the plan's Fidelity says.",
            "reading": "The situation is rebuilt from prices inside each window (volume over the mean of the 20 previous bars, close below the previous close); active bars where it cannot be computed (first 20 bars of a window) are left out of the share.",
        }

    # ---------- 2. criterion ----------
    # coin's mean 2-bar return over all windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if len(rets) else np.nan

    cases = []  # (day, forecast_ppv, excess)
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            if PPV in d.columns:
                ppv = pd.to_numeric(d[PPV], errors="coerce").to_numpy(dtype=float)
            else:
                ppv = np.full(len(d), np.nan)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            days = ts.dt.floor("D")
            # bets: rise of the long forecast of at least BAND from its lowest level since last bet
            low = 0.0
            bet = np.zeros(len(d), dtype=bool)
            for i in range(len(d)):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND - 1e-12:
                    bet[i] = True
                    low = f
                else:
                    low = min(low, f)
            # one case per 2-bar grid cell (first bet in the cell)
            seen = set()
            for i in np.where(bet)[0]:
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= len(d):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                if not np.isfinite(ppv[i]) or not np.isfinite(coin_mean.get(coin, np.nan)):
                    continue
                r = c[i + H] / c[i] - 1.0
                cases.append((days.iloc[i], float(ppv[i]), r - coin_mean[coin]))

    n_cases = len(cases)
    n_days = len(set(x[0] for x in cases)) if n_cases else 0

    slope = None
    t_slope = None
    mean_excess = None
    if n_cases >= 3:
        day_keys = [x[0] for x in cases]
        f = np.array([x[1] for x in cases])
        y = np.array([x[2] for x in cases])
        mean_excess = float(np.mean(y))
        X = np.column_stack([np.ones(n_cases), f])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            groups = {}
            for k, dk in enumerate(day_keys):
                groups.setdefault(dk, []).append(k)
            G = len(groups)
            meat = np.zeros((2, 2))
            for idx in groups.values():
                s = X[idx].T @ e[idx]
                meat += np.outer(s, s)
            if G > 1:
                V = XtX_inv @ meat @ XtX_inv * (G / (G - 1.0))
                se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
                slope = float(beta[1])
                t_slope = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
            else:
                slope = float(beta[1])
    elif n_cases > 0:
        mean_excess = float(np.mean([x[2] for x in cases]))

    support_passed = None if mean_excess is None else bool(mean_excess > 0)

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent case-days, below the plan's minimum of 30."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, which meets neither the confirm nor the reject rule."
    elif t_slope >= 2 and support_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess 2-bar return of the cases is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger falls rebound less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return of the cases is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    reading = ("Cases are long bets (forecast rising at least 2 points from its lowest level since the last bet), "
               "the first bet in each 2-bar cell of each window's grid, regressed by OLS on post_pipeline_value with "
               "standard errors clustered by UTC day (CR1, G/(G-1)), the coin's mean 2-bar return taken on the "
               "non-overlapping grid of all its windows; the plan's 'fewer than 30 case-days' is reported as "
               "'not observable' per the workflow's minimum-count rule, and situation bars that cannot be computed "
               "(first 20 bars of a window) are left out of the agreement.")

    return {
        "status": status,
        "situation_check": {"agreement": fnum(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": "slope of excess 2-bar return on forecast (post_pipeline_value)",
            "value": fnum(slope),
            "statistic": {"name": "slope t, case deviations summed per day", "value": fnum(t_slope)} if t_slope is not None else None,
            "threshold": "confirm if t >= 2 (with mean excess > 0); reject if t <= -2; at least 30 independent case-days",
        },
        "supporting_check": {
            "name": "mean excess 2-bar return of cases > 0",
            "value": fnum(mean_excess),
            "passed": support_passed,
        },
        "counts": {"independent case-days": int(n_days), "cases": int(n_cases)},
        "decided_by": decided,
        "reading": reading,
    }
