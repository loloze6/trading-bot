import numpy as np
import pandas as pd


def measure(bars):
    # ---------- gather per-bar data, inside windows only ----------
    rows = []
    coin_rets = {}
    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").astype(float)
            ret_prev = close / close.shift(1) - 1.0  # the day's own return (ret1), inside the window
            ret_next = close.shift(-1) / close - 1.0  # next-day return, inside the window
            rets_all.append(ret_next.dropna().values)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            day = ts.dt.floor("D").astype(str)
            rows.append(pd.DataFrame({
                "coin": coin, "window": w, "day": day.values,
                "forecast": fc.values, "ret1": ret_prev.values, "ret_next": ret_next.values,
            }))
        if rets_all:
            allr = np.concatenate(rets_all)
            coin_rets[coin] = float(np.mean(allr)) if len(allr) else np.nan

    reading = ("Down day = close below the previous close of the same window (the detector's ret1 is not recorded, so it is "
               "recomputed from prices; a window's first bar, without a previous close in the record, is left out of the "
               "situation check); the slope is a pooled OLS of excess next-day return on forecast over all coins, with "
               "CR1 day-clustered standard errors; 'the third with the largest forecasts' is the top floor(n/3) cases "
               "by forecast; the plan's 'fewer than 100 cases or 50 days' rule is applied as the minimum count, giving "
               "'not observable'.")

    main_name = "slope of excess next-day return on forecast (forecast > 0), day-clustered t"
    threshold = "confirm: t >= 2 with supporting check passing; reject: t <= -2"
    sup_name = "mean excess next-day return on the top third of forecasts > 0"

    if not rows:
        return {"status": "not observable",
                "situation_check": {"agreement": None, "passed": False},
                "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
                "supporting_check": {"name": sup_name, "value": None, "passed": None},
                "counts": {"cases": 0, "distinct days": 0},
                "decided_by": "No bars in the record: fewer than 100 cases over 50 distinct days.",
                "reading": reading}

    data = pd.concat(rows, ignore_index=True)

    # ---------- situation check: down day, long side ----------
    active = data[data["forecast"].notna() & (data["forecast"] != 0)]
    act_known = active[active["ret1"].notna()]
    n_act = len(act_known)
    if n_act > 0:
        ok = (act_known["ret1"] < 0) & (act_known["forecast"] > 0)
        agreement = float(ok.mean())
    else:
        agreement = None
    passed = (agreement is not None and agreement >= 0.9) or n_act == 0
    if n_act == 0:
        agreement = None

    if agreement is not None and agreement < 0.9:
        return {"status": "mismatch",
                "situation_check": {"agreement": agreement, "passed": False},
                "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
                "supporting_check": None,
                "counts": {"active bars": int(n_act)},
                "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are down days with a positive "
                               "(long) forecast, as the plan's situation (a coin falling on the day, long) requires."),
                "reading": reading}

    # ---------- criterion ----------
    data["mean_ret"] = data["coin"].map(coin_rets)
    cases = data[(data["forecast"] > 0) & data["ret_next"].notna() & data["mean_ret"].notna()].copy()
    cases["excess"] = cases["ret_next"] - cases["mean_ret"]
    n = int(len(cases))
    n_days = int(cases["day"].nunique()) if n else 0
    counts = {"cases (bars with a forecast above 0)": n, "distinct days": n_days}

    slope = None
    tstat = None
    if n >= 3 and cases["forecast"].nunique() > 1:
        f = cases["forecast"].values.astype(float)
        y = cases["excess"].values.astype(float)
        X = np.column_stack([np.ones(n), f])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        s = pd.DataFrame(X * e[:, None], columns=["a", "b"])
        s["day"] = cases["day"].values
        g = s.groupby("day")[["a", "b"]].sum().values
        G = g.shape[0]
        meat = g.T @ g
        k = 2
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if G > 1 and n > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        tstat = float(slope / se) if se and np.isfinite(se) and se > 0 else None

    sup_val = None
    sup_pass = None
    if n >= 3:
        k_top = n // 3
        top = cases.sort_values("forecast", ascending=False, kind="mergesort").head(k_top)
        if len(top):
            sup_val = float(top["excess"].mean())
            sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": slope,
            "statistic": {"name": "day-clustered OLS slope t", "value": tstat} if tstat is not None else None,
            "threshold": threshold}
    supporting = {"name": sup_name, "value": sup_val, "passed": sup_pass}
    sit = {"agreement": agreement, "passed": bool(passed)}

    if n < 100 or n_days < 50:
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": "Minimum not reached: fewer than 100 cases with a forecast above 0 or fewer than 50 distinct days.",
                "reading": reading}

    if tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third mean excess return is above 0."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails (confirming t with the check failing)."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": supporting, "counts": counts,
            "decided_by": decided, "reading": reading}
