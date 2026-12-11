import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    FC = "forecast"

    def _prep(df):
        d = df.copy()
        d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
        d = d.sort_values("timestamp").reset_index(drop=True)
        return d

    # ---------- 1. Situation check: up day (close > prior close, same window), expected side short ----------
    n_active = 0
    n_agree = 0
    n_active_uncheckable = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = _prep(df)
            prepared[coin][w] = d
            fc = pd.to_numeric(d[FC], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce").values
            prev = np.r_[np.nan, close[:-1]]
            active = fc != 0
            checkable = ~np.isnan(prev) & ~np.isnan(close)
            up = np.where(checkable, close > prev, False)
            n_active_uncheckable += int(np.sum(active & ~checkable))
            act_c = active & checkable
            n_active += int(np.sum(act_c))
            n_agree += int(np.sum(act_c & up & (fc < 0)))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 3-bar forward excess return (minus coin's normal 3-bar drift) on forecast"
    threshold = "day-clustered slope t >= +2 with supporting mean > 0 confirms; t <= -2 rejects; else inconclusive; at least 100 cases over at least 60 distinct days"
    reading = ("Situation bars are bars whose close is above the prior close in the same window, with a negative forecast; "
               "a window's first bar (no prior close in the window) is left out of the agreement share; "
               "the slope t is an OLS slope with day-clustered (CR1) standard errors; the normal drift is the coin's mean "
               "non-overlapping 3-bar return over all its windows; the plan's minimum counts, if not reached, give 'not observable'.")

    if agreement is None:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "No bar has a non-zero forecast, so the minimum of 100 cases over 60 distinct days is not reached.",
            "reading": reading,
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are up days (close above the prior close) with a short "
                           "forecast, as the plan's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in prepared.items():
        # coin's normal 3-bar drift: mean of non-overlapping grid returns over all windows
        all_rets = []
        coin_cases = []
        for w, d in wins.items():
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d[FC], errors="coerce").fillna(0.0).values
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if np.isnan(c0) or np.isnan(c1) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if fc[i] != 0:
                    coin_cases.append((d["timestamp"].iloc[i].normalize(), fc[i], r))
        if not all_rets:
            continue
        drift = float(np.mean(all_rets))
        for day, f, r in coin_cases:
            rows.append((day, float(f), r - drift))

    n_cases = len(rows)
    days = pd.Series([r[0] for r in rows]) if rows else pd.Series([], dtype=object)
    n_days = int(days.nunique()) if n_cases else 0
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    slope = None
    t = None
    sup_mean = None
    if n_cases >= 3:
        f = np.array([r[1] for r in rows])
        y = np.array([r[2] for r in rows])
        X = np.column_stack([np.ones(n_cases), f])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            resid = y - X @ beta
            codes = pd.factorize(days)[0]
            G = codes.max() + 1
            meat = np.zeros((2, 2))
            for g in range(G):
                m = codes == g
                s = X[m].T @ resid[m]
                meat += np.outer(s, s)
            k = 2
            corr = (G / (G - 1)) * ((n_cases - 1) / (n_cases - k)) if G > 1 and n_cases > k else 1.0
            V = corr * XtX_inv @ meat @ XtX_inv
            se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            t = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
        sup_mean = float(np.mean(-y))
    elif n_cases > 0:
        sup_mean = float(np.mean([-r[2] for r in rows]))

    sup_pass = None if sup_mean is None else bool(sup_mean > 0)
    supporting = {"name": "mean excess 3-bar return in the short direction", "value": sup_mean, "passed": sup_pass}
    stat = {"name": "slope t, day-clustered", "value": t} if t is not None else None
    main = {"name": main_name, "value": slope, "statistic": stat, "threshold": threshold}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan's minimum of 100 cases over 60 distinct days is not reached "
                   f"({n_cases} cases over {n_days} days).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Slope t >= +2 and the mean excess return in the short direction is above 0 (confirm rule)."
    elif t <= -2:
        status = "rejected"
        decided = "Slope t <= -2: closer to the high is followed by a smaller fall or a rise (reject rule)."
    elif t >= 2:
        status = "inconclusive"
        decided = "Slope t >= +2 but the supporting mean is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "Slope t lies between -2 and +2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
