import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COL_RAW = "debug_info.components.depth_below_high.last_history_value"
    PERIOD = 30

    def to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            mx = s.abs().max()
            unit = "ms" if mx > 1e11 else "s"
            d = pd.to_datetime(s, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True, errors="coerce")
        return d.dt.strftime("%Y-%m-%d").values

    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = pd.to_numeric(df[COL_RAW], errors="coerce") if COL_RAW in df.columns \
                else pd.Series(np.nan, index=df.index)
            # fallback from prices only where 30 bars of the window are available
            hi = close.rolling(PERIOD, min_periods=PERIOD).max()
            raw_px = (close - hi) / hi * 100.0
            depth = raw.where(raw.notna(), raw_px)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (depth < 0) & (fc < 0)
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of excess 5-bar return on forecast (in-regime, 5-bar grid)"
    main_thr = "confirm: slope > 0 with t >= 2 (and supporting difference < 0); reject: slope < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with the close below its "
                           "30-day highest close (the plan's situation and side)." if n_active > 0 else
                           "The forecast is never non-zero, so the book never takes the plan's short position below the high."),
            "reading": "The situation is the raw depth (last_history_value, or recomputed from closes) below 0, the side is short (forecast < 0).",
        }

    # ---------------- 2. Criterion ----------------
    # coin mean 5-bar return over all windows (holding), non-overlapping grid
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            n = len(c)
            for i in range(0, n - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        if not np.isfinite(coin_mean.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            days = to_day(df["timestamp"].values)
            n = len(df)
            for i in range(0, n - H, H):
                if tr[i] != "choppy" or ag[i] != "calm":
                    continue
                if not np.isfinite(fc[i]) or not np.isfinite(c[i]) or not np.isfinite(c[i + H]) or c[i] <= 0:
                    continue
                r = c[i + H] / c[i] - 1.0
                rows.append((coin, days[i], float(fc[i]), r - coin_mean[coin]))

    data = pd.DataFrame(rows, columns=["coin", "day", "fc", "ex"])
    n_cases = int(len(data))
    n_coins = int(data["coin"].nunique()) if n_cases else 0
    n_days = int(data["day"].nunique()) if n_cases else 0
    counts = {"grid cases in the regime": n_cases, "coins": n_coins, "days": n_days}

    reading = ("Situation = raw depth below 0 on short bars; cases are bars at positions 0,5,10,... of each window with "
               "regime_trend 'choppy' and regime_agitation 'calm' and a non-missing forecast (zeros included); excess = "
               "5-bar return minus the coin's mean non-overlapping 5-bar return over all its windows; slope t uses "
               "day-clustered OLS standard errors (with the usual G/(G-1)(N-1)/(N-2) correction); thirds are the floor(n/3) "
               "lowest and highest forecasts; the plan's minimum counts give 'not observable'.")

    base = {
        "situation_check": {"agreement": float(agreement), "passed": True},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < 100 or n_coins < 6:
        base.update({
            "status": "not observable",
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": "deepest minus shallowest third mean excess return (Welch)", "value": None, "passed": None},
            "decided_by": ("Fewer than 100 grid cases in the regime (%d)" % n_cases if n_cases < 100
                           else "Cases spread over fewer than 6 coins (%d)" % n_coins) + ", the plan's minimum.",
        })
        return base

    x = data["fc"].values
    y = data["ex"].values
    X = np.column_stack([np.ones(n_cases), x])
    slope = np.nan
    t_slope = np.nan
    try:
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in data.groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = n_days
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0)) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        t_slope = slope / se if se and np.isfinite(se) and se > 0 else np.nan
    except np.linalg.LinAlgError:
        pass

    # supporting check
    order = np.argsort(x, kind="mergesort")
    k = n_cases // 3
    deep = y[order[:k]]
    shallow = y[order[n_cases - k:]]
    diff = float(np.mean(deep) - np.mean(shallow)) if k > 0 else np.nan
    sup_pass = bool(np.isfinite(diff) and diff < 0)

    if np.isfinite(t_slope) and slope > 0 and t_slope >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the deepest third's mean excess return is below the shallowest third's (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails (deepest minus shallowest not below 0): inconclusive."
    elif np.isfinite(t_slope) and slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: deeper slides are followed by higher excess returns (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2 (or cannot be computed): inconclusive rule."

    base.update({
        "status": status,
        "main_measure": {
            "name": main_name,
            "value": None if not np.isfinite(slope) else slope,
            "statistic": {"name": "OLS slope t, day-clustered", "value": None if not np.isfinite(t_slope) else float(t_slope)},
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "deepest minus shallowest third mean excess 5-bar return (Welch difference)",
            "value": None if not np.isfinite(diff) else diff,
            "passed": sup_pass,
        },
        "decided_by": decided,
    })
    return base
