import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "vol_growth"

    def _to_days(ts):
        s = pd.Series(ts)
        if np.issubdtype(s.dtype, np.number):
            mx = np.nanmax(s.values.astype(float)) if len(s) else 0
            unit = "ms" if mx > 1e11 else "s"
            d = pd.to_datetime(s, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True, errors="coerce")
        return d.dt.floor("D").astype(str).values

    def _comp_raw(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").values.astype(float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].values):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, str):
                        try:
                            c = json.loads(c)
                        except Exception:
                            c = None
                    if isinstance(c, dict):
                        try:
                            out[i] = float(c.get("last_history_value"))
                        except Exception:
                            pass
        return out

    def _vol_logratio(vol):
        # fallback: log(mean vol t-29..t / mean vol t-59..t-30), inside the window only
        v = pd.Series(np.asarray(vol, dtype=float))
        recent = v.rolling(30, min_periods=30).mean()
        prior = recent.shift(30)
        with np.errstate(divide="ignore", invalid="ignore"):
            r = np.log(recent / prior)
        return r.replace([np.inf, -np.inf], np.nan).values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = _comp_raw(df)
            fb = _vol_logratio(df["volume"].values)
            raw = np.where(np.isnan(raw), fb, raw)
            reg = df["regime"].astype(str).str.lower().values
            active = fc != 0
            n_active += int(active.sum())
            situ = reg == "trending"
            expected_sign = -np.sign(raw)  # short as volume grows, long as it shrinks
            ok = active & situ & (~np.isnan(raw)) & (np.sign(fc) == expected_sign)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of excess 5-bar return on forecast, day-clustered"
    thr = "confirm if t >= 2 with supporting check passing; reject if t <= -2; fewer than 30 independent cases is not decidable"
    reading = ("Situation bars are the detector's 'trending' slot (its age components are not recorded and need 200+ bars "
               "of warm-up), on the side opposite to the sign of the raw log volume ratio; cases are grid bars 0,5,10,... "
               "of each window with nonzero forecast and a full 5-bar return inside the window; the coin's mean 5-bar "
               "return uses every grid bar of all its windows; the slope's t is OLS with intercept and CR1 standard "
               "errors clustered by UTC day; 'independent cases' is the number of distinct days the cases fall on, and "
               "the plan's 'fewer than 30' rule is applied as a minimum count (not observable).")

    if n_active == 0 or not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           "Fewer than 90% of active bars are in the detector's trending slot with a forecast sign "
                           "opposite to the volume change (short as volume grows, long as it shrinks)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    coin_rets = {}
    cases = []  # (coin, day, forecast, return)
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            days = _to_days(df["timestamp"].values)
            n = len(df)
            for t in range(0, n - H, H):
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H])) or close[t] == 0:
                    continue
                r = close[t + H] / close[t] - 1.0
                allr.append(r)
                if fc[t] != 0:
                    cases.append((coin, days[t], float(fc[t]), r))
        coin_rets[coin] = float(np.mean(allr)) if allr else np.nan

    rows = [(c, d, f, r - coin_rets[c]) for (c, d, f, r) in cases if np.isfinite(coin_rets.get(c, np.nan))]
    n_cases = len(rows)
    day_ids = sorted(set(r[1] for r in rows))
    n_days = len(day_ids)

    slope = None
    tstat = None
    supp_val = None
    supp_pass = None
    if n_cases > 0:
        f = np.array([r[2] for r in rows])
        y = np.array([r[3] for r in rows])
        g = np.array([r[1] for r in rows])
        supp_val = float(np.mean(f / 10.0 * y))
        supp_pass = bool(supp_val > 0)
        X = np.column_stack([np.ones(n_cases), f])
        if n_cases > 2 and np.var(f) > 0 and n_days > 1:
            XtX_inv = np.linalg.inv(X.T @ X)
            beta = XtX_inv @ (X.T @ y)
            u = y - X @ beta
            meat = np.zeros((2, 2))
            for gid in day_ids:
                m = g == gid
                s = X[m].T @ u[m]
                meat += np.outer(s, s)
            G = n_days
            c = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
            V = c * XtX_inv @ meat @ XtX_inv
            slope = float(beta[1])
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    counts = {"independent cases (days)": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 independent cases (distinct days), the plan's minimum."
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is at least 2 and the supporting check passes."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "day-clustered OLS slope t", "value": tstat} if tstat is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean of (forecast/10) x excess 5-bar return > 0",
            "value": supp_val,
            "passed": supp_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
