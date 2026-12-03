import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    MIN_CELLS = 100
    CID = "range3"

    def _comp(df, cid, field):
        col = f"debug_info.components.{cid}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, cell in enumerate(df["debug_info.components"].tolist()):
                d = cell
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(cid)
                    if isinstance(c, str):
                        try:
                            c = json.loads(c)
                        except Exception:
                            c = None
                    if isinstance(c, dict):
                        v = c.get(field)
                        try:
                            out[i] = float(v)
                        except Exception:
                            pass
        return pd.Series(out)

    def _range_in_std(df, period, vol_period=20):
        h = pd.to_numeric(df["high"], errors="coerce").reset_index(drop=True)
        l = pd.to_numeric(df["low"], errors="coerce").reset_index(drop=True)
        c = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
        rng = (h.rolling(period, min_periods=period).max()
               - l.rolling(period, min_periods=period).min()) / c
        sd = c.pct_change().rolling(vol_period, min_periods=vol_period).std()
        out = rng / sd
        return out.replace([np.inf, -np.inf], np.nan)

    def _cluster_ols(y, X, groups):
        y = np.asarray(y, float)
        X = np.asarray(X, float)
        n, k = X.shape
        if n <= k:
            return None, None
        XtX_inv = np.linalg.pinv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        g = pd.Series(groups).astype(str).values
        ug = np.unique(g)
        G = len(ug)
        if G < 2:
            return beta, None
        meat = np.zeros((k, k))
        for u in ug:
            m = g == u
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
        V = corr * XtX_inv @ meat @ XtX_inv
        se = np.sqrt(np.clip(np.diag(V), 0, None))
        t = np.where(se > 0, beta / np.where(se > 0, se, 1), np.nan)
        return beta, t

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _comp(df, CID, "last_history_value")
            recomputed = _range_in_std(df, 3, 20)
            raw = raw.where(raw.notna(), recomputed)
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            agree = active & (f > 0) & raw.notna() & (raw > 0)
            n_agree += int(agree.sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "clustered t of the slope of 10-day excess return on forecast",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 confirms (with supporting check), t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"grid cells in the regime": 0, "days": 0},
            "decided_by": "The forecast is never non-zero, so no grid cell in the regime exists (at least 100 needed).",
            "reading": "none",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are long bars with a positive 3-day range in "
                           "return std, the plan's situation on its long side."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        all_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            r1 = _range_in_std(df, 1, 20).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                ret = c[i + H] / c[i] - 1.0
                all_rets.append(ret)
                if rt[i] == "rising" and ra[i] == "agitated" and np.isfinite(f[i]) and f[i] > 0:
                    day = ts.iloc[i].strftime("%Y-%m-%d") if pd.notna(ts.iloc[i]) else f"{coin}_{w}_{i}"
                    coin_rows.append({"coin": coin, "ret": ret, "f": float(f[i]),
                                      "r1": float(r1[i]) if np.isfinite(r1[i]) else np.nan,
                                      "day": day})
        if all_rets and coin_rows:
            drift = float(np.mean(all_rets))
            for r in coin_rows:
                r["ex"] = r["ret"] - drift
                rows.append(r)

    cells = pd.DataFrame(rows, columns=["coin", "ret", "f", "r1", "day", "ex"])
    n_cells = int(len(cells))
    n_days = int(cells["day"].nunique()) if n_cells else 0

    name = "t of the slope of 10-day excess return (minus coin drift) on forecast, cells of a day clustered"
    thr = "confirm: t >= 2 with supporting check passing; reject: t <= -2; between: inconclusive; at least 100 cells"
    reading = ("The regression has an intercept and day-clustered (sandwich) standard errors; the 3-day range term "
               "is the forecast itself; the drift is the coin's mean 10-day return over the 0,10,20,... grid of all "
               "its windows; the 1-day range uses std (ddof 1) of the last 20 close-to-close returns within the window; "
               "the plan's 'fewer than 100 cells' rule is reported as not observable.")

    if n_cells < MIN_CELLS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"grid cells in the regime": n_cells, "days": n_days},
            "decided_by": f"Only {n_cells} grid cells in the regime, fewer than the 100 the plan requires.",
            "reading": reading,
        }

    X = np.column_stack([np.ones(n_cells), cells["f"].values])
    beta, t = _cluster_ols(cells["ex"].values, X, cells["day"].values)
    slope = float(beta[1]) if beta is not None else None
    t_slope = float(t[1]) if (t is not None and np.isfinite(t[1])) else None

    sub = cells.dropna(subset=["r1"])
    sup_val, sup_pass = None, None
    if len(sub) > 3:
        X2 = np.column_stack([np.ones(len(sub)), sub["f"].values, sub["r1"].values])
        b2, t2 = _cluster_ols(sub["ex"].values, X2, sub["day"].values)
        if b2 is not None and t2 is not None and np.isfinite(t2[1]):
            sup_val = float(t2[1])
            sup_pass = bool(b2[1] > 0 and t2[1] >= 1)
        else:
            sup_pass = False
    else:
        sup_pass = False

    if t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (too few day clusters), which meets no confirm or reject rule."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is >= 2 and the 3-day range term stays positive with t >= 1 once the 1-day range is added."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is <= -2, the plan's reject rule."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, the plan's inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": name, "value": t_slope,
                         "statistic": {"name": "day-clustered OLS t of slope", "value": t_slope},
                         "threshold": thr},
        "supporting_check": {"name": "t of 3-day range (forecast) slope with 1-day range added; passes if slope > 0 and t >= 1",
                             "value": sup_val, "passed": sup_pass},
        "counts": {"grid cells in the regime": n_cells, "days": n_days,
                   "cells in supporting regression": int(len(sub))},
        "decided_by": decided,
        "reading": reading,
    }
