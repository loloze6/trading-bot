import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    LOOK = 20
    MIN_CASES = 30

    def _f(x):
        try:
            x = float(x)
        except Exception:
            return None
        return None if not np.isfinite(x) else x

    # ---------- 1. situation check (recomputed from prices; detector components are not recorded) ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            hi = pd.to_numeric(d["high"], errors="coerce")
            lo = pd.to_numeric(d["low"], errors="coerce")
            cl = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            prior_high = hi.shift(1).rolling(LOOK, min_periods=LOOK).max()
            rng = hi - lo
            loc = (cl - lo) / rng.where(rng > 0)
            new_high = hi > prior_high
            lower_half = loc < 0.5
            computable = prior_high.notna() & loc.notna()
            situation = new_high & lower_half & computable
            active = fc != 0
            n_active_uncomputable += int((active & ~computable).sum())
            act_c = active & computable
            n_active += int(act_c.sum())
            n_agree += int((act_c & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = (
        "Situation recomputed from prices as high above the max of the prior 20 recorded highs of the same window "
        "and close location (close-low)/(high-low) below 0.5, expected side short, with active bars whose first 20 "
        "window bars give no prior history left out of the agreement; cases are the first bar with forecast < 0 in "
        "each 3-bar grid cell (positions 0,3,6,... of each window) whose 3-bar return stays inside the window; the "
        "drift is the coin's mean 3-bar return on that grid over all its windows; the slope t uses an OLS of the "
        "drift-adjusted return on abs(forecast) with a cluster-robust (CR1) standard error clustered by UTC day; "
        "fewer than 30 cases is reported as not observable."
    )

    main_name = "OLS slope of drift-adjusted 3-bar return on abs(forecast)"
    threshold = "t <= -2 confirms (with mean drift-adjusted return < 0), t >= +2 rejects, at least 30 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _f(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active),
                       "active bars without 20 prior bars": int(n_active_uncomputable)},
            "decided_by": ("Fewer than 90 % of the active bars are short bars of a new 20-day high closing in the "
                           "lower half of its range (agreement %s), so the config does not do what the Fidelity says."
                           % (("%.3f" % agreement) if agreement is not None else "undefined: no active bars")),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            cl = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            # drift grid
            for p in range(0, n - H, H):
                if np.isfinite(cl[p]) and np.isfinite(cl[p + H]) and cl[p] > 0:
                    grid_rets.append(cl[p + H] / cl[p] - 1.0)
            # cases: once per grid cell
            for start in range(0, n, H):
                for t in range(start, min(start + H, n)):
                    if fc[t] < 0:
                        if t + H < n and np.isfinite(cl[t]) and np.isfinite(cl[t + H]) and cl[t] > 0:
                            coin_cases.append((cl[t + H] / cl[t] - 1.0, abs(fc[t]),
                                               ts.iloc[t].floor("D")))
                        break
        if not coin_cases:
            continue
        drift = float(np.mean(grid_rets)) if grid_rets else np.nan
        if not np.isfinite(drift):
            continue
        for r, a, day in coin_cases:
            case_rows.append((r - drift, a, day))

    n_cases = len(case_rows)
    n_days = len(set(c[2] for c in case_rows))
    counts = {"cases": int(n_cases), "days": int(n_days)}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": _f(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "mean drift-adjusted 3-bar return below 0",
                                 "value": _f(np.mean([c[0] for c in case_rows])) if case_rows else None,
                                 "passed": None},
            "counts": counts,
            "decided_by": "Fewer than 30 cases (%d), the plan's minimum count, so the data cannot show the idea." % n_cases,
            "reading": reading,
        }

    y = np.array([c[0] for c in case_rows], dtype=float)
    a = np.array([c[1] for c in case_rows], dtype=float)
    days = np.array([str(c[2]) for c in case_rows])
    mean_ret = float(np.mean(y))
    support_pass = bool(mean_ret < 0)

    slope = None
    tstat = None
    if np.var(a) > 0:
        X = np.column_stack([np.ones_like(a), a])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        uniq = np.unique(days)
        for g in uniq:
            m = days == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
        G = len(uniq)
        N, K = X.shape
        if G > 1 and N > K:
            corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tstat = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    if tstat is None:
        status = "inconclusive"
        decided = "The slope t cannot be computed (no spread in abs forecast or a single day), so neither rule is met: inconclusive."
    elif tstat <= -2:
        if support_pass:
            status = "confirmed"
            decided = ("Slope t %.2f is at or below -2, the mean drift-adjusted return %.4f is below 0, with %d cases: "
                       "confirm rule met." % (tstat, mean_ret, n_cases))
        else:
            status = "inconclusive"
            decided = ("Slope t %.2f is at or below -2 but the mean drift-adjusted return %.4f is not below 0: "
                       "inconclusive rule (confirming slope with a mean at or above 0)." % (tstat, mean_ret))
    elif tstat >= 2:
        status = "rejected"
        decided = "Slope t %.2f is at or above +2 with %d cases: reject rule met." % (tstat, n_cases)
    else:
        status = "inconclusive"
        decided = "Slope t %.2f lies between -2 and +2: inconclusive rule." % tstat

    return {
        "status": status,
        "situation_check": {"agreement": _f(agreement), "passed": True},
        "main_measure": {"name": main_name,
                         "value": _f(slope),
                         "statistic": ({"name": "t of the slope, clustered by day", "value": _f(tstat)}
                                       if tstat is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean drift-adjusted 3-bar return below 0",
                             "value": _f(mean_ret), "passed": support_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
