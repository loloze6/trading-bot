import json
import numpy as np
import pandas as pd
from scipy import stats  # noqa: F401  (kept for completeness; t is read against the plan's fixed thresholds)


def measure(bars):
    H = 5
    COMP = "below_age"
    T_CONF = 2.0
    T_REJ = -2.0
    MIN_CASES = 30
    MIN_DAYS = 20

    # ---------- helpers ----------
    def _cell_get(cell, cid, field):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        if isinstance(cell, str):
            try:
                cell = json.loads(cell)
            except Exception:
                return np.nan
        if not isinstance(cell, dict):
            return np.nan
        c = cell.get(cid)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get(field)
        try:
            return float(v)
        except Exception:
            return np.nan

    def comp_series(df, cid, field):
        flat = "debug_info.components.%s.%s" % (cid, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        if "debug_info.components" in df.columns:
            return pd.Series([_cell_get(x, cid, field) for x in df["debug_info.components"]], dtype=float)
        return pd.Series(np.nan, index=range(len(df)), dtype=float)

    def cluster_ols(y, X, groups):
        y = np.asarray(y, float)
        X = np.asarray(X, float)
        n, k = X.shape
        uniq = pd.unique(groups)
        G = len(uniq)
        if n <= k or G < 2:
            return None, None
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) < k:
            return None, None
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((k, k))
        gser = pd.Series(np.arange(n)).groupby(pd.Series(groups).values)
        for _, idx in gser:
            ii = idx.values
            s = X[ii].T @ u[ii]
            meat += np.outer(s, s)
        c = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
        V = c * XtX_inv @ meat @ XtX_inv
        se = np.sqrt(np.diag(V))
        t = np.where(se > 0, beta / se, np.nan)
        return beta, t

    # ---------- prepare ----------
    frames = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True).copy()
            d["_ts"] = pd.to_datetime(d["timestamp"], utc=True)
            d["_close"] = pd.to_numeric(d["close"], errors="coerce")
            d["_fc"] = pd.to_numeric(d["forecast"], errors="coerce")
            d["_raw"] = comp_series(d, COMP, "last_history_value").values
            d["_trend"] = d["regime_trend"].astype(str).str.lower() if "regime_trend" in d.columns else ""
            d["_agit"] = d["regime_agitation"].astype(str).str.lower() if "regime_agitation" in d.columns else ""
            frames[(coin, w)] = d

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for d in frames.values():
        act = d["_fc"].notna() & (d["_fc"] != 0)
        n_active += int(act.sum())
        situ = d["_raw"] < 0          # close below its 200-day SMA for n>=1 days (raw = -n)
        side = d["_fc"] > 0           # long expected
        n_agree += int((act & situ & side).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "forecast slope of 5-day return minus coin drift, regime bars with forecast > 0, t clustered by day"
    thr = "confirm t >= 2 (with supporting check), reject t <= -2, else inconclusive"
    reading = ("Situation bars are those with below_age raw value < 0 and forecast > 0; the regime filter uses "
               "regime_trend == 'falling' and regime_agitation == 'agitated'; the 200-day SMA for depth is computed "
               "on each coin's closes joined only across time-contiguous windows (no hole over one missing day), "
               "rows without 200 closes left out; OLS with intercept, CR1 day-clustered t.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"grid cases in the regime": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of active bars are long bars where the close is below its 200-day SMA "
                           "(below_age raw < 0): the config's forecast does not follow the Fidelity's situation/side."),
            "reading": reading,
        }

    # ---------- depth: % distance below 200-day SMA ----------
    depth_map = {}
    by_coin = {}
    for (coin, w), d in frames.items():
        by_coin.setdefault(coin, []).append((w, d))
    for coin, lst in by_coin.items():
        parts = []
        for w, d in lst:
            p = pd.DataFrame({"ts": d["_ts"], "close": d["_close"], "w": w, "i": np.arange(len(d))})
            parts.append(p)
        allp = pd.concat(parts, ignore_index=True).sort_values(["ts", "w"]).reset_index(drop=True)
        uniq = allp.drop_duplicates("ts", keep="first").reset_index(drop=True)
        gap = uniq["ts"].diff().dt.total_seconds() / 86400.0
        seg = (gap.isna() | (gap > 2.0)).cumsum()
        sma = uniq.groupby(seg)["close"].transform(lambda s: s.rolling(200, min_periods=200).mean())
        dep = (sma - uniq["close"]) / sma * 100.0
        dmap = dict(zip(uniq["ts"], dep))
        for w, d in lst:
            depth_map[(coin, w)] = np.array([dmap.get(t, np.nan) for t in d["_ts"]], dtype=float)

    # ---------- grid, drift, cases ----------
    rows = []
    drift = {}
    for coin, lst in by_coin.items():
        rets = []
        for w, d in lst:
            c = d["_close"].values
            for p in range(0, len(d), H):
                if p + H < len(d) and np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    for (coin, w), d in frames.items():
        c = d["_close"].values
        dep = depth_map[(coin, w)]
        for p in range(0, len(d), H):
            if p + H >= len(d):
                continue
            if not (np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0):
                continue
            fc = d["_fc"].iat[p]
            if not (np.isfinite(fc) and fc > 0):
                continue
            if not (d["_trend"].iat[p] == "falling" and d["_agit"].iat[p] == "agitated"):
                continue
            if not np.isfinite(drift[coin]):
                continue
            r = c[p + H] / c[p] - 1.0
            rows.append({"y": r - drift[coin], "f": float(fc), "depth": dep[p],
                         "day": d["_ts"].iat[p].normalize()})

    cases = pd.DataFrame(rows, columns=["y", "f", "depth", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases in the regime": n_cases, "distinct days": n_days}

    slope = None
    tval = None
    if n_cases >= 3:
        X = np.column_stack([np.ones(n_cases), cases["f"].values])
        b, t = cluster_ols(cases["y"].values, X, cases["day"].values)
        if b is not None and np.isfinite(t[1]):
            slope, tval = float(b[1]), float(t[1])

    sup_val = None
    sup_pass = None
    cd = cases.dropna(subset=["depth"])
    if len(cd) >= 4:
        X2 = np.column_stack([np.ones(len(cd)), cd["f"].values, cd["depth"].values])
        b2, t2 = cluster_ols(cd["y"].values, X2, cd["day"].values)
        if b2 is not None:
            sup_val = float(b2[1])
            sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t, clustered by day", "value": tval} if tval is not None else None),
            "threshold": thr}
    support = {"name": "forecast slope with % depth below 200-day SMA as second regressor", "value": sup_val,
               "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("Minimum not reached: %d grid cases in the regime (need 30) on %d distinct days (need 20)."
                   % (n_cases, n_days))
    elif tval is None:
        status = "inconclusive"
        decided = "The forecast slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= T_CONF:
        if sup_pass is True:
            status = "confirmed"
            decided = "Confirm rule: forecast slope t >= 2 and the slope stays positive with depth controlled."
        else:
            status = "inconclusive"
            decided = ("Inconclusive rule: t >= 2 but the forecast slope is non-positive (or not computable) "
                       "once depth is controlled.")
    elif tval <= T_REJ:
        status = "rejected"
        decided = "Reject rule: forecast slope t <= -2, rises after older stretches are smaller than after younger ones."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the forecast slope t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
