import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    RAW = "debug_info.components.scaled_fall.last_history_value"
    T_CONFIRM = 2.0
    T_REJECT = -2.0
    MIN_GRID = 100
    MIN_POS_DAYS = 40

    # ---------- 1. Situation check: active bars must be down days (scaled fall > 0), long ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            prev_ret = close / close.shift(1) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # situation: the raw scaled fall is > 0 (a down day); recompute from prices when not recorded
            sit = pd.Series(False, index=d.index)
            has_raw = raw.notna()
            sit[has_raw] = raw[has_raw] > 0
            no_raw = ~has_raw & prev_ret.notna()
            sit[no_raw] = prev_ret[no_raw] < 0
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "t of the slope of choppy-grid 2-day excess return on forecast"
    threshold = "confirm if t >= 2 (with positive mean excess on forecast > 0); reject if t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars in the record, so the forecast cannot be checked against the plan's situation."
                           if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long on a down day (scaled fall > 0), "
                           "as the Fidelity's situation and side require."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    # holding: each coin's mean 2-day return over all its windows, non-overlapping grid
    hold_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                r = c[i + H] / c[i] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        hold_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        hm = hold_mean.get(coin, np.nan)
        if not np.isfinite(hm):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            reg = d["regime_trend"].astype(str).to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True).dt.floor("D")
            for i in range(0, len(c) - H, H):
                if reg[i] != "choppy":
                    continue
                r = c[i + H] / c[i] - 1.0
                if not (np.isfinite(r) and np.isfinite(fc[i])):
                    continue
                rows.append((str(ts.iloc[i]), float(fc[i]), r - hm))

    n_grid = len(rows)
    if n_grid:
        days = np.array([r[0] for r in rows])
        x = np.array([r[1] for r in rows])
        y = np.array([r[2] for r in rows])
    else:
        days = np.array([]); x = np.array([]); y = np.array([])
    pos = x > 0
    n_pos_bars = int(pos.sum())
    n_pos_days = int(len(np.unique(days[pos]))) if n_pos_bars else 0

    # slope and day-clustered t
    slope = None
    t_slope = None
    n_days = int(len(np.unique(days))) if n_grid else 0
    if n_grid >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(n_grid), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        meat = np.zeros((2, 2))
        for g in np.unique(days):
            m = days == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        G = n_days
        if G > 1:
            corr = (G / (G - 1.0)) * ((n_grid - 1.0) / (n_grid - 2.0))
            V = corr * XtX_inv @ meat @ XtX_inv
            if V[1, 1] > 0:
                slope = float(beta[1])
                t_slope = float(beta[1] / np.sqrt(V[1, 1]))
        if slope is None:
            slope = float(beta[1])

    mean_pos = float(np.mean(y[pos])) if n_pos_bars else None
    sup_passed = None if mean_pos is None else bool(mean_pos > 0)

    counts = {
        "choppy grid bars": int(n_grid),
        "days with forecast > 0": int(n_pos_days),
        "grid bars with forecast > 0": int(n_pos_bars),
        "days (clusters)": int(n_days),
    }

    if n_grid < MIN_GRID or n_pos_days < MIN_POS_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum counts are not reached: {n_grid} choppy grid bars (100 needed) and "
                   f"{n_pos_days} days with forecast > 0 (40 needed).")
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or a single day), so neither rule is met."
    elif t_slope >= T_CONFIRM and sup_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return on forecast > 0 grid bars is positive."
    elif t_slope <= T_REJECT:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_slope >= T_CONFIRM:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return on forecast > 0 grid bars is not positive."
    else:
        status = "inconclusive"
        decided = "The slope's t is strictly between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": t_slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t, day-clustered (slope=%s)" % (
                "null" if slope is None else repr(slope)), "value": t_slope},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean 2-day excess return on choppy grid bars with forecast > 0",
            "value": mean_pos,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases of one day are pooled through day-clustered (CR1) standard errors of the OLS slope; "
                    "the grid is positions 0,2,4,... of each window, kept when regime_trend is 'choppy' and t+2 is in the window; "
                    "holding is the coin's mean 2-day return on that grid over all its windows; '40 days with forecast > 0' "
                    "counts distinct UTC dates among choppy grid bars with forecast > 0; and a missing minimum gives "
                    "'not observable'."),
    }
