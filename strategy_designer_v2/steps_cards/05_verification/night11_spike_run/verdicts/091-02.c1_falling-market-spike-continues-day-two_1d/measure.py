import numpy as np
import pandas as pd


def measure(bars):
    FC = "forecast"
    RAW = "debug_info.components.lagged_rise.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    rows = []  # (day, forecast, next-bar return, coin)
    coin_rets = {}

    for coin, windows in bars.items():
        all_r = []
        for w, df in windows.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d[FC], errors="coerce") if FC in d.columns else pd.Series(np.nan, index=d.index)
            nxt = close.shift(-1) / close - 1.0
            all_r.append(nxt.dropna().values)

            # falling profile: 60-bar return below -10 %, from prices where possible, else the detector's regime
            ret60 = close / close.shift(60) - 1.0
            regime = d["regime"].astype(str) if "regime" in d.columns else pd.Series("", index=d.index)
            falling = pd.Series(np.where(ret60.notna(), ret60 < -0.10, regime == "unknown"), index=d.index)

            # lagged rise: raw component > 0 where recorded, else yesterday's return from prices
            lag_ret = close.shift(1) / close.shift(2) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                rise = pd.Series(np.where(raw.notna(), raw > 0, lag_ret > 0), index=d.index)
            else:
                rise = lag_ret > 0
            situation = falling.astype(bool) & rise.astype(bool)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            for i in range(len(d)):
                if pd.notna(fc.iloc[i]) and fc.iloc[i] > 0 and pd.notna(nxt.iloc[i]):
                    rows.append((ts.iloc[i].floor("D"), float(fc.iloc[i]), float(nxt.iloc[i]), coin))
        coin_rets[coin] = float(np.mean(np.concatenate(all_r))) if all_r and sum(len(a) for a in all_r) > 0 else np.nan

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "day-clustered slope t of next-bar excess return on forecast, forecast > 0 bars"
    threshold = "confirm: slope > 0 with t >= 2 and top-quintile mean > 0; reject: slope < 0 with t <= -2"

    if not passed:
        if n_active == 0:
            why = ("the plan's situation is a long after a lagged one-day rise in a falling market, but the config "
                   "clips the component at max 0 (short only) after clipping at min 0, so the forecast is never "
                   "positive and no bar is active on the expected long side")
        else:
            why = (f"only {agreement:.1%} of the {n_active} active bars are long bars after a lagged rise in the "
                   "falling profile, against the 90 % needed; the config's short-only cap contradicts the plan's long side")
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases with forecast > 0": int(len(rows)),
                       "distinct days": int(len(set(r[0] for r in rows)))},
            "decided_by": why,
            "reading": "Situation = lagged raw component > 0 and 60-bar close return < -10 % (detector regime where 60 bars of history are missing), expected side long; with no active bar the agreement is 0.",
        }

    # ---------- 2. criterion ----------
    df = pd.DataFrame(rows, columns=["day", "f", "r", "coin"])
    df["x"] = df["r"] - df["coin"].map(coin_rets)
    df = df.dropna(subset=["x", "f"])
    n_cases = int(len(df))
    n_days = int(df["day"].nunique())
    counts = {"cases with forecast > 0": n_cases, "distinct days": n_days}

    slope = None
    tstat = None
    top_mean = None
    if n_cases >= 3 and df["f"].std() > 0:
        X = np.column_stack([np.ones(n_cases), df["f"].values])
        y = df["x"].values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        resid = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in df.groupby("day").indices.items():
            s = X[idx].T @ resid[idx]
            meat += np.outer(s, s)
        G = n_days
        k = 2
        corr = (G / (G - 1)) * ((n_cases - 1) / (n_cases - k)) if G > 1 and n_cases > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None
        q80 = df["f"].quantile(0.8)
        top = df.loc[df["f"] >= q80, "x"]
        top_mean = float(top.mean()) if len(top) else None

    sup_pass = None if top_mean is None else bool(top_mean > 0)

    if n_cases < 300 or n_days < 150:
        status = "not observable"
        decided = f"minimum counts not reached: {n_cases} cases (300 needed) on {n_days} distinct days (150 needed)"
    elif tstat is None:
        status = "inconclusive"
        decided = "the slope's t could not be computed, so neither the confirm nor the reject rule is met"
    elif slope > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "slope positive with t >= 2 and the top-quintile mean excess return above 0"
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "slope negative with t <= -2"
    else:
        status = "inconclusive"
        decided = "slope t between -2 and 2, or a positive slope whose top-quintile mean is not above 0"

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if tstat is None else {"name": "day-clustered OLS slope t", "value": tstat},
                         "threshold": threshold},
        "supporting_check": {"name": "mean next-bar excess return, top-quintile forecast bars",
                             "value": top_mean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": "Cases of one day summed together read as day-clustered standard errors; top quintile = forecast >= 80th percentile of forecast > 0 bars; plan's 'fewer is inconclusive' minimums reported as not observable per workflow.",
    }
