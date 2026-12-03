import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    RAW = "debug_info.components.depth.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            raw = (pd.to_numeric(d[RAW], errors="coerce").values.astype(float)
                   if RAW in d.columns else np.full(len(d), np.nan))
            prev = np.concatenate([[np.nan], close[:-1]])
            for i in range(len(d)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                if not np.isfinite(prev[i]) or not np.isfinite(close[i]) or not np.isfinite(raw[i]):
                    continue  # rows missing a needed value are left out
                n_active += 1
                up_day = close[i] > prev[i]
                below_high = raw[i] < 0
                if up_day and below_high and f < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    threshold_txt = "confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2; fewer than 30 independent days: not observable"
    mname = "slope of short-direction excess 10-bar return on |forecast| (day-clustered t)"
    reading = ("Situation = close above the prior close in the same window and raw depth below 0 on bars with forecast < 0 "
               "(first bar of a window and bars with no raw value left out); a case is the first short bet (rise of the short "
               "forecast by >= 2 points from its lowest level since the last bet, reset at flat) in each 10-bar grid cell from "
               "each window's first row, all coins in the record used; holding = mean of non-overlapping 10-bar returns on "
               "the same grid over all the coin's windows; the slope's t uses a day-clustered (CR1) standard error, and the "
               "30 minimum is read on the number of distinct case days.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mname, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are up days closing below the 20-day high "
                           "with a short forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # holding: coin's mean 10-bar return over all windows (non-overlapping grid)
    hold = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        hold[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        if not np.isfinite(hold.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            ref = 0.0
            bets = np.zeros(len(d), dtype=bool)
            for i in range(len(d)):
                f = fc[i]
                if not np.isfinite(f) or f >= 0:
                    ref = 0.0
                    continue
                mag = -f
                if mag - ref >= BAND:
                    bets[i] = True
                    ref = mag
                else:
                    ref = min(ref, mag)
            for start in range(0, len(d), H):
                idx = np.where(bets[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + idx[0]
                if t + H >= len(d):
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                ex = -(r - hold[coin])
                xs.append(abs(fc[t]))
                ys.append(ex)
                days.append(str(ts.iloc[t].date()) if pd.notna(ts.iloc[t]) else f"{coin}-{w}-{t}")

    n_cases = len(xs)
    n_days = len(set(days))
    counts = {"cases": int(n_cases), "cases (independent days)": int(n_days)}
    mean_ex = float(np.mean(ys)) if n_cases > 0 else None

    slope = None
    tval = None
    if n_cases >= 3 and n_days >= 2:
        x = np.asarray(xs, float)
        y = np.asarray(ys, float)
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            u = y - X @ beta
            dser = pd.Series(days)
            meat = np.zeros((2, 2))
            for g, ix in dser.groupby(dser).groups.items():
                ix = np.asarray(list(ix))
                s = X[ix].T @ u[ix]
                meat += np.outer(s, s)
            G = n_days
            adj = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0)) if n_cases > 2 else 1.0
            V = adj * XtX_inv @ meat @ XtX_inv
            se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(beta[1] / se) if np.isfinite(se) and se > 0 else None

    sup_pass = (mean_ex > 0) if mean_ex is not None else None
    supporting = {"name": "mean short-direction excess 10-bar return over cases > 0",
                  "value": mean_ex, "passed": sup_pass}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent case days, under the plan's minimum of 30 cases (independent days)."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return over the cases is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: deeper closes are followed by smaller falls, or by rises."
    elif tval >= 2:
        status = "inconclusive"
        decided = "A confirming slope (t >= 2) with a mean excess return at or below 0 is inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": mname,
            "value": slope,
            "statistic": ({"name": "day-clustered OLS slope t", "value": tval} if tval is not None else None),
            "threshold": threshold_txt,
        },
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
