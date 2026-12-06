import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RANGE_ID = "range_std"

    def _comp_value(df, comp_id, field="last_history_value"):
        flat = f"debug_info.components.{comp_id}.{field}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, cell in enumerate(df["debug_info.components"].to_numpy()):
            d = cell
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    v = c.get(field)
                    try:
                        out[i] = float(v)
                    except (TypeError, ValueError):
                        pass
        return out

    def _range_ratio_from_prices(df):
        close = df["close"].astype(float)
        rng = (df["high"].astype(float) - df["low"].astype(float)) / close
        std = close.pct_change().rolling(20, min_periods=20).std()
        return (rng / std).to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _comp_value(df, RANGE_ID)
            recomputed = _range_ratio_from_prices(df)
            raw = np.where(np.isnan(raw), recomputed, raw)
            active = np.nan_to_num(fc) != 0
            situation = np.nan_to_num(raw, nan=-1.0) > 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 3-day excess return on forecast (cases with forecast > 0, 3-bar grid)"
    main_thr = "slope t >= 2 confirms (with check mean > 0); slope t <= -2 rejects; otherwise inconclusive"
    check_name = "mean 3-day excess return of down-close cases with forecast above the case median"
    reading = ("The situation is any bar whose raw range-to-20-day-return-std ratio (last_history_value, recomputed "
               "from prices where missing) is positive, held long, the regime being left to the regime columns; "
               "the slope t is the OLS slope t with a day-clustered sandwich error (per-day sums of score terms, "
               "G/(G-1) correction); the coin's mean 3-day return is the mean of its non-overlapping 3-bar grid "
               "returns over all its windows; a down-close needs the previous bar in the same window; minimum counts "
               "not reached give 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars with a positive "
                           "range-to-return-std ratio, the plan's graded wide-day situation on its long side."
                           if n_active > 0 else "No bar has a non-zero forecast, so the config never takes the plan's long position."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                coin_grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    down = bool(i >= 1 and np.isfinite(close[i - 1]) and close[i] < close[i - 1])
                    coin_cases.append((ts.iloc[i].strftime("%Y-%m-%d"), float(fc[i]), r, down))
        if not coin_grid_rets:
            continue
        mu = float(np.mean(coin_grid_rets))
        for day, f, r, down in coin_cases:
            rows.append({"coin": coin, "day": day, "f": f, "ex": r - mu, "down": down})

    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "ex", "down"])
    n_cases = int(len(cases))

    slope = None
    t_slope = None
    n_days = int(cases["day"].nunique()) if n_cases else 0
    if n_cases >= 3 and cases["f"].nunique() > 1:
        X = np.column_stack([np.ones(n_cases), cases["f"].to_numpy()])
        y = cases["ex"].to_numpy()
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        score = X * e[:, None]
        sdf = pd.DataFrame(score, columns=["a", "b"])
        sdf["day"] = cases["day"].to_numpy()
        S = sdf.groupby("day")[["a", "b"]].sum().to_numpy()
        G = S.shape[0]
        meat = S.T @ S
        if G > 1:
            meat = meat * G / (G - 1)
        V = XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None

    if n_cases:
        med = float(cases["f"].median())
        chk = cases[(cases["down"]) & (cases["f"] > med)]
    else:
        chk = cases
    n_check = int(len(chk))
    check_mean = float(chk["ex"].mean()) if n_check > 0 else None
    check_pass = (check_mean > 0) if check_mean is not None else None

    counts = {"grid cases": n_cases, "down-close check cases": n_check, "days with cases": n_days}

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} grid cases, below the plan's minimum of 100 across all coins and windows."
    elif n_check < 20:
        status = "not observable"
        decided = f"Only {n_check} down-close cases above the median forecast, below the plan's minimum of 20."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and check_pass:
        status = "confirmed"
        decided = "The slope t is 2 or more and the down-close check's mean excess return is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope t is 2 or more but the down-close check's mean is not above 0."
    else:
        status = "inconclusive"
        decided = "The slope t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t, day-clustered", "value": t_slope} if t_slope is not None else None,
            "threshold": main_thr,
        },
        "supporting_check": {"name": check_name, "value": check_mean, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
