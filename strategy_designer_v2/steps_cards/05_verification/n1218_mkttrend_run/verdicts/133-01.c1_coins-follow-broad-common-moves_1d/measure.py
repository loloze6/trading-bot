import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    MM_COL = "debug_info.components.market_move.last_history_value"

    def _closes(df):
        """Close of the coin plus the 11 other coins of the run, as columns."""
        cols = ["close"] + [c for c in df.columns
                            if c.startswith("other_close_")]
        return df[cols].apply(pd.to_numeric, errors="coerce")

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    # gather per-coin grid samples for the criterion at the same time
    all_grid_returns = {}   # coin -> list of 5-bar returns on the grid (all grid bars)
    cases = []              # (coin, day, forecast, ret)

    for coin, wins in bars.items():
        all_grid_returns.setdefault(coin, [])
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)

            # breadth of the run's coins (recomputed: the detector's component is not recorded)
            cl = _closes(df)
            lr = np.log(cl / cl.shift(1))
            up = (lr > 0).sum(axis=1)
            dn = (lr < 0).sum(axis=1)
            cnt = lr.notna().sum(axis=1)
            daily = (up - dn) / cnt.replace(0, np.nan)
            breadth = daily.rolling(3, min_periods=1).mean().values

            # market move raw value (recorded on active bars; recomputed elsewhere)
            mkt_re = lr.mean(axis=1, skipna=True).rolling(3, min_periods=1).sum().values
            if MM_COL in df.columns:
                mm = pd.to_numeric(df[MM_COL], errors="coerce").values
                mm = np.where(np.isnan(mm), mkt_re, mm)
            else:
                mm = mkt_re

            active = fc != 0
            for i in np.where(active)[0]:
                n_active += 1
                b = breadth[i]
                situation = (not np.isnan(b)) and b != 0
                side_ok = (not np.isnan(mm[i])) and np.sign(fc[i]) == np.sign(mm[i]) and mm[i] != 0
                if situation and side_ok:
                    n_agree += 1

            # grid of non-overlapping 5-bar returns, positions 0, 5, 10, ... of the window
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if np.isnan(c0) or np.isnan(c1) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_grid_returns[coin].append(r)
                if fc[i] != 0:
                    cases.append((coin, ts.iloc[i].strftime("%Y-%m-%d"), float(fc[i]), float(r)))

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "t of the slope of the 5-bar excess return on the forecast, cases summed per day"
    threshold = "t >= 2 confirms (with the supporting check), t <= -2 rejects"
    reading = ("Breadth is recomputed from the closes of the coin and its 11 other coins (log-return sign, mean over "
               "the last 3 bars of the window) and the expected side is the sign of the market move's raw value; "
               "cases are grid bars 0,5,10,... of each window with a non-zero forecast and a full 5-bar return; "
               "the drift is the coin's mean 5-bar grid return over all its windows; the slope's t uses OLS with "
               "intercept and a day-clustered standard error (each day's x*residual summed into one observation, "
               "factor G/(G-1)); the top third is the ceil(n/3) cases with the largest |forecast|.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None, "active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the 3-day breadth of "
                           "the run's coins is non-zero with the forecast signed like the common 3-day move."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    drift = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in all_grid_returns.items()}
    rows = [(c, d, f, r - drift[c]) for (c, d, f, r) in cases if not np.isnan(drift[c])]
    n_cases = len(rows)
    days = [r[1] for r in rows]
    n_days = len(set(days))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    slope = None
    t = None
    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        x = np.array([r[2] for r in rows], dtype=float)
        y = np.array([r[3] for r in rows], dtype=float)
        xd = x - x.mean()
        sxx = float(np.sum(xd ** 2))
        if sxx > 0:
            slope = float(np.sum(xd * (y - y.mean())) / sxx)
            a = y.mean() - slope * x.mean()
            e = y - a - slope * x
            s = pd.Series(xd * e).groupby(pd.Series(days)).sum().values
            G = len(s)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(s ** 2)) / sxx ** 2
                if var > 0:
                    t = float(slope / np.sqrt(var))
        k = int(np.ceil(n_cases / 3.0))
        order = np.argsort(-np.abs(x), kind="mergesort")[:k]
        if k > 0:
            sup_val = float(np.mean(np.sign(x[order]) * y[order]))
            sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "day-clustered slope t", "value": t} if t is not None else None),
            "threshold": threshold}
    sup = {"name": "top third by |forecast|: mean sign(forecast) x (return - drift) > 0",
           "value": sup_val, "passed": sup_pass}
    sc = {"agreement": agreement, "passed": True}

    if n_cases < 300 or n_days < 100:
        status = "not observable"
        decided = ("Minimum counts not reached: %d cases (300 needed) and %d distinct days (100 needed)."
                   % (n_cases, n_days))
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top third's mean signed excess return is above 0."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: the forecast's direction predicts the opposite move."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
