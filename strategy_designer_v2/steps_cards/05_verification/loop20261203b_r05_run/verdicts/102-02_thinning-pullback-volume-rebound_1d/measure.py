import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    PERIOD = 10
    RAW = "debug_info.components.vol_fade.last_history_value"
    POST = "debug_info.components.vol_fade.post_pipeline_value"

    # ---------- 1. Situation check: pullback below the 10-day closing high, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            # within the window only; fewer than 10 bars at the window's start: high of the bars available
            hi = close.rolling(PERIOD, min_periods=1).max()
            pull_price = close < hi
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                # the component reads 0 on the high bar and the bar after; non-zero means a pullback in progress
                pull_raw = raw.notna() & (raw != 0)
            else:
                pull_raw = pd.Series(False, index=d.index)
            situation = pull_price | pull_raw
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "t of the slope of 5-day excess return on the vol_fade forecast, clustered by day"
    threshold = "t >= 2 (with supporting check) confirms; t <= -2 rejects; else inconclusive; min 100 grid cases on 60 distinct days"
    reading = ("The 10-day closing high is the maximum close of the last 10 bars including the bar, inside the window, "
               "with grid bars lacking 10 bars of window history left out; the coin's mean 5-day return is taken on the "
               "same non-overlapping grid of all its windows; 'the forecast' in both measures is vol_fade's "
               "post_pipeline_value; the day-clustered t uses the cluster-robust sandwich with the usual "
               "G/(G-1)*(N-1)/(N-K) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of a pullback below the "
                           "10-day closing high (agreement %.3f)." % agreement),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fwd = close.shift(-H) / close - 1.0
            hi10 = close.rolling(PERIOD, min_periods=PERIOD).max()
            ts = pd.to_datetime(d["timestamp"], utc=True)
            post = pd.to_numeric(d[POST], errors="coerce") if POST in d.columns else pd.Series(np.nan, index=d.index)
            grid = np.arange(0, len(d), H)
            for i in grid:
                r = fwd.iloc[i]
                if pd.notna(r):
                    coin_grid_rets.append(float(r))
                if (d["regime_trend"].iloc[i] == "rising" and d["regime_agitation"].iloc[i] == "calm"
                        and pd.notna(hi10.iloc[i]) and pd.notna(close.iloc[i]) and close.iloc[i] < hi10.iloc[i]):
                    coin_rows.append((r, post.iloc[i], ts.iloc[i].floor("D")))
        if len(coin_grid_rets) == 0:
            continue
        mu = float(np.mean(coin_grid_rets))
        for r, x, day in coin_rows:
            if pd.notna(r) and pd.notna(x):
                rows.append((float(r) - mu, float(x), day))

    n_cases = len(rows)
    days = sorted(set(r[2] for r in rows))
    n_days = len(days)
    counts = {"grid cases": int(n_cases), "distinct days": int(n_days)}

    # slope t, clustered by day
    t_val = None
    slope = None
    if n_cases >= 3:
        y = np.array([r[0] for r in rows])
        x = np.array([r[1] for r in rows])
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            resid = y - X @ beta
            day_idx = pd.Index(days).get_indexer([r[2] for r in rows])
            G = n_days
            meat = np.zeros((2, 2))
            for g in range(G):
                m = day_idx == g
                s = X[m].T @ resid[m]
                meat += np.outer(s, s)
            K = 2
            corr = (G / (G - 1)) * ((n_cases - 1) / (n_cases - K)) if G > 1 and n_cases > K else np.nan
            V = corr * XtX_inv @ meat @ XtX_inv
            se = np.sqrt(V[1, 1]) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            if np.isfinite(se) and se > 0:
                t_val = float(beta[1] / se)

    # supporting check
    pos = [(r[0], r[1]) for r in rows if r[1] > 0]
    if len(pos) > 0:
        wsum = sum(p[1] for p in pos)
        sup_val = float(sum(p[0] * p[1] for p in pos) / wsum)
        sup_pass = bool(sup_val > 0)
    else:
        sup_val = None
        sup_pass = False

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        if n_cases < 100:
            decided = "Minimum not reached: %d grid cases, fewer than the 100 the plan requires." % n_cases
        else:
            decided = "Minimum not reached: the cases fall on %d distinct days, fewer than the 60 required." % n_days
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return on forecast > 0 bars is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: faster volume fade is followed by a smaller excess rise."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": t_val,
            "statistic": None if t_val is None else {"name": "day-clustered OLS slope t", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "forecast-weighted mean 5-day excess return on grid bars with forecast > 0",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
