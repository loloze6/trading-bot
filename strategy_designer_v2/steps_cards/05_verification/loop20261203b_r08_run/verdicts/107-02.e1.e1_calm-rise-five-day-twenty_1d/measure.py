import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    FC = "forecast"
    RAW = "debug_info.components.rise5.last_history_value"

    # ---------- 1. Situation check: a 5-bar rise (raw > 0) -> long forecast ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            raw_px = close / close.shift(5) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), raw_px)
            else:
                raw = raw_px
            fc = pd.to_numeric(d[FC], errors="coerce")
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & (raw > 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = bool(agreement >= 0.90)
    else:
        agreement = None
        passed = True

    main_name = "OLS slope of 20-bar excess return on forecast, rising-calm grid bars"
    threshold = "confirm: slope > 0 with t >= 2.0; reject: slope < 0 with t <= -2.0 (day-clustered t), on >= 30 cases over >= 20 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars after a positive "
                           "5-bar return, below the 90% the plan's situation (a 5-day rise, long only) requires."),
            "reading": "The situation is a positive raw 5-bar percent return (last_history_value, or close[t]/close[t-5]-1 where it is missing) with a positive forecast.",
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
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d[FC], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            rt = d["regime_trend"].astype(str).str.lower().values
            ra = d["regime_agitation"].astype(str).str.lower().values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(fc[i]) and pd.notna(ts.iloc[i]):
                    coin_rows.append((coin, ts.iloc[i].strftime("%Y-%m-%d"), float(fc[i]), r))
        if coin_grid_rets and coin_rows:
            mu = float(np.mean(coin_grid_rets))
            for (c, day, f, r) in coin_rows:
                rows.append((c, day, f, r - mu))

    n_cases = len(rows)
    days = [r[1] for r in rows]
    n_days = len(set(days))
    counts = {"grid cases": n_cases, "distinct days": n_days}

    reading = ("Grid = rows 0, 20, 40, ... of each window with t+20 inside the window; the coin's mean 20-bar return is "
               "the mean over that grid in all its windows and all regimes; the slope is OLS with intercept, t from "
               "day-clustered (CR1) errors; minimum counts not reached give 'not observable' per the workflow.")

    slope = None
    tstat = None
    if n_cases >= 3:
        x = np.array([r[2] for r in rows], dtype=float)
        y = np.array([r[3] for r in rows], dtype=float)
        if np.var(x) > 0:
            X = np.column_stack([np.ones(n_cases), x])
            XtX_inv = np.linalg.inv(X.T @ X)
            beta = XtX_inv @ (X.T @ y)
            resid = y - X @ beta
            slope = float(beta[1])
            day_arr = np.array(days)
            uniq = sorted(set(days))
            G = len(uniq)
            meat = np.zeros((2, 2))
            for g in uniq:
                m = day_arr == g
                s = X[m].T @ resid[m]
                meat += np.outer(s, s)
            K = 2
            if G > 1 and n_cases > K:
                corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K))
                V = corr * XtX_inv @ meat @ XtX_inv
                se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else None
                if se:
                    tstat = slope / se

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "day-clustered t of slope", "value": float(tstat)} if tstat is not None else None),
            "threshold": threshold}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = (f"The plan's minimum of 30 grid cases on 20 distinct days is not reached "
                   f"({n_cases} cases, {n_days} days).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in the forecast), so neither confirm nor reject is met."
    elif slope > 0 and tstat >= 2.0:
        status = "confirmed"
        decided = f"The slope is positive with t = {tstat:.2f} >= 2.0 on {n_cases} cases over {n_days} days (the confirm rule)."
    elif slope < 0 and tstat <= -2.0:
        status = "rejected"
        decided = f"The slope is negative with t = {tstat:.2f} <= -2.0 on {n_cases} cases over {n_days} days (the reject rule)."
    else:
        status = "inconclusive"
        decided = f"The slope's t = {tstat:.2f} lies between -2.0 and 2.0 (the inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
