import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.scaled_fall.last_history_value"
    HORIZON = 1
    MIN_BARS = 150
    MIN_DAYS = 100

    # ---------- 1. Situation check ----------
    # Fidelity: the situation is a one-day fall and the side is long.
    # The regime is checked separately, so it is not part of this check.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            day_ret = close / close.shift(1) - 1.0  # inside the window only
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # The raw value's sign is the day's return's sign. Where the raw value
            # is not recorded, take the sign from the day's return.
            fall = np.where(raw.notna(), raw < 0, day_ret < 0)
            fall = pd.Series(fall, index=d.index).astype(bool)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & fall & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {
                "name": "slope of next-day excess return on forecast",
                "value": None,
                "statistic": None,
                "threshold": "t >= 2 confirms (with check), t <= -2 rejects",
            },
            "supporting_check": None,
            "counts": {},
            "decided_by": (
                f"Only {agreement:.1%} of the active bars are long bars after a one-day "
                "fall, so the config does not trade the plan's situation and side."
            ),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # The coin's mean daily return is taken over all its windows together.
        all_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            nxt = close.shift(-HORIZON) / close - 1.0
            all_rets.append(nxt.dropna().values)
            per_win.append((d, nxt))
        if not all_rets:
            continue
        cat = np.concatenate(all_rets) if len(all_rets) else np.array([])
        if cat.size == 0:
            continue
        coin_mean = float(np.mean(cat))

        for d, nxt in per_win:
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            in_reg = (d["regime_trend"].astype(str) == "rising") & \
                     (d["regime_agitation"].astype(str) == "agitated")
            ts = pd.to_datetime(d["timestamp"], utc=True)
            day = ts.dt.floor("D")
            sub = pd.DataFrame({
                "f": fc,
                "y": nxt - coin_mean,
                "day": day,
            })[in_reg.values]
            sub = sub.dropna(subset=["f", "y", "day"])
            if len(sub):
                rows.append(sub)

    if rows:
        data = pd.concat(rows, ignore_index=True)
    else:
        data = pd.DataFrame({"f": [], "y": [], "day": []})

    pos = data[data["f"] > 0]
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique()) if n_pos else 0
    n_reg = int(len(data))

    # Supporting check: the forecast-weighted mean of the next-day excess return.
    if n_pos > 0 and pos["f"].sum() > 0:
        wmean = float((pos["y"] * pos["f"]).sum() / pos["f"].sum())
        check_pass = bool(wmean > 0)
    else:
        wmean = None
        check_pass = None

    # OLS slope, with standard errors clustered by day (cases on the same day taken together).
    slope = None
    t_val = None
    n_clusters = int(data["day"].nunique()) if n_reg else 0
    if n_reg >= 3 and data["f"].nunique() > 1 and n_clusters >= 2:
        X = np.column_stack([np.ones(n_reg), data["f"].values.astype(float)])
        y = data["y"].values.astype(float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        resid = y - X @ beta
        codes = pd.factorize(data["day"])[0]
        G = int(codes.max()) + 1
        scores = X * resid[:, None]
        S = np.zeros((G, 2))
        np.add.at(S, codes, scores)
        meat = S.T @ S
        k = X.shape[1]
        corr = (G / (G - 1.0)) * ((n_reg - 1.0) / (n_reg - k))
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t_val = float(slope / se) if np.isfinite(se) and se > 0 else None

    counts = {
        "in-regime bars with forecast > 0": n_pos,
        "distinct days of in-regime bars with forecast > 0": n_pos_days,
        "in-regime bars in the regression": n_reg,
        "distinct days in the regression (clusters)": n_clusters,
    }

    if n_pos < MIN_BARS or n_pos_days < MIN_DAYS:
        status = "not observable"
        decided_by = (
            f"Minimum count not reached: {n_pos} in-regime bars with forecast > 0 "
            f"(need 150) across {n_pos_days} distinct days (need 100)."
        )
    elif t_val is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed (no variation in the forecast or too few days), so it meets neither the confirm nor the reject rule."
    elif t_val >= 2 and check_pass:
        status = "confirmed"
        decided_by = "Confirm: the slope's t is 2 or more and the forecast-weighted mean excess return on forecast > 0 bars is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided_by = "Reject: the slope's t is -2 or less."
    elif t_val >= 2:
        status = "inconclusive"
        decided_by = "Inconclusive: the slope's t is 2 or more, but the supporting check failed."
    else:
        status = "inconclusive"
        decided_by = "Inconclusive: the slope's t is between -2 and 2."

    reading = (
        "In-regime means regime_trend == 'rising' and regime_agitation == 'agitated'. "
        "The excess return is close[t+1]/close[t]-1 minus the coin's mean 1-bar return over all its windows. "
        "The slope's t uses day-clustered (CR1) standard errors from OLS with an intercept. "
        "The minimum is read as both counts being required (at least 150 bars with forecast > 0, and at least 100 distinct days), "
        "counted on bars that have a next-day return. "
        "In the situation check, the raw value's sign (or the day's return where it is not recorded) marks the fall."
    )

    return {
        "status": status,
        "situation_check": {
            "agreement": (float(agreement) if agreement is not None else None),
            "passed": bool(passed),
        },
        "main_measure": {
            "name": "slope of next-day excess return on forecast (in-regime bars)",
            "value": slope,
            "statistic": ({"name": "slope t, day-clustered", "value": t_val}
                          if t_val is not None else None),
            "threshold": "t >= 2 confirms (with supporting check passing); t <= -2 rejects; otherwise inconclusive",
        },
        "supporting_check": {
            "name": "forecast-weighted mean next-day excess return, forecast > 0",
            "value": wmean,
            "passed": check_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
