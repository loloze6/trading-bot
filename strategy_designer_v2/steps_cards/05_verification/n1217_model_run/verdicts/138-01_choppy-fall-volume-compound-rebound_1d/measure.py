import numpy as np
import pandas as pd


def _ols_cluster(y, X, groups):
    """OLS with standard errors where the cases of one day are summed together (cluster by day)."""
    y = np.asarray(y, dtype=float)
    X = np.asarray(X, dtype=float)
    n, k = X.shape
    if n <= k:
        return None, None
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
        return beta, None
    meat = np.zeros((k, k))
    df = pd.DataFrame(X * e[:, None])
    df["_g"] = g
    sums = df.groupby("_g").sum().values
    for s in sums:
        meat += np.outer(s, s)
    c = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    V = c * bread @ meat @ bread
    se = np.sqrt(np.clip(np.diag(V), 0, None))
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(se > 0, beta / se, np.nan)
    return beta, t


def _f(x):
    if x is None:
        return None
    try:
        x = float(x)
    except Exception:
        return None
    return None if not np.isfinite(x) else x


def measure(bars):
    H = 2
    RAW = "debug_info.components.heavy_fall.last_history_value"

    # ---------- 1. situation check: down day, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            ret = close / close.shift(1) - 1.0
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
            down = pd.Series(np.where(raw.notna(), raw < 0, ret < 0), index=d.index)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & down & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "slope of excess next-2-bar return on forecast (forecast>0, choppy, 2-bar grid)"
    main_thr = "confirm: slope t >= 2 (with product t >= 2); reject: slope t <= -2; t with same-day cases summed; >= 100 cases"
    sup_name = "product coefficient t in regression on fall, volume ratio and product"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _f(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are down days (raw component < 0) "
                           "with a positive (long) forecast, so the config does not do what the Fidelity says."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "The situation is a down day read from the raw component's sign (close-to-close return where it is not recorded), the expected side long; the regime is left out of this check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    coin_grid_returns = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            vol = pd.to_numeric(d["volume"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            ret1 = close / close.shift(1) - 1.0
            sd = ret1.rolling(20, min_periods=20).std()
            fall = -(ret1 / sd)
            vratio = vol / vol.rolling(20, min_periods=20).mean()
            fwd = close.shift(-H) / close - 1.0
            n = len(d)
            for p in range(0, n, H):
                if p + H >= n:
                    continue
                r = fwd.iloc[p]
                if not np.isfinite(r):
                    continue
                allr.append(r)
                rows.append({
                    "coin": coin,
                    "day": pd.Timestamp(d["timestamp"].iloc[p]).strftime("%Y-%m-%d"),
                    "ret": r,
                    "fc": fc.iloc[p],
                    "trend": d["regime_trend"].iloc[p],
                    "fall": fall.iloc[p],
                    "vratio": vratio.iloc[p],
                })
        coin_grid_returns[coin] = float(np.mean(allr)) if allr else np.nan

    cases = pd.DataFrame(rows)
    if len(cases):
        cases["excess"] = cases["ret"] - cases["coin"].map(coin_grid_returns)
        sample = cases[(cases["fc"] > 0) & (cases["trend"] == "choppy") & cases["excess"].notna()].copy()
    else:
        sample = pd.DataFrame(columns=["coin", "day", "ret", "fc", "trend", "fall", "vratio", "excess"])

    n_cases = int(len(sample))
    n_days = int(sample["day"].nunique()) if n_cases else 0

    slope, slope_t = None, None
    if n_cases >= 3:
        X = np.column_stack([np.ones(n_cases), sample["fc"].values.astype(float)])
        b, t = _ols_cluster(sample["excess"].values, X, sample["day"].values)
        if b is not None:
            slope = _f(b[1])
            slope_t = _f(t[1]) if t is not None else None

    sup = sample.dropna(subset=["fall", "vratio"])
    sup = sup[np.isfinite(sup["fall"]) & np.isfinite(sup["vratio"])]
    n_sup = int(len(sup))
    prod_coef, prod_t = None, None
    if n_sup >= 5:
        Xs = np.column_stack([np.ones(n_sup), sup["fall"].values, sup["vratio"].values,
                              (sup["fall"] * sup["vratio"]).values])
        b2, t2 = _ols_cluster(sup["excess"].values, Xs, sup["day"].values)
        if b2 is not None:
            prod_coef = _f(b2[3])
            prod_t = _f(t2[3]) if t2 is not None else None
    sup_passed = None if prod_t is None else bool(prod_t >= 2)

    if n_cases < 100:
        status = "not observable"
        decided = f"The plan's minimum of 100 cases is not reached ({n_cases} cases)."
    elif (slope_t is not None and slope_t <= -2) or (prod_t is not None and prod_t <= -2):
        status = "rejected"
        decided = "Reject rule: main-measure slope t <= -2 or product-coefficient t <= -2, with at least 100 cases."
    elif slope_t is not None and slope_t >= 2 and prod_t is not None and prod_t >= 2:
        status = "confirmed"
        decided = "Confirm rule: main-measure slope t >= 2 and product-coefficient t >= 2, with at least 100 cases."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: at least 100 cases but neither the confirm nor the reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": _f(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if slope_t is None else {"name": "OLS slope t, same-day cases summed (day-clustered)", "value": slope_t},
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": prod_t, "passed": sup_passed},
        "counts": {"cases": n_cases, "days": n_days, "supporting regression cases": n_sup},
        "decided_by": decided,
        "reading": ("Cases are grid bars (positions 0, 2, 4, ... per window) with forecast > 0 and regime_trend 'choppy', "
                    "excess = 2-bar return minus the coin's mean grid 2-bar return over all its windows, both t's use "
                    "day-clustered (CR1) errors, the fall is -return / std of the 20 daily returns ending on the bar and the "
                    "volume ratio is volume / its 20-bar mean ending on the bar (recomputed inside each window, rows without "
                    "20 bars left out), and the 100-case minimum is applied to the main sample's cases."),
    }
