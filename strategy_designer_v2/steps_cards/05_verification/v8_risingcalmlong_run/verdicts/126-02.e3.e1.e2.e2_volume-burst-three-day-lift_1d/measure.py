import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    VCOL = "debug_info.components.volume_excess.last_history_value"

    def _vol_excess_recomputed(df):
        v = pd.to_numeric(df["volume"], errors="coerce")
        prior_mean = v.shift(1).rolling(30, min_periods=30).mean()
        out = v / prior_mean - 1.0
        out[~np.isfinite(out)] = np.nan
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            close = pd.to_numeric(df["close"], errors="coerce")
            up = close > close.shift(1)
            if VCOL in df.columns:
                vx = pd.to_numeric(df[VCOL], errors="coerce")
            else:
                vx = pd.Series(np.nan, index=df.index)
            vx = vx.where(vx.notna(), _vol_excess_recomputed(df))
            situ = up & (vx > 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    situation_check = {"agreement": agreement, "passed": passed}

    main_name = "forecast-weighted mean 3-bar excess return over the coin's mean 3-bar return"
    main_thr = "confirm: mean > 0 with t >= 2 (and supporting check passes); reject: mean < 0 with t <= -2"
    sup_name = "OLS coefficient of volume excess on 3-bar excess return, controlling for the up day's return (t >= 1, > 0)"
    reading = ("Cases are grid bars (positions 0,3,6,... per window) with forecast > 0 and a 3-bar return inside the window; "
               "the drift is the coin's mean grid 3-bar return over all its windows; the weighted mean's t uses the "
               "forecast-weighted deviations summed per UTC day (clustered SE with D/(D-1) correction); the supporting "
               "regression is ordinary OLS with an intercept on the raw volume excess and the day's return, unweighted, "
               "dropping cases with a missing value (e.g. a window's first bar); the situation is an up day with raw "
               "volume excess > 0, long, regime excluded from the check.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long on an up day (close above "
                           "prior close) with volume above its prior 30-day mean, so the config does not do what the "
                           "plan's Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if VCOL in df.columns:
                vx = pd.to_numeric(df[VCOL], errors="coerce")
            else:
                vx = pd.Series(np.nan, index=df.index)
            vx = vx.where(vx.notna(), _vol_excess_recomputed(df)).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.strftime("%Y-%m-%d").values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if fc[i] > 0:
                    dr = np.nan
                    if i >= 1 and np.isfinite(close[i - 1]) and close[i - 1] > 0:
                        dr = close[i] / close[i - 1] - 1.0
                    coin_cases.append({"coin": coin, "day": days[i], "f": float(fc[i]),
                                       "r": r, "vx": float(vx[i]) if np.isfinite(vx[i]) else np.nan,
                                       "dr": dr})
        if coin_rets:
            drift = float(np.mean(coin_rets))
            for c in coin_cases:
                c["e"] = c["r"] - drift
                rows.append(c)

    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "r", "vx", "dr", "e"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    m = None
    t = None
    if n_cases > 0 and cases["f"].sum() > 0:
        W = cases["f"].sum()
        m = float((cases["f"] * cases["e"]).sum() / W)
        dev = cases["f"] * (cases["e"] - m)
        per_day = dev.groupby(cases["day"]).sum().values
        D = len(per_day)
        if D > 1:
            var = (per_day ** 2).sum() * D / (D - 1) / (W ** 2)
            se = np.sqrt(var)
            t = float(m / se) if se > 0 else None

    # supporting check
    sup_coef = None
    sup_t = None
    sup_pass = None
    reg = cases.dropna(subset=["e", "vx", "dr"])
    if len(reg) > 3:
        X = np.column_stack([np.ones(len(reg)), reg["vx"].values, reg["dr"].values])
        y = reg["e"].values
        try:
            XtX_inv = np.linalg.inv(X.T @ X)
            beta = XtX_inv @ X.T @ y
            resid = y - X @ beta
            dof = len(y) - X.shape[1]
            s2 = (resid @ resid) / dof
            se_b = np.sqrt(s2 * np.diag(XtX_inv))
            sup_coef = float(beta[1])
            sup_t = float(beta[1] / se_b[1]) if se_b[1] > 0 else None
            sup_pass = bool(sup_t is not None and sup_coef > 0 and sup_t >= 1)
        except np.linalg.LinAlgError:
            sup_pass = False
    else:
        sup_pass = False

    counts = {"cases": n_cases, "distinct days": n_days, "regression cases": int(len(reg))}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided_by = (f"Minimum counts not reached: {n_cases} cases (need 100) on {n_days} distinct days (need 60).")
    elif m is None or t is None:
        status = "inconclusive"
        decided_by = "The weighted mean or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided_by = "The forecast-weighted mean excess return is above 0 with t >= 2 and the volume coefficient is above 0 with t >= 1."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided_by = "The forecast-weighted mean excess return is below 0 with t <= -2: heavy volume marks exhaustion."
    elif t >= 2:
        status = "inconclusive"
        decided_by = "The weighted mean has t >= 2 but the supporting check fails (volume coefficient not above 0 with t >= 1)."
    else:
        status = "inconclusive"
        decided_by = "The weighted mean's t lies between -2 and 2, so heavy-volume up days do no better than ordinary ones."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": {"name": main_name, "value": m,
                         "statistic": ({"name": "t of the weighted mean, cases summed by day", "value": t}
                                       if t is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": sup_t, "passed": sup_pass,
                             "coefficient": sup_coef} if True else None,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
