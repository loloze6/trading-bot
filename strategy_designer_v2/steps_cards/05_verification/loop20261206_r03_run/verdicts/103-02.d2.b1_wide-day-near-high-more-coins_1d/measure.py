import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.wide_near_high.last_history_value"

    def _num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        return np.full(len(df), np.nan)

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): a day's high-to-low range that is wide against the 20-day std of
    # daily returns, scaled by nearness to the 20-day closing high. This is a graded,
    # never-negative measure, so the situation holds whenever that measure is > 0.
    # Expected side: long (the outcome is a rise).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = _num(df, "forecast")
            raw = _num(df, RAW)
            high = _num(df, "high")
            low = _num(df, "low")
            close = _num(df, "close")
            # Where the component is not recorded, use the price-based condition:
            # a positive range on a valid close.
            price_sit = (high - low > 0) & (close > 0)
            sit = np.where(np.isfinite(raw), raw > 0, price_sit)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "pooled slope of 5-day excess return (vs coin's normal 5-day drift) on forecast"
    threshold = "confirm if slope t >= 2 and top-third mean excess > 0; reject if slope t <= -2"
    sup_name = "mean 5-day excess return of top-third-forecast grid cases > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars with a positive "
                           "range-times-proximity value, so the config does not trade the plan's situation on its side."
                           if n_active > 0 else
                           "No bar has a non-zero forecast, so the config never takes the plan's position."),
            "reading": "Situation taken as a positive raw component value (or a positive high-low range where not recorded), side long; the regime is left to the regime columns.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # Normal 5-day drift: mean of non-overlapping 5-bar returns over all the coin's windows
        all_rets = []
        cand = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = _num(df, "close")
            fc = _num(df, "forecast")
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array(["unknown"] * len(df))
            agit = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else np.array(["unknown"] * len(df))
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if (trend[i] == "rising" and agit[i] == "agitated"
                        and np.isfinite(fc[i]) and fc[i] > 0 and not pd.isna(ts.iloc[i])):
                    cand.append((ts.iloc[i].floor("D"), float(fc[i]), r))
        if len(all_rets) == 0:
            continue
        drift = float(np.mean(all_rets))
        for d, f, r in cand:
            rows.append({"coin": coin, "day": d, "f": f, "ex": r - drift})

    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "ex"])
    n_cases = int(len(cases))
    n_coins = int(cases["coin"].nunique()) if n_cases else 0
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "coins": n_coins, "days": n_days}

    slope = None
    t = None
    top_mean = None
    if n_cases >= 3 and n_days >= 2 and np.var(cases["f"].to_numpy()) > 0:
        x = cases["f"].to_numpy(dtype=float)
        y = cases["ex"].to_numpy(dtype=float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        meat = np.zeros((2, 2))
        day_codes = pd.factorize(cases["day"])[0]
        G = int(day_codes.max()) + 1
        for g in range(G):
            m = day_codes == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        N, K = len(y), 2
        corr = (G / (G - 1)) * ((N - 1) / (N - K)) if G > 1 and N > K else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        t = float(slope / se) if np.isfinite(se) and se > 0 else None
    if n_cases > 0:
        q = float(np.quantile(cases["f"].to_numpy(dtype=float), 2.0 / 3.0))
        top = cases[cases["f"] >= q]
        top_mean = float(top["ex"].mean()) if len(top) else None
        counts["top-third grid cases"] = int(len(top))

    sup_pass = None if top_mean is None else bool(top_mean > 0)

    if n_cases < 100 or n_coins < 5:
        status = "not observable"
        decided = (f"The plan's minimum of at least 100 grid cases over at least 5 coins is not reached "
                   f"({n_cases} cases over {n_coins} coins).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third mean excess return is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger width x nearness is followed by a smaller rise than the coin's drift."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-third mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t, standard errors clustered by day", "value": t} if t is not None else None,
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": top_mean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Grid = bars at positions 0,5,10,... of each window with a 5-bar return inside the window; "
                    "normal drift = the coin's mean non-overlapping 5-bar return over all its windows; slope from pooled OLS "
                    "with an intercept and day-clustered errors; top third = cases with forecast at or above the pooled "
                    "2/3 quantile; the plan's 'fewer than 100 cases or 5 coins' is reported as not observable."),
    }
