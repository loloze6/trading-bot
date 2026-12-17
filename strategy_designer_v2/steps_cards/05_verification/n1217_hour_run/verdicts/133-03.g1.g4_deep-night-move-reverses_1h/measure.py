import numpy as np
import pandas as pd


def measure(bars):
    H = 8
    RAW = "debug_info.components.night_move.last_history_value"
    POST = "debug_info.components.night_move.post_pipeline_value"
    SIT_HOURS = {1, 2, 3}  # close times 01:00, 02:00, 03:00 UTC (the coming bar's start hour)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    per_coin_grid = {}
    for coin, wins in bars.items():
        grids = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True).copy()
            ts = pd.to_datetime(d["timestamp"], utc=True)
            close_hour = (ts + pd.Timedelta(hours=1)).dt.hour
            close = d["close"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values

            # raw 4-bar move: recorded raw value, else recomputed from prices (inside the window)
            ret4 = pd.Series(close).pct_change(4).values
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").values
                raw = np.where(np.isnan(raw), ret4, raw)
            else:
                raw = ret4
            in_sit = close_hour.isin(SIT_HOURS).values
            active = fc != 0
            expected_side = -np.sign(raw)  # fade the move
            ok = active & in_sit & (np.sign(fc) == expected_side) & ~np.isnan(raw)
            n_active += int(active.sum())
            n_agree += int(ok.sum())

            # ---------- grid for the criterion ----------
            n = len(d)
            pos = np.arange(0, n, H)
            fwd_pos = pos[pos + H < n]
            r8 = close[fwd_pos + H] / close[fwd_pos] - 1.0
            regime = d["regime"].astype(str).values[fwd_pos]
            post = (pd.to_numeric(d[POST], errors="coerce").values[fwd_pos]
                    if POST in d.columns else np.full(len(fwd_pos), np.nan))
            day = ts.dt.floor("D").values[fwd_pos]
            grids.append(pd.DataFrame({"r8": r8, "regime": regime, "f": post, "day": day}))
        if grids:
            per_coin_grid[coin] = pd.concat(grids, ignore_index=True)

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    main_name = "day-clustered t of the slope of excess 8-bar return on post_pipeline forecast"
    threshold = "confirm: t >= 2 with the supporting check passing; reject: t <= -2"
    reading = ("Situation bars are those whose close (timestamp + 1h) falls at 01:00, 02:00 or 03:00 UTC with the forecast's sign "
               "opposite to the raw 4-bar move; cases are the 8-bar grid bars (from each window's first row) whose recorded `regime` is "
               "mean_reversion with a recorded post_pipeline_value; the coin's mean is over all its grid 8-bar returns in all windows; "
               "the slope comes from OLS with intercept and a day-clustered sandwich SE (CR1 small-sample factor), days by the bar's "
               "UTC timestamp date; the top fifth is the round(n/5) cases with the largest |forecast|.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} active bars are night closes (01:00-03:00 UTC) with a forecast "
                           "fading the 4-bar move, below the 90% needed."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []
    for coin, g in per_coin_grid.items():
        mean8 = g["r8"].mean()
        c = g[(g["regime"] == "mean_reversion")].copy()
        c["ex"] = c["r8"] - mean8
        c = c.dropna(subset=["ex", "f"])
        cases.append(c)
    cases = pd.concat(cases, ignore_index=True) if cases else pd.DataFrame(columns=["ex", "f", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    slope, t = None, None
    if n_cases >= 3 and n_days >= 2 and np.var(cases["f"].values) > 0:
        y = cases["ex"].values.astype(float)
        X = np.column_stack([np.ones(n_cases), cases["f"].values.astype(float)])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in cases.groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = n_days
        k = 2
        corr = (G / (G - 1)) * ((n_cases - 1) / (n_cases - k)) if n_cases > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = float(slope / se) if np.isfinite(se) and se > 0 else None

    # supporting check
    sup_val, sup_pass = None, None
    if n_cases > 0:
        k5 = int(round(n_cases / 5.0))
        if k5 >= 1:
            order = np.argsort(-np.abs(cases["f"].values), kind="mergesort")[:k5]
            top = cases.iloc[order]
            sup_val = float(np.mean(top["ex"].values * np.sign(top["f"].values)))
            sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "day-clustered slope t", "value": t} if t is not None else None),
            "threshold": threshold}
    supporting = {"name": "mean excess 8-bar return in forecast direction, top fifth of |forecast|",
                  "value": sup_val, "passed": sup_pass}

    if n_cases < 300 or n_days < 100:
        status = "not observable"
        decided = f"The plan's minimum of 300 cases on 100 distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = f"The slope's t is {t:.2f} (>= 2) and the top-fifth cases' mean excess return in the forecast's direction is above 0."
    elif t <= -2:
        status = "rejected"
        decided = f"The slope's t is {t:.2f} (<= -2): the night moves continue rather than reverse."
    elif t >= 2:
        status = "inconclusive"
        decided = f"The slope's t is {t:.2f} (>= 2) but the supporting check fails."
    else:
        status = "inconclusive"
        decided = f"The slope's t is {t:.2f}, between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
