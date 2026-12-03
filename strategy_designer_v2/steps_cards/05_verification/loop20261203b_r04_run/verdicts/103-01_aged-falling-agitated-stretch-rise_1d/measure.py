import json
import ast

import numpy as np
import pandas as pd


COMP_ID = "stretch_age"
H = 5
MIN_CASES = 40
MIN_DAYS = 20


def _parse_components(v):
    if isinstance(v, dict):
        return v
    if isinstance(v, str):
        s = v.strip()
        if not s:
            return None
        try:
            return json.loads(s)
        except Exception:
            try:
                return ast.literal_eval(s)
            except Exception:
                return None
    return None


def _comp_values(df, field):
    """Return a float Series of debug_info.components.<COMP_ID>.<field> (NaN where missing)."""
    flat = "debug_info.components.%s.%s" % (COMP_ID, field)
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float)
    out = pd.Series(np.nan, index=df.index, dtype=float)
    if "debug_info.components" in df.columns:
        vals = []
        for v in df["debug_info.components"].values:
            d = _parse_components(v)
            x = np.nan
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, dict) and field in c:
                    try:
                        x = float(c[field]) if c[field] is not None else np.nan
                    except Exception:
                        x = np.nan
                elif ("%s.%s" % (COMP_ID, field)) in d:
                    try:
                        x = float(d["%s.%s" % (COMP_ID, field)])
                    except Exception:
                        x = np.nan
            vals.append(x)
        out = pd.Series(vals, index=df.index, dtype=float)
    return out


def _to_time(s):
    if pd.api.types.is_numeric_dtype(s):
        m = np.nanmax(np.abs(s.values.astype(float))) if len(s) else 0
        unit = "ms" if m > 1e11 else "s"
        return pd.to_datetime(s, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def _cluster_slope_t(x, y, groups):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    n = len(x)
    if n < 3 or np.nanstd(x) == 0:
        return None, None
    X = np.column_stack([np.ones(n), x])
    XtX = X.T @ X
    try:
        bread = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        return None, None
    beta = bread @ (X.T @ y)
    e = y - X @ beta
    g = pd.Series(groups).astype(str).values
    uniq = pd.unique(g)
    G = len(uniq)
    if G < 2:
        return float(beta[1]), None
    meat = np.zeros((2, 2))
    for u in uniq:
        m = g == u
        s = X[m].T @ e[m]
        meat += np.outer(s, s)
    k = 2
    c = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if n > k else 1.0
    V = c * bread @ meat @ bread
    se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
    if not np.isfinite(se) or se == 0:
        return float(beta[1]), None
    return float(beta[1]), float(beta[1] / se)


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _comp_values(df, "last_history_value")
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: stretch age (shorter run) >= 20 days, i.e. raw (age - 19) >= 1; side: long
            situ = raw.notna() & (raw >= 1)
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "day-clustered t of slope of 5-bar excess return (vs holding) on post_pipeline_value"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; min 40 grid cases on 20 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("fewer than 90% of active bars (forecast != 0) are long bars of a falling, agitated "
                           "stretch at least 20 days old (raw stretch_age >= 1)" if n_active > 0
                           else "the record has no active bar, so the forecast never takes the plan's situation"),
            "reading": "situation read as raw stretch_age (age minus 19) >= 1 with a positive forecast; a bar "
                       "where the raw value is not recorded counts as outside the situation.",
        }

    # ---------- 2. criterion ----------
    rows = []
    used_forecast_fallback = False
    for coin, wins in bars.items():
        grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            n = len(df)
            ts = _to_time(df["timestamp"])
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            ppv = _comp_values(df, "post_pipeline_value").values
            col_flat = "debug_info.components.%s.post_pipeline_value" % COMP_ID
            has_ppv_any = np.isfinite(ppv).any()
            tr = df["regime_trend"].astype(str).str.lower().values
            ag = df["regime_agitation"].astype(str).str.lower().values
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if not (np.isfinite(fc[i]) and fc[i] != 0):
                    continue
                if not (tr[i] == "falling" and ag[i] == "agitated"):
                    continue
                x = ppv[i]
                if not np.isfinite(x):
                    if not has_ppv_any and col_flat not in df.columns:
                        x = fc[i]
                        used_forecast_fallback = True
                    else:
                        continue
                coin_rows.append((coin, ts.iloc[i].floor("D"), x, r))
        if grid_rets and coin_rows:
            mu = float(np.mean(grid_rets))
            for (cn, day, x, r) in coin_rows:
                rows.append((cn, day, x, r - mu))

    n_cases = len(rows)
    days = sorted(set(str(r[1]) for r in rows))
    n_days = len(days)
    counts = {"grid cases": n_cases, "distinct days": n_days}

    reading = ("Grid = positions 0,5,10,... of each window with a full 5-bar forward return inside the window; "
               "holding = coin's mean 5-bar return over all grid bars of all its windows; regime = regime_trend "
               "'falling' and regime_agitation 'agitated'; slope from OLS with intercept, t with standard errors "
               "clustered by UTC day (small-sample corrected)"
               + ("; post_pipeline_value was not recorded so the forecast (single component, weight 1) stands in for it."
                  if used_forecast_fallback else "."))

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "the plan's minimum of 40 grid cases on at least 20 distinct days is not reached "
                          "(%d cases, %d days)." % (n_cases, n_days),
            "reading": reading,
        }

    x = np.array([r[2] for r in rows], float)
    y = np.array([r[3] for r in rows], float)
    g = [str(r[1]) for r in rows]
    slope, t = _cluster_slope_t(x, y, g)

    if slope is not None and t is not None and slope > 0 and t >= 2:
        status = "confirmed"
        decided = "Confirm rule met: the slope is positive with t >= 2 on at least 40 grid cases over at least 20 days."
    elif slope is not None and t is not None and slope < 0 and t <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope is negative with t <= -2 on at least 40 grid cases over at least 20 days."
    else:
        status = "inconclusive"
        if t is None:
            decided = "Inconclusive: the slope's t could not be computed (no spread in the forecast or one day only)."
        else:
            decided = "Inconclusive rule met: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "day-clustered OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
