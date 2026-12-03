import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.wide_day.last_history_value"
    H = 5

    def raw_from_prices(df):
        rng = (df["high"].astype(float) - df["low"].astype(float))
        mean20 = rng.rolling(20, min_periods=20).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            val = rng / mean20 - 1.0
        return val.where(mean20 > 0)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            raw = raw.where(raw.notna(), raw_from_prices(df))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situation = raw.notna() & (raw > 0)
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "slope t of 5-bar excess return on forecast, grid bars in choppy calm"
    threshold = "confirm if t >= 2 and check passes; reject if t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the day's range "
                           "exceeds its 20-day mean (raw value > 0), as the plan's situation requires."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if rt[i] == "choppy" and ra[i] == "calm" and np.isfinite(fc[i]):
                    coin_rows.append((ts.iloc[i].floor("D"), r, float(fc[i])))
        if coin_rets:
            m = float(np.mean(coin_rets))
            for d, r, f in coin_rows:
                rows.append((d, r - m, f))

    if rows:
        data = pd.DataFrame(rows, columns=["day", "ex", "fc"])
    else:
        data = pd.DataFrame(columns=["day", "ex", "fc"])

    n_days = int(data["day"].nunique()) if len(data) else 0
    pos = data[data["fc"] > 0] if len(data) else data
    n_pos_days = int(pos["day"].nunique()) if len(pos) else 0
    n_pos_bars = int(len(pos))

    # supporting check
    sup_val = float(pos["ex"].mean()) if len(pos) else None
    sup_pass = (sup_val is not None) and bool(sup_val > 0)

    # regression with day-clustered t (score contributions summed per day)
    slope = None
    t = None
    if len(data) >= 3 and data["fc"].var() > 0 and n_days >= 2:
        x = data["fc"].values.astype(float)
        y = data["ex"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        sc = pd.DataFrame(X * e[:, None], columns=["a", "b"])
        sc["day"] = data["day"].values
        S = sc.groupby("day")[["a", "b"]].sum().values
        G = S.shape[0]
        meat = S.T @ S
        V = XtX_inv @ meat @ XtX_inv * (G / (G - 1.0))
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = float(slope / se) if np.isfinite(se) and se > 0 else None

    counts = {
        "independent day-cases on the grid in the regime": n_days,
        "cases with forecast > 0 (day-cases)": n_pos_days,
        "grid bars with forecast > 0": n_pos_bars,
    }

    if n_days < 100:
        status = "not observable"
        decided = f"Fewer than 100 independent day-cases on the grid in the regime ({n_days})."
    elif n_pos_days < 30:
        status = "not observable"
        decided = f"Fewer than 30 cases with forecast > 0 ({n_pos_days} day-cases)."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no forecast variation), so neither confirm nor reject is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return on forecast > 0 grid bars is above 0."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t is None else {"name": "OLS slope t, day-clustered", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 5-bar return on grid bars with forecast > 0 above 0",
            "value": sup_val,
            "passed": sup_pass if sup_val is not None else None,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Summing one day's bars into one case is read as a day-clustered standard error for the slope "
                    "(residual x regressor summed per day, G/(G-1) correction), the coin mean 5-bar return is taken on "
                    "the same non-overlapping grid over all its windows and regimes, and the minimum of 30 cases with "
                    "forecast > 0 is counted in distinct days like the 100 independent day-cases."),
    }
