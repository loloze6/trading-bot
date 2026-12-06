import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.scaled_rise.last_history_value"

    # ---------- 1. Situation check: scaled 5-day rise > 0, side long ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # Recompute the raw value from prices where it is not recorded (inside the window only).
            ret5 = close / close.shift(5) - 1.0
            vol60 = close.pct_change().rolling(60, min_periods=60).std()
            recomputed = ret5 / vol60
            raw_full = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & (raw_full > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 10-bar excess return (over holding) on forecast, rising calm grid cases"
    threshold_txt = "confirm: t >= 2 with mean excess of forecast > 0 cases above 0 and >= 30 such cases; reject: t <= -2"
    reading_txt = ("Situation = raw scaled 5-day rise > 0 on the long side (raw from last_history_value, recomputed from "
                   "closes where missing, unrecoverable counted as disagreement); holding = coin's mean 10-bar return over "
                   "all grid bars of all its windows; slope by OLS with intercept and CR1 date-clustered standard errors "
                   "(clusters = UTC dates); cases need non-missing forecast and forward return.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the coin's "
                           "volatility-scaled 5-day rise is positive, as the plan's situation requires."),
            "reading": reading_txt,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(fc[i]) and pd.notna(ts.iloc[i]):
                    coin_rows.append((r, float(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        if len(grid_rets) == 0:
            continue
        hold = float(np.mean(grid_rets))
        for r, f, dt in coin_rows:
            rows.append({"excess": r - hold, "forecast": f, "date": dt})

    cases = pd.DataFrame(rows, columns=["excess", "forecast", "date"])
    n_total = int(len(cases))
    pos = cases[cases["forecast"] > 0]
    n_pos = int(len(pos))
    mean_pos = float(pos["excess"].mean()) if n_pos > 0 else None
    support_pass = bool(mean_pos is not None and mean_pos > 0)

    # Clustered OLS slope
    slope, t = None, None
    if n_total >= 3 and cases["forecast"].var() > 0:
        X = np.column_stack([np.ones(n_total), cases["forecast"].values])
        y = cases["excess"].values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        groups = cases["date"].values
        uniq = pd.unique(groups)
        G = len(uniq)
        for g in uniq:
            m = groups == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
        K = 2
        if G > 1 and n_total > K:
            corr = (G / (G - 1.0)) * ((n_total - 1.0) / (n_total - K))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else None
            slope = float(beta[1])
            t = float(slope / se) if se else None
        else:
            slope = float(beta[1])

    counts = {"grid cases with forecast > 0": n_pos, "regime grid cases in total": n_total}
    supporting = {"name": "mean excess 10-bar return of forecast > 0 grid cases above 0",
                  "value": mean_pos, "passed": support_pass if mean_pos is not None else None}
    stat = {"name": "date-clustered t of slope", "value": t} if t is not None else None

    if n_pos < 30 or n_total < 60:
        status = "not observable"
        decided = ("Minimum counts not reached: needs at least 30 grid cases with forecast > 0 and 60 regime grid cases "
                   f"(have {n_pos} and {n_total}).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and support_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast > 0 cases beat holding, with at least 30 such cases."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger scaled rises are followed by weaker 10-day returns than holding."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope confirms (t >= 2) but the forecast > 0 cases do not beat holding."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope, "statistic": stat, "threshold": threshold_txt},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_txt,
    }
