import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    LHV = "debug_info.components.month_fall.last_history_value"

    # ---------- 1. Situation check: 30-bar return negative -> short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if "forecast" not in df.columns or "close" not in df.columns:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if LHV in df.columns:
                raw = pd.to_numeric(df[LHV], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # fallback where the component is not recorded: 30-bar return from prices, inside the window
            recomputed = close / close.shift(30) - 1.0
            raw = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "clustered-by-day OLS slope of 10-bar forward excess return on forecast (short grid bars)"
    threshold = "confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2; otherwise inconclusive"
    reading = ("Coin mean 10-bar return is taken on the 0,10,20,... grid of all its windows pooled; the slope's t uses "
               "an OLS with intercept and a CR1 cluster-robust standard error clustered on the UTC day of the bar; "
               "independent cases are grid bars with forecast < 0 and a 10-bar forward return inside the window; "
               "the plan's minimum case counts are treated as 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90 % of the active bars (forecast not 0) are bars with a negative 30-bar return "
                           "held short, so the config does not do what the plan's situation (short only after a 30-day fall) says."
                           if agreement is not None else
                           "No active bar in the record: the forecast never takes the plan's short position."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        all_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((fc[i], r, ts.iloc[i].floor("D")))
        if not all_grid_rets:
            continue
        mu = float(np.mean(all_grid_rets))
        for f, r, d in coin_cases:
            rows.append({"coin": coin, "f": float(f), "y": r - mu, "short_excess": -r + mu, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "f", "y", "short_excess", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"independent cases": n_cases, "distinct days": n_days}

    slope = None
    t = None
    support_val = None
    support_pass = None
    if n_cases >= 3:
        X = np.column_stack([np.ones(n_cases), cases["f"].values])
        y = cases["y"].values
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            bread = np.linalg.inv(XtX)
            beta = bread @ X.T @ y
            e = y - X @ beta
            meat = np.zeros((2, 2))
            groups = cases.groupby("day").indices
            for _, idx in groups.items():
                s = X[idx].T @ e[idx]
                meat += np.outer(s, s)
            G = len(groups)
            k = 2
            if G > 1 and n_cases > k:
                c = (G / (G - 1)) * ((n_cases - 1) / (n_cases - k))
                V = c * bread @ meat @ bread
                se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
                slope = float(beta[1])
                t = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
            else:
                slope = float(beta[1])
        support_val = float(cases["short_excess"].mean())
        support_pass = bool(support_val > 0)
    elif n_cases > 0:
        support_val = float(cases["short_excess"].mean())
        support_pass = bool(support_val > 0)

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} independent cases (need 30) on {n_days} distinct days (need 20).")
    elif t is None or slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2:
        if support_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the mean short-side excess return is above 0."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check (mean short-side excess > 0) fails."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: deeper falls are followed by smaller falls or rebounds."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t is None else {"name": "slope t, clustered by day", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean short-side excess return (-fwd + coin mean 10-bar return) > 0",
            "value": support_val,
            "passed": support_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
