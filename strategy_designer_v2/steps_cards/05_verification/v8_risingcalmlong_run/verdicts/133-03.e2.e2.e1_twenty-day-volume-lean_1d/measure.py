import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.updown_lean.last_history_value"
    MIN_CASES = 100

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the lean exceeds its usual level, i.e. the component's raw value
    # (log up/down volume ratio minus its 60-reading usual level) is above 0. Expected side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            situ = raw.notna() & (raw > 0)
            agree = active & situ & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the raw "
                           "up/down volume lean exceeds its usual 60-reading level, as the Fidelity's situation requires."),
            "reading": "Situation read as raw component value > 0 with forecast > 0; a missing raw value on an active bar counts as disagreement.",
        }

    # ---------- 2. Criterion ----------
    # Coin's mean 5-bar return over all windows (holding the coin), on the non-overlapping grid.
    coin_mean = {}
    rows = []
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            trend = d["regime_trend"].astype(str).values
            agit = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if trend[i] == "rising" and agit[i] == "calm" and np.isfinite(fc[i]) and fc[i] > 0:
                    rows.append((coin, ts.iloc[i].floor("D"), float(fc[i]), r))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    cases = [(c, day, f, r - coin_mean[c]) for (c, day, f, r) in rows if np.isfinite(coin_mean.get(c, np.nan))]
    n_cases = len(cases)
    days = sorted(set(x[1] for x in cases))
    n_days = len(days)

    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 100 independent cases"
    reading = ("Independent cases = rising-calm grid bars (positions 0,5,10,... of each window) with forecast > 0 and a "
               "5-bar forward return inside the window; excess = return minus the coin's mean grid 5-bar return over all "
               "its windows; 'cases of one day pooled' read as OLS slope of excess on forecast with standard errors "
               "clustered by UTC day (CR1 correction); the plan's 'fewer than 100 cases' is reported as not observable.")

    counts = {"independent grid cases with a positive forecast in rising calm": int(n_cases),
              "days the cases fall on": int(n_days)}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": "t of slope of 5-bar excess return on forecast", "value": None,
                             "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_cases} independent grid cases with a positive forecast in rising calm, below the plan's minimum of 100.",
            "reading": reading,
        }

    f = np.array([x[2] for x in cases], dtype=float)
    y = np.array([x[3] for x in cases], dtype=float)
    day_idx = {d: k for k, d in enumerate(days)}
    g = np.array([day_idx[x[1]] for x in cases])
    X = np.column_stack([np.ones(n_cases), f])
    slope = None
    t = None
    try:
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for k in range(n_days):
            m = g == k
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
        G, N, K = n_days, n_cases, 2
        corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if G > 1 else np.nan
        V = corr * (XtX_inv @ meat @ XtX_inv)
        se = float(np.sqrt(V[1, 1])) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = slope / se if np.isfinite(se) and se > 0 else None
    except np.linalg.LinAlgError:
        slope, t = None, None

    if t is not None and np.isfinite(t):
        if slope > 0 and t >= 2:
            status = "confirmed"
            decided = f"The slope is positive with t = {t:.2f} >= 2 on {n_cases} independent cases (>= 100): confirm rule."
        elif slope < 0 and t <= -2:
            status = "rejected"
            decided = f"The slope is negative with t = {t:.2f} <= -2 on {n_cases} independent cases (>= 100): reject rule."
        else:
            status = "inconclusive"
            decided = f"t = {t:.2f} lies between -2 and 2 on {n_cases} cases: inconclusive rule."
        t_out = float(t)
    else:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no forecast variation or a single day): neither confirm nor reject is met."
        t_out = None

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": "t of slope of 5-bar excess return on forecast (day-clustered)",
            "value": t_out,
            "statistic": None if t_out is None else {"name": "day-clustered t of OLS slope", "value": t_out},
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading + (f" Slope = {slope:.6g} per forecast point." if slope is not None else ""),
    }
