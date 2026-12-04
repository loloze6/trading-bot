import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.steady_rise.last_history_value"
    H = 10
    MIN_CELLS = 30

    # ---------- 1. Situation check ----------
    # Situation: the coin's 20-day rise exists and is not all carried by its 3 largest up days,
    # i.e. the raw residual share > 0. Side: long (outcome is a rise).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            agree = active & raw.notna() & (raw > 0) & (f > 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have a positive raw residual "
                           "share of the 20-day rise with a long forecast, which the plan's situation and side require."),
            "reading": "Situation bars are those whose raw steady_rise value (residual share, k 3, period 20) is above 0; the expected side is long (forecast > 0).",
        }

    # ---------- 2. Grid cells ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            trend = df["regime_trend"].astype(str).to_numpy()
            agit = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append({
                    "coin": coin,
                    "window": w,
                    "day": ts.iloc[i].floor("D"),
                    "ret": c1 / c0 - 1.0,
                    "forecast": fc[i],
                    "in_regime": (trend[i] == "rising") and (agit[i] == "calm"),
                })

    cells = pd.DataFrame(rows, columns=["coin", "window", "day", "ret", "forecast", "in_regime"])
    if len(cells):
        coin_mean = cells.groupby("coin")["ret"].mean()
        cells["excess"] = cells["ret"] - cells["coin"].map(coin_mean)
    else:
        cells["excess"] = []

    reg = cells[cells["in_regime"] & cells["forecast"].notna() & cells["excess"].notna()].copy()
    pos = reg[reg["forecast"] > 0]
    n_cells_pos = int(len(pos))
    n_days_pos = int(pos["day"].nunique()) if len(pos) else 0

    counts = {
        "independent grid cells in the regime with a forecast above 0": n_cells_pos,
        "days of those cells": n_days_pos,
        "grid cells in the regime": int(len(reg)),
        "days of grid cells in the regime": int(reg["day"].nunique()) if len(reg) else 0,
    }

    # ---------- 3. Main measure: slope t, clustered by day ----------
    slope = None
    t_val = None
    if len(reg) >= 3 and reg["forecast"].var(ddof=0) > 0:
        x = reg["forecast"].to_numpy(dtype=float)
        y = reg["excess"].to_numpy(dtype=float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        resid = y - X @ beta
        days = reg["day"].to_numpy()
        uniq = pd.unique(days)
        G = len(uniq)
        N, K = X.shape
        if G >= 2 and N > K:
            meat = np.zeros((K, K))
            for d in uniq:
                m = days == d
                s = X[m].T @ resid[m]
                meat += np.outer(s, s)
            corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            if np.isfinite(se) and se > 0:
                t_val = slope / se

    # ---------- 4. Supporting check ----------
    sw = reg["forecast"].sum() if len(reg) else 0.0
    if len(reg) and sw > 0:
        wmean = float((reg["forecast"] * reg["excess"]).sum() / sw)
        check_passed = bool(wmean > 0)
    else:
        wmean = None
        check_passed = False

    main = {
        "name": "slope of excess 10-bar return on forecast (rising calm grid cells)",
        "value": slope,
        "statistic": {"name": "slope t, day-clustered", "value": float(t_val)} if t_val is not None else None,
        "threshold": "confirm if t >= 2 with the supporting check passing; reject if t <= -2; otherwise inconclusive",
    }
    support = {
        "name": "forecast-weighted mean excess 10-bar return above 0",
        "value": wmean,
        "passed": check_passed,
    }

    # ---------- 5. Decision ----------
    if n_cells_pos < MIN_CELLS:
        status = "not observable"
        decided_by = (f"Only {n_cells_pos} independent grid cells in the rising calm regime have a forecast above 0, "
                      f"below the plan's minimum of {MIN_CELLS}.")
    elif t_val is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed (no forecast variation or too few days), so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and check_passed:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0, the plan's confirm rule."
    elif t_val <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less, the plan's reject rule."
    elif t_val >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the supporting check fails, the plan's inconclusive rule."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2, the plan's inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": bool(passed)},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided_by,
        "reading": ("Situation bars are those with a raw steady_rise value above 0 and a positive forecast; grid cells are rows 0, 10, 20, ... of each window "
                    "with a full 10-bar forward return, the coin's mean 10-bar return is taken over all its grid cells in all windows, the regression is OLS "
                    "with an intercept on all rising-calm cells (forecast 0 included) with day-clustered standard errors (cases on the same UTC day as one cluster), "
                    "and the minimum of 30 counts (coin, window, grid) cells in the regime with forecast above 0."),
    }
