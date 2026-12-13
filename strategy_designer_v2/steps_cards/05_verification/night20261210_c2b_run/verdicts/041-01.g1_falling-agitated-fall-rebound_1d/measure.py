import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"

    def _parse(v):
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

    def _raw_series(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse(v)
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and c.get("last_history_value") is not None:
                        try:
                            out[i] = float(c["last_history_value"])
                        except Exception:
                            pass
        return out

    # The coin's mean daily return over all windows, with returns kept inside each window.
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            if len(c) > 1:
                r = c[1:] / c[:-1] - 1.0
                rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        drift[coin] = float(np.mean(allr)) if len(allr) else np.nan

    n_active = 0
    n_agree = 0
    xs, ys, days = [], [], []
    sup_vals = []

    for coin, wins in bars.items():
        d0 = drift[coin]
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            pos = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_series(df)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce").dt.floor("D")

            prev = np.full(n, np.nan)
            prev[1:] = close[:-1]
            price_fall = close < prev  # NaN comparisons give False
            price_known = np.isfinite(prev) & np.isfinite(close)

            # Situation check: active bars must be one-day falls, on the long side.
            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                if np.isfinite(raw[i]):
                    sit = raw[i] > 0
                elif price_known[i]:
                    sit = bool(price_fall[i])
                else:
                    sit = False
                if sit and f > 0:
                    n_agree += 1

            nxt = np.full(n, np.nan)
            nxt[:-1] = close[1:] / close[:-1] - 1.0
            ex = nxt - d0

            rt = df["regime_trend"].astype(str).str.lower().to_numpy()
            ra = df["regime_agitation"].astype(str).str.lower().to_numpy()
            inreg = (rt == "falling") & (ra == "agitated")

            for i in range(n):
                if not inreg[i] or not np.isfinite(ex[i]):
                    continue
                if np.isfinite(fc[i]) and fc[i] > 0 and not pd.isna(ts.iloc[i]):
                    xs.append(fc[i])
                    ys.append(ex[i])
                    days.append(ts.iloc[i])
                if np.isfinite(pos[i]) and pos[i] != 0:
                    sup_vals.append(pos[i] * ex[i])

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("The situation is the component's raw value > 0 (a price fall where it is not recorded), long side; "
               "cases are in-regime bars (regime_trend 'falling' and regime_agitation 'agitated') with forecast > 0 "
               "and a next close in the same window; the slope's t uses OLS with day-clustered standard errors "
               "(CR1 small-sample correction); the supporting check uses bars with a nonzero post-rebalance "
               "allocation; drift is the mean of all within-window daily returns of the coin; the plan's minimum "
               "counts, when not reached, give 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are one-day falls with a positive "
                           "(long) forecast, as the plan's situation and side require."),
            "reading": reading,
        }

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    N = len(x)
    day_keys = pd.Series(days).astype(str).to_numpy() if N else np.array([])
    G = len(np.unique(day_keys)) if N else 0

    slope = None
    tval = None
    if N >= 3 and G >= 2 and np.var(x) > 0:
        X = np.column_stack([np.ones(N), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        meat = np.zeros((2, 2))
        dfk = pd.DataFrame({"g": day_keys, "s0": u, "s1": u * x})
        sums = dfk.groupby("g")[["s0", "s1"]].sum().to_numpy()
        for s in sums:
            meat += np.outer(s, s)
        K = 2
        corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if N > K else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    sup = float(np.mean(sup_vals)) if len(sup_vals) else None
    sup_pass = None if sup is None else bool(sup > 0)

    main = {
        "name": "slope of next-day excess return on forecast (in-regime, forecast > 0)",
        "value": slope,
        "statistic": None if tval is None else {"name": "slope t, day-clustered SE", "value": tval},
        "threshold": "confirm: slope > 0 with t >= 2 and supporting check > 0; reject: slope < 0 with t <= -2",
    }
    support = {
        "name": "mean of position x (next-day return - coin drift), in-regime bars with a position",
        "value": sup,
        "passed": sup_pass,
    }
    counts = {"cases with forecast > 0": int(N), "distinct days": int(G)}
    sc = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if N < 50 or G < 30:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": main,
            "supporting_check": support,
            "counts": counts,
            "decided_by": ("The plan's minimum of 50 cases with forecast > 0 over at least 30 distinct days is "
                           "not reached (%d cases, %d days)." % (N, G)),
            "reading": reading,
        }

    if tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the supporting check is above 0."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope t is >= 2 but the supporting check is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
