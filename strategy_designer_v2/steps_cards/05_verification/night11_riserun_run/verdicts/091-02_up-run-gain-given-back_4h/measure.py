import numpy as np
import pandas as pd


def measure(bars):
    H = 18
    RAW = "debug_info.components.up_run_gain.last_history_value"
    FALLING_REGIME = "unknown"  # the only regime with a strategy; "chop" is the veto (price evolution >= -10)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            if not active.any():
                continue
            close = pd.to_numeric(d["close"], errors="coerce")
            up_bar = close > close.shift(1)
            # first row of a window: no previous close inside the window, rely on raw value only
            up_bar = up_bar.where(close.shift(1).notna(), True)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            in_run = (raw > 0) & up_bar
            falling = d["regime"].astype(str) == FALLING_REGIME
            ok = active & in_run & falling & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)
    situation = {"agreement": agreement, "passed": passed}

    main_name = "slope of 18-bar excess return on |forecast| (short cases)"
    thr = "confirm: slope t <= -2 with supporting check passing; reject: slope t >= +2 or mean short-direction unusual move t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": "fewer than 90% of the bars with a non-zero forecast are short bars inside a run of up closes "
                          "(raw run gain > 0) in the falling profile, as the Fidelity's situation and side require.",
            "reading": "The falling profile is read as regime 'unknown' (the regime not vetoed to chop), and a run bar as a "
                       "positive raw run gain on a bar whose close rose from the previous close.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((r, abs(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for r, f, day in coin_cases:
            rows.append({"excess": r - drift, "size": f, "day": day})

    cases = pd.DataFrame(rows, columns=["excess", "size", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    slope = None
    slope_t = None
    mean_short = None
    mean_short_t = None

    if n_cases >= 3:
        y = cases["excess"].values.astype(float)
        x = cases["size"].values.astype(float)
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            u = y - X @ beta
            groups = cases["day"].values
            G = len(np.unique(groups))
            meat = np.zeros((2, 2))
            for g in np.unique(groups):
                m = groups == g
                s = X[m].T @ u[m]
                meat += np.outer(s, s)
            if G > 1:
                adj = (G / (G - 1)) * ((n_cases - 1) / (n_cases - 2))
                V = XtX_inv @ meat @ XtX_inv * adj
                se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
                slope = float(beta[1])
                slope_t = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
            else:
                slope = float(beta[1])
        # mean unusual move in short direction, day-clustered t
        v = -y
        mean_short = float(np.mean(v))
        dev = pd.Series(v - mean_short).groupby(cases["day"].values).sum().values
        G = len(dev)
        if G > 1:
            se = np.sqrt(np.sum(dev ** 2) * G / (G - 1)) / n_cases
            mean_short_t = float(mean_short / se) if se > 0 else None

    support_pass = None if mean_short is None else bool(mean_short > 0)
    supporting = {"name": "mean unusual move in the short direction (-excess) > 0",
                  "value": mean_short, "passed": support_pass}
    main = {"name": main_name, "value": slope,
            "statistic": {"name": "slope t, day-clustered", "value": slope_t} if slope_t is not None else None,
            "threshold": thr}
    counts["mean short-direction unusual move t"] = mean_short_t if mean_short_t is not None else None
    counts = {"cases": n_cases, "distinct days": n_days}

    reading = ("Cases are grid bars (positions 0, 18, 36, ... of each window) with forecast < 0; the coin's drift is the mean of "
               "all its 18-bar grid returns over all windows; t's are day-clustered (cluster-robust OLS slope, clustered mean); "
               "the plan's 'fewer is inconclusive' minimum is reported as 'not observable' as the workflow requires; the falling "
               "profile is regime 'unknown'.")

    if n_cases < 100 or n_days < 30:
        status = "not observable"
        decided = f"The minimum of 100 cases on 30 distinct days is not reached ({n_cases} cases on {n_days} days)."
    elif slope_t is not None and slope_t >= 2:
        status = "rejected"
        decided = "Reject: the slope has t >= +2 (larger runs are followed by rises relative to drift)."
    elif mean_short_t is not None and mean_short_t <= -2:
        status = "rejected"
        decided = "Reject: the mean unusual move in the short direction has t <= -2 (the cases rise more than drift)."
    elif slope_t is not None and slope_t <= -2 and support_pass:
        status = "confirmed"
        decided = "Confirm: the slope has t <= -2 and the mean short-direction unusual move is above 0."
    elif slope_t is not None and slope_t <= -2:
        status = "inconclusive"
        decided = "The slope has t <= -2 but the supporting check fails, so the result is inconclusive."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's |t| < 2 (or undefined) and no reject rule is met."

    return {
        "status": status,
        "situation_check": situation,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
