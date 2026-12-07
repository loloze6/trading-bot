import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.wide_day.last_history_value"
    H = 3
    LONG_P = 20

    def raw_from_prices(df):
        rng = (df["high"].astype(float) - df["low"].astype(float))
        mean_rng = rng.rolling(LONG_P, min_periods=LONG_P).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            val = rng / mean_rng - 1.0
        return val.replace([np.inf, -np.inf], np.nan)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            recomputed = raw_from_prices(df)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "cluster-by-day t of the slope of 3-day excess return on forecast, in-regime grid bars"
    threshold_txt = "confirm: t >= 2 with down-close check mean > 0; reject: t <= -2; otherwise inconclusive"
    reading = ("The situation is a recorded (or, where missing, price-recomputed) raw range expansion above 0 with a "
               "positive forecast; the grid is positions 0,3,6,... of each window keeping bars with a full 3-bar "
               "forward return, the coin's mean 3-day return is taken over all its grid bars in all windows, "
               "'cases of the same day summed into one' is read as OLS with day-clustered standard errors "
               "(G/(G-1) correction), the supporting check uses the in-regime grid sample with the prior close "
               "inside the window, and unmet minimum counts give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are wide-range days (raw expansion > 0) "
                           "with a long forecast, so the config does not do what the plan's Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                ret = c1 / c0 - 1.0
                prev = close[t - 1] if t >= 1 else np.nan
                down = bool(np.isfinite(prev) and close[t] < prev)
                coin_rows.append({
                    "coin": coin, "ret": ret, "fc": fc[t],
                    "day": ts.iloc[t].normalize(),
                    "inreg": (tr[t] == "rising") and (ag[t] == "agitated"),
                    "down": down,
                })
        if coin_rows:
            cmean = float(np.mean([r["ret"] for r in coin_rows]))
            for r in coin_rows:
                r["ex"] = r["ret"] - cmean
            rows.extend(coin_rows)

    d = pd.DataFrame(rows)
    if len(d) > 0:
        s = d[d["inreg"] & d["fc"].notna() & d["ex"].notna()].copy()
    else:
        s = pd.DataFrame(columns=["coin", "ret", "fc", "day", "inreg", "down", "ex"])

    n_cases = int(len(s))
    pos = s[s["fc"] > 0] if n_cases else s
    n_pos = int(len(pos))
    downpos = pos[pos["down"].astype(bool)] if n_pos else pos
    n_down = int(len(downpos))
    n_days = int(s["day"].nunique()) if n_cases else 0

    counts = {
        "in-regime grid cases": n_cases,
        "cases with forecast above 0": n_pos,
        "forecast above 0 on down-close days": n_down,
        "days the in-regime cases fall on": n_days,
    }

    # slope and clustered t
    slope = None
    tstat = None
    if n_cases >= 3 and s["fc"].astype(float).var() > 0:
        y = s["ex"].astype(float).values
        x = s["fc"].astype(float).values
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        days = s["day"].values
        meat = np.zeros((2, 2))
        uniq = pd.unique(days)
        for g in uniq:
            m = days == g
            sg = X[m].T @ e[m]
            meat += np.outer(sg, sg)
        G = len(uniq)
        if G > 1:
            V = XtX_inv @ meat @ XtX_inv * (G / (G - 1.0))
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tstat = float(slope / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    sup_mean = float(downpos["ex"].astype(float).mean()) if n_down > 0 else None
    sup_pass = (sup_mean > 0) if sup_mean is not None else None

    main = {
        "name": main_name,
        "value": slope,
        "statistic": ({"name": "slope t, day-clustered", "value": tstat} if tstat is not None else None),
        "threshold": threshold_txt,
    }
    supporting = {
        "name": "mean 3-day excess return, forecast > 0 and down-close grid bars",
        "value": sup_mean,
        "passed": sup_pass,
    }

    if n_cases < 150:
        status, decided = "not observable", f"Only {n_cases} in-regime grid cases, fewer than the 150 the plan requires."
    elif n_pos < 40:
        status, decided = "not observable", f"Only {n_pos} grid cases with forecast above 0, fewer than the 40 required."
    elif n_down < 15:
        status, decided = "not observable", f"Only {n_down} forecast-above-0 cases on down-close days, fewer than the 15 required."
    elif tstat is None:
        status, decided = "inconclusive", "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2:
        if sup_pass:
            status, decided = "confirmed", "The slope's t is 2 or more and the down-close check mean is above 0."
        else:
            status, decided = "inconclusive", "The slope's t is 2 or more but the down-close check mean is not above 0."
    elif tstat <= -2:
        status, decided = "rejected", "The slope's t is -2 or less."
    else:
        status, decided = "inconclusive", "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
