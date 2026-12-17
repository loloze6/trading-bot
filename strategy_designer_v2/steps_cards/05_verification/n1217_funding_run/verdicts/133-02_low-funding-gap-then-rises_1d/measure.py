import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    RAW = "debug_info.components.funding_gap.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            # Situation: the prior 90-day mean funding minus today's is above 0
            # (today's funding below its average). Expected side: long.
            situ = raw.notna() & (raw > 0)
            agree = active & situ & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed_situ = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of the 7-bar excess return on the forecast, non-overlapping grid"
    threshold = ("confirm if slope > 0 with t >= 2 and the supporting check passes; "
                 "reject if slope < 0 with t <= -2; otherwise inconclusive")

    if agreement is not None and not passed_situ:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on which "
                           "today's funding sits below its prior 90-day mean (raw funding gap > 0)."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                j = i + H
                if j >= n:
                    break
                c0, c1 = close[i], close[j]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                coin_rows.append({
                    "coin": coin,
                    "date": ts.iloc[i].normalize(),
                    "ret": c1 / c0 - 1.0,
                    "forecast": fc[i],
                })
        if coin_rows:
            cdf = pd.DataFrame(coin_rows)
            cdf["excess"] = cdf["ret"] - cdf["ret"].mean()
            rows.append(cdf)

    if rows:
        g = pd.concat(rows, ignore_index=True)
        g = g[np.isfinite(g["excess"]) & np.isfinite(g["forecast"])].reset_index(drop=True)
    else:
        g = pd.DataFrame(columns=["coin", "date", "ret", "forecast", "excess"])

    pos = g[g["forecast"] > 0] if len(g) else g
    n_pos = int(len(pos))
    n_pos_dates = int(pos["date"].nunique()) if n_pos else 0
    counts = {
        "grid cases with a positive forecast": n_pos,
        "distinct dates of grid cases with a positive forecast": n_pos_dates,
        "grid cases (all)": int(len(g)),
    }

    reading = ("The regression uses every grid bar (forecast 0 included) with an intercept and a "
               "date-clustered (CR1) slope t; the coin's mean 7-bar return is taken over its grid returns "
               "of all its windows; the top quarter of positive forecasts is the grid bars whose positive "
               "forecast is at or above the 75th percentile of the positive forecasts; the plan's "
               "'inconclusive' for too few cases is reported as 'not observable' per the workflow.")

    sit = {"agreement": (float(agreement) if agreement is not None else None),
           "passed": passed_situ}

    # Slope and clustered t
    slope = None
    t_slope = None
    if len(g) >= 3 and g["forecast"].nunique() > 1:
        x = g["forecast"].values.astype(float)
        y = g["excess"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        codes = pd.factorize(g["date"])[0]
        G = codes.max() + 1
        S = np.zeros((G, 2))
        np.add.at(S, codes, X * e[:, None])
        meat = S.T @ S
        N, K = X.shape
        if G > 1 and N > K:
            corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    # Supporting check
    sup_val = None
    sup_pass = None
    if n_pos > 0:
        q = float(np.quantile(pos["forecast"].values, 0.75))
        top = pos[pos["forecast"] >= q]
        counts["grid cases in the top quarter of positive forecasts"] = int(len(top))
        if len(top) > 0:
            sup_val = float(top["excess"].mean())
            sup_pass = bool(sup_val > 0)
    supporting = {"name": "mean excess 7-bar return of the top quarter of positive forecasts > 0",
                  "value": sup_val, "passed": sup_pass}

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "t of slope, clustered by date", "value": t_slope}
                          if t_slope is not None else None),
            "threshold": threshold}

    if n_pos < 300 or n_pos_dates < 100:
        missing = []
        if n_pos < 300:
            missing.append(f"{n_pos} grid cases with a positive forecast (< 300)")
        if n_pos_dates < 100:
            missing.append(f"{n_pos_dates} distinct dates (< 100)")
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": "Minimum count not reached: " + "; ".join(missing) + ".",
                "reading": reading}

    if slope is None or t_slope is None:
        return {"status": "inconclusive", "situation_check": sit, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": "The slope's t could not be computed, so neither the confirm nor the reject rule is met.",
                "reading": reading}

    if slope > 0 and t_slope >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the supporting check passes (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails (inconclusive rule)."
    elif slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": supporting, "counts": counts,
            "decided_by": decided, "reading": reading}
