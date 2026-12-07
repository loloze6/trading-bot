import json
import ast
import numpy as np
import pandas as pd

HORIZON = 20
COMP_ID = "stretch_age"
MIN_CASES = 40
MIN_DAYS = 20
T_CONFIRM = 2.0
T_REJECT = -2.0
AGREE_MIN = 0.90


def _parse_obj(x):
    if isinstance(x, dict):
        return x
    if isinstance(x, str):
        s = x.strip()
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


def _raw_component(df):
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    vals = df["debug_info.components"].tolist()
    for i, v in enumerate(vals):
        d = _parse_obj(v)
        if not isinstance(d, dict):
            continue
        c = d.get(COMP_ID)
        c = _parse_obj(c) if not isinstance(c, dict) else c
        if isinstance(c, dict) and "last_history_value" in c:
            try:
                out[i] = float(c["last_history_value"])
            except Exception:
                pass
        elif ("%s.last_history_value" % COMP_ID) in d:
            try:
                out[i] = float(d["%s.last_history_value" % COMP_ID])
            except Exception:
                pass
    return out


def _cluster_ols(y, X, groups):
    """OLS with standard errors clustered by group (CR1). Returns beta, se."""
    y = np.asarray(y, float)
    X = np.asarray(X, float)
    n, k = X.shape
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        return None, None
    beta = XtX_inv @ (X.T @ y)
    e = y - X @ beta
    groups = np.asarray(groups)
    uniq = pd.unique(groups)
    G = len(uniq)
    meat = np.zeros((k, k))
    for g in uniq:
        m = groups == g
        s = X[m].T @ e[m]
        meat += np.outer(s, s)
    if G < 2 or n <= k:
        return beta, None
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    V = corr * XtX_inv @ meat @ XtX_inv
    se = np.sqrt(np.clip(np.diag(V), 0, None))
    return beta, se


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            # situation: the joint below-mean & agitated run is past the regime's hold (raw age >= 1), long side
            sit = np.isfinite(raw) & (raw > 0)
            n_agree += int((active & sit & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = None if agreement is None else bool(agreement >= AGREE_MIN)

    main_name = "clustered-by-day OLS slope of 20-day excess return on forecast (stretch age)"
    threshold = "confirm: t >= 2 with mean excess > 0 and age slope > 0 with depth; reject: t <= -2"
    reading = ("Situation bars are those whose raw stretch_age value is above 0 (the joint below-200-mean and "
               "agitated run past its 19-bar offset) with a positive forecast; regime bars are regime_trend == "
               "'falling' and regime_agitation == 'agitated'; cases are grid bars 0,20,40,... of each window with a "
               "full 20-bar return inside it; the coin's mean 20-day return is taken on the same grid over all its "
               "windows; 'cases on the same day pooled' is read as standard errors clustered by calendar day (CR1); "
               "the depth below the 200-day mean is computed only inside a window (windows are never joined), so a "
               "case without 200 prior closes in its window has no depth, and a check without enough cases is failed.")

    if passed is False:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Only %.1f%% of the bars with a non-zero forecast are long bars of the plan's falling, "
                           "agitated stretch (raw stretch age above 0), below the 90%% needed." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            ma200 = pd.Series(close).rolling(200, min_periods=200).mean().to_numpy()
            n = len(df)
            for i in range(0, n, HORIZON):
                j = i + HORIZON
                if j >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[j]) and close[i] > 0):
                    continue
                r = close[j] / close[i] - 1.0
                grid_rets.append(r)
                if tr[i] == "falling" and ag[i] == "agitated" and np.isfinite(fc[i]) and fc[i] > 0:
                    depth = np.nan
                    if np.isfinite(ma200[i]) and ma200[i] > 0:
                        depth = (ma200[i] - close[i]) / ma200[i] * 100.0
                    day = ts.iloc[i].strftime("%Y-%m-%d") if pd.notna(ts.iloc[i]) else "nat_%s_%s_%d" % (coin, w, i)
                    coin_cases.append({"coin": coin, "ret": r, "f": float(fc[i]), "depth": depth, "day": day})
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for c in coin_cases:
            c["excess"] = c["ret"] - mu
            case_rows.append(c)

    n_cases = len(case_rows)
    days = sorted(set(c["day"] for c in case_rows))
    n_days = len(days)
    counts = {"independent cases": n_cases, "distinct days": n_days}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": passed}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "age slope with depth below 200-day mean added", "value": None, "passed": None},
            "counts": counts,
            "decided_by": ("The plan needs at least 40 independent cases on at least 20 distinct days; the record "
                           "has %d cases on %d days." % (n_cases, n_days)),
            "reading": reading,
        }

    y = np.array([c["excess"] for c in case_rows], float)
    f = np.array([c["f"] for c in case_rows], float)
    g = np.array([c["day"] for c in case_rows])
    mean_excess = float(np.mean(y))

    slope = None
    t_main = None
    if np.std(f) > 0:
        beta, se = _cluster_ols(y, np.column_stack([np.ones_like(f), f]), g)
        if beta is not None:
            slope = float(beta[1])
            if se is not None and se[1] > 0:
                t_main = float(beta[1] / se[1])

    # supporting check
    dep = np.array([c["depth"] for c in case_rows], float)
    m = np.isfinite(dep)
    sup_slope = None
    if m.sum() >= 4 and np.std(f[m]) > 0 and np.std(dep[m]) > 0:
        Xs = np.column_stack([np.ones(m.sum()), f[m], dep[m]])
        try:
            bs = np.linalg.lstsq(Xs, y[m], rcond=None)[0]
            sup_slope = float(bs[1])
        except Exception:
            sup_slope = None
    sup_passed = bool(sup_slope is not None and sup_slope > 0)
    counts["cases with depth below 200-day mean"] = int(m.sum())

    if t_main is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or a degenerate regression), so neither rule is met."
    elif t_main <= T_REJECT:
        status = "rejected"
        decided = "Reject rule: the main slope's t is %.2f, -2 or less." % t_main
    elif t_main >= T_CONFIRM and mean_excess > 0:
        if sup_passed:
            status = "confirmed"
            decided = ("Confirm rule: the slope's t is %.2f (2 or more), the mean excess return is above 0, and the "
                       "age slope stays positive with depth added." % t_main)
        else:
            status = "inconclusive"
            decided = ("Inconclusive rule: the main measure meets the confirm rule (t %.2f, mean excess above 0) but "
                       "the supporting check fails (age slope with depth not positive or not computable)." % t_main)
    else:
        status = "inconclusive"
        if t_main >= T_CONFIRM:
            decided = "Inconclusive: t is %.2f but the mean excess return of the cases is not above 0, so the confirm rule is not met." % t_main
        else:
            decided = "Inconclusive rule: the main slope's t is %.2f, between -2 and 2." % t_main

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, clustered by day", "value": t_main} if t_main is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": "age slope with depth below 200-day mean added", "value": sup_slope,
                             "passed": sup_passed},
        "counts": dict(counts, **{"mean excess 20-day return": mean_excess}) if False else counts,
        "decided_by": decided,
        "reading": reading,
    }
