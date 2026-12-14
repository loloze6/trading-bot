import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "scaled_fall"

    def _ts(s):
        if np.issubdtype(s.dtype, np.number):
            v = s.astype(float)
            med = np.nanmedian(v.values) if len(v) else 0.0
            if med > 1e14:
                unit = "us"
            elif med > 1e11:
                unit = "ms"
            else:
                unit = "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def _raw(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").values
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for k, v in enumerate(df["debug_info.components"].values):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[k] = float(x) if x is not None else np.nan
                    except Exception:
                        pass
        return out

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            raw = _raw(df)
            prev = np.concatenate([[np.nan], close[:-1]])
            with np.errstate(invalid="ignore", divide="ignore"):
                ret1 = close / prev - 1.0
            fall = np.where(np.isfinite(ret1), ret1 < 0,
                            np.where(np.isfinite(raw), raw > 0, False))
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & fall & (fc < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "t of the clustered OLS slope of 5-bar excess return on forecast"
    thr = "confirm: t >= 2 with supporting check passing; reject: t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are one-day-fall bars with a "
                           "negative (short) forecast, as the Fidelity's situation and side require"
                           if n_active > 0 else "The record has no bar with a non-zero forecast to check against the plan's situation."),
            "reading": "A situation bar is a bar whose close is below the previous close of the same window (the raw scaled_fall > 0 on a window's first bar); regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_all = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            days = _ts(df["timestamp"]).dt.floor("D").values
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
                coin_all.append(r)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(fc[i]) and fc[i] <= 0:
                    coin_rows.append((r, float(fc[i]), days[i]))
        if len(coin_all) == 0:
            continue
        drift = float(np.mean(coin_all))
        for r, f, d in coin_rows:
            rows.append((r - drift, f, d))

    if rows:
        y = np.array([x[0] for x in rows], dtype=float)
        x = np.array([x[1] for x in rows], dtype=float)
        dd = pd.Series([x_[2] for x_ in rows])
    else:
        y = np.array([]); x = np.array([]); dd = pd.Series([], dtype=object)

    neg = x < 0
    n_neg = int(neg.sum())
    n_days_neg = int(dd[neg].nunique()) if n_neg > 0 else 0

    # clustered OLS slope
    slope = None
    tval = None
    N = len(y)
    if N >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(N), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        codes, _ = pd.factorize(dd)
        G = int(codes.max()) + 1
        if G >= 2:
            meat = np.zeros((2, 2))
            for g in range(G):
                m = codes == g
                s = X[m].T @ e[m]
                meat += np.outer(s, s)
            K = 2
            corr = (G / (G - 1.0)) * ((N - 1.0) / max(N - K, 1))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(slope / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    big = x <= -10
    n_big = int(big.sum())
    sup_val = float(np.mean(-y[big])) if n_big > 0 else None
    sup_pass = bool(sup_val > 0) if sup_val is not None else False

    counts = {
        "grid cases with forecast < 0": n_neg,
        "distinct days among them": n_days_neg,
        "grid cases with forecast <= 0 (regression sample)": int(N),
        "grid cases with forecast <= -10": n_big,
    }

    if n_neg < 30 or n_days_neg < 20:
        status = "not observable"
        decided = ("Minimum not reached: %d grid cases with forecast < 0 (need 30) on %d distinct days (need 20)."
                   % (n_neg, n_days_neg))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting check passes (confirm rule)."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger scaled falls are followed by excess rises (reject rule)."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "day-clustered OLS t of the slope", "value": tval} if tval is not None else None,
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean short-direction excess 5-bar return on grid bars with forecast <= -10",
            "value": sup_val,
            "passed": sup_pass if sup_val is not None else None,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Grid bars are positions 0,5,10,... of each window with a full 5-bar forward return; in-regime means "
                    "regime_trend 'rising' and regime_agitation 'calm'; the drift is the coin's mean 5-bar return over all its "
                    "windows' grid bars; the slope's t uses a day-clustered sandwich error with the usual G/(G-1)*(N-1)/(N-K) "
                    "correction; a supporting check with no case counts as failed."),
    }
