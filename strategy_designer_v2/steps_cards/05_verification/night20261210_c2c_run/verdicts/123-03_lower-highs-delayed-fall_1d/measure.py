import numpy as np
import pandas as pd


def measure(bars):
    H = 6
    RAW = "debug_info.components.lower_highs_run.last_history_value"

    def to_ts(s):
        if np.issubdtype(s.dtype, np.number):
            v = s.dropna()
            m = float(v.abs().median()) if len(v) else 0.0
            unit = "s" if m < 1e11 else ("ms" if m < 1e14 else ("us" if m < 1e17 else "ns"))
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            high = pd.to_numeric(d["high"], errors="coerce")
            # situation from prices: yesterday's high below the high before it (run of lower highs ending on the signal day)
            price_sit = (high.shift(1) < high.shift(2)).fillna(False)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                sit = pd.Series(np.where(raw.notna(), raw > 0, price_sit), index=d.index).astype(bool)
            else:
                sit = price_sit.astype(bool)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "slope t of 6-bar excess fall on |forecast| (day-clustered)"
    threshold = "t >= 2 confirms (with mean excess fall > 0); t <= -2 rejects; at least 30 cases on at least 20 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars in the record." if agreement is None else
                           "Fewer than 90% of the bars with a non-zero forecast are short bars following a lower daily high "
                           "(the plan's situation and side), so the config does not do what the Fidelity says."),
            "reading": "The situation is taken as the component's raw run length above 0 (or, where it is not recorded, yesterday's high below the day before's), on the short side.",
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = to_ts(d["timestamp"])
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    coin_cases.append((r, abs(float(f)), ts.iloc[i].normalize()))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for r, x, day in coin_cases:
            case_rows.append({"y": -(r - drift), "x": x, "day": day})

    cases = pd.DataFrame(case_rows, columns=["y", "x", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}
    reading = ("Cases are grid bars (positions 0, 6, 12, ... of each window) with forecast below 0 and a full 6-bar return inside "
               "the window, drift is the coin's mean 6-bar return on the same grid over all its windows, and 'cases on the same day "
               "summed together' is read as an OLS slope (with intercept) whose standard error is clustered by UTC day "
               "(residual scores summed per day, CR1 correction).")

    slope = None
    t_stat = None
    mean_ex = float(cases["y"].mean()) if n_cases else None
    if n_cases >= 3:
        x = cases["x"].values.astype(float)
        y = cases["y"].values.astype(float)
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            scores = X * e[:, None]
            sdf = pd.DataFrame(scores, columns=["a", "b"])
            sdf["day"] = cases["day"].values
            S = sdf.groupby("day")[["a", "b"]].sum().values
            G = S.shape[0]
            if G >= 2:
                meat = S.T @ S
                corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
                V = corr * XtX_inv @ meat @ XtX_inv
                se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
                slope = float(beta[1])
                if np.isfinite(se) and se > 0:
                    t_stat = float(beta[1] / se)

    sup_passed = None if mean_ex is None else bool(mean_ex > 0)
    supporting = {"name": "mean excess fall over all cases > 0", "value": mean_ex, "passed": sup_passed}
    main = {"name": main_name, "value": slope,
            "statistic": None if t_stat is None else {"name": "slope t, day-clustered", "value": t_stat},
            "threshold": threshold}
    sc = {"agreement": float(agreement), "passed": True}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = f"Minimum counts not reached: {n_cases} cases (need 30) on {n_days} distinct days (need 20)."
    elif t_stat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in |forecast| or one day only), so neither confirm nor reject is met."
    elif t_stat >= 2 and sup_passed:
        status = "confirmed"
        decided = "Slope t is 2 or more with at least 30 cases on at least 20 days, and the mean excess fall is above 0."
    elif t_stat <= -2:
        status = "rejected"
        decided = "Slope t is -2 or less with at least 30 cases on at least 20 days."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "Slope t is 2 or more but the mean excess fall is at or below 0."
    else:
        status = "inconclusive"
        decided = "Slope t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
