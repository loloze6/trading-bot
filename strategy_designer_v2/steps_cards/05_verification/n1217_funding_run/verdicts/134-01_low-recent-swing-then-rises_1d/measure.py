import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    P_RAW = "debug_info.components.swing_rank.last_history_value"
    P_PPV = "debug_info.components.swing_rank.post_pipeline_value"

    def num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        return pd.Series(np.nan, index=df.index)

    # ---------- 1. Situation check ----------
    # Situation: the rank p of today's 20-day swing is low (long) or high (short)
    # against its usual level over the past year. Usual level = mean |p| of past raw values.
    # Expected forecast = (10 - 10 * p / m) / 2, long when p < m, short when p > m.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = num(df, "forecast")
            p = num(df, P_RAW)
            ppv = num(df, P_PPV)
            # Past scale from recorded raw values inside the window (fallback only).
            m_roll = p.abs().shift(1).rolling(365, min_periods=91).mean()
            for i in range(len(df)):
                f = fc.iloc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                pi = p.iloc[i]
                if not np.isfinite(pi):
                    continue
                exp_sign = 0
                q = ppv.iloc[i]
                if np.isfinite(q) and q != 0 and abs(q) < 20:
                    # Scale implied by the standardise transform, sign-agnostic.
                    m = 10.0 * abs(pi) / abs(q)
                    if m > 0:
                        exp_sign = np.sign(10.0 - 10.0 * pi / m)
                elif np.isfinite(q) and abs(q) >= 20:
                    # Capped: p is at least twice its usual level, so high rank.
                    exp_sign = -np.sign(pi) if pi != 0 else 0
                else:
                    mr = m_roll.iloc[i]
                    if np.isfinite(mr) and mr > 0:
                        exp_sign = np.sign(10.0 - 10.0 * pi / mr)
                    elif np.isfinite(q) and q == 0:
                        # Component not yet scaled: only the +10 offset speaks.
                        exp_sign = 1
                if exp_sign != 0 and np.sign(f) == exp_sign:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "pooled slope of 7-bar excess forward return on forecast"
    threshold = "t (date-clustered) >= 2 to confirm, <= -2 to reject"
    reading = ("Cases are every grid bar 0, 7, 14, ... of each window with a close 7 bars later in the same window, "
               "including zero-forecast bars; the coin's mean 7-bar return is the mean of its grid returns over all its "
               "windows; the slope is OLS with intercept and a date-clustered sandwich SE with the usual "
               "G/(G-1)*(N-1)/(N-K) correction; a shortfall of the plan's minimum counts is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of active bars have the forecast's sign equal to the plan's side "
                           "(long when the 20-day swing rank is below its usual past-year level, short when above)."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = num(df, "close").values
            fc = num(df, "forecast").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for t in range(0, len(df) - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                rows.append({"coin": coin, "ret": c1 / c0 - 1.0, "fc": fc[t],
                             "date": ts.iloc[t].strftime("%Y-%m-%d") if pd.notna(ts.iloc[t]) else None})
    cases = pd.DataFrame(rows, columns=["coin", "ret", "fc", "date"])
    if len(cases):
        cases["excess"] = cases["ret"] - cases.groupby("coin")["ret"].transform("mean")
    else:
        cases["excess"] = []
    cases = cases.dropna(subset=["excess", "fc", "date"])
    cases = cases[np.isfinite(cases["fc"]) & np.isfinite(cases["excess"])]

    n_cases = int(len(cases))
    n_dates = int(cases["date"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct dates": n_dates}

    pos = cases.loc[cases["fc"] > 0, "excess"]
    neg = cases.loc[cases["fc"] < 0, "excess"]
    mean_pos = float(pos.mean()) if len(pos) else None
    mean_neg = float(neg.mean()) if len(neg) else None
    sup_pass = bool(mean_pos is not None and mean_neg is not None and mean_pos > 0 and mean_neg < 0)
    counts["positive-forecast cases"] = int(len(pos))
    counts["negative-forecast cases"] = int(len(neg))

    slope, tval = None, None
    if n_cases >= 3 and cases["fc"].var() > 0:
        x = cases["fc"].values.astype(float)
        y = cases["excess"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        resid = y - X @ beta
        meat = np.zeros((2, 2))
        G = 0
        for _, idx in cases.reset_index(drop=True).groupby("date").indices.items():
            s = X[idx].T @ resid[idx]
            meat += np.outer(s, s)
            G += 1
        N, K = len(y), 2
        corr = (G / (G - 1)) * ((N - 1) / (N - K)) if G > 1 and N > K else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    sup = {"name": "mean excess 7-bar return >0 for positive forecasts and <0 for negative",
           "value": (mean_pos - mean_neg) if (mean_pos is not None and mean_neg is not None) else None,
           "passed": sup_pass}
    mm = {"name": main_name, "value": slope,
          "statistic": {"name": "OLS slope t, date-clustered SE", "value": tval} if tval is not None else None,
          "threshold": threshold}

    if n_cases < 300 or n_dates < 150:
        status = "not observable"
        decided = (f"The plan's minimum of 300 grid cases on 150 distinct dates is not reached "
                   f"({n_cases} cases on {n_dates} dates).")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return is above 0 for quiet and below 0 for agitated cases."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: quieter coins do measurably worse than their drift."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but one side's mean excess return has the wrong sign."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": mm,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
