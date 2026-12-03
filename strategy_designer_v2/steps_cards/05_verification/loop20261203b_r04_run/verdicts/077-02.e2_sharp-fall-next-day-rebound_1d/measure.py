import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "scaled_fall"

    def _comp_values(df, key):
        # Read debug_info.components.<COMP>.<key>, flattened or nested.
        flat = f"debug_info.components.{COMP}.{key}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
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
                    if isinstance(c, dict) and c.get(key) is not None:
                        try:
                            out[i] = float(c.get(key))
                        except Exception:
                            pass
        return pd.Series(out, index=df.index)

    # ---------- per-coin mean daily return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            d = df.sort_values("timestamp") if "timestamp" in df.columns else df
            c = pd.to_numeric(d["close"], errors="coerce").values
            if len(c) > 1:
                r = c[1:] / c[:-1] - 1.0
                rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---------- situation check and case collection ----------
    n_active = 0
    n_agree = 0
    xs, ys, days = [], [], []

    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.sort_values("timestamp").reset_index(drop=True) if "timestamp" in df.columns else df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            raw = _comp_values(d, "last_history_value").values
            post = _comp_values(d, "post_pipeline_value").values

            # raw fall: from recorded raw value, else recomputed 1-bar return from prices
            prev = np.concatenate([[np.nan], close[:-1]])
            ret1 = close / prev - 1.0
            sig = np.where(np.isfinite(raw), raw, ret1)
            fall = np.isfinite(sig) & (sig < 0)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & fall & (fc > 0)).sum())

            # cases
            nxt = np.concatenate([close[1:], [np.nan]])
            fwd = nxt / close - 1.0
            trend = d["regime_trend"].astype(str).values if "regime_trend" in d.columns else np.array([""] * len(d))
            agit = d["regime_agitation"].astype(str).values if "regime_agitation" in d.columns else np.array([""] * len(d))
            in_reg = (trend == "falling") & (agit == "agitated")
            ts = pd.to_datetime(d["timestamp"], utc=True)
            dayk = ts.dt.floor("D").astype("int64").values
            mu = coin_mean.get(coin, np.nan)
            sel = in_reg & (fc > 0) & np.isfinite(fwd) & np.isfinite(post) & np.isfinite(mu)
            for i in np.where(sel)[0]:
                xs.append(float(post[i]))
                ys.append(float(fwd[i] - mu))
                days.append(int(dayk[i]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation = bars whose raw scaled_fall value (or, where not recorded, the 1-bar close return) is below 0, "
               "side long; cases need a next bar in the same window and a recorded post_pipeline_value; the slope's t uses "
               "an OLS with intercept and day-clustered (cases of the same UTC day together) sandwich standard errors with "
               "the usual G/(G-1)*(N-1)/(N-K) correction; the plan's minimum counts (100 cases, 60 days) are applied as "
               "'not observable'.")

    thr = "slope t >= 2 confirms (with mean excess > 0), t <= -2 rejects, otherwise inconclusive"
    mm_name = "day-clustered t of slope of next-bar excess return on forecast"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are down days with a positive (long) "
                           "forecast" if n_active > 0 else "No bar has a non-zero forecast, so the config never takes the "
                           "plan's long side on down days"),
            "reading": reading,
        }

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    g = np.array(days)
    n = len(x)
    n_days = int(len(np.unique(g))) if n else 0
    counts = {"cases": int(n), "distinct days": n_days}

    slope = None
    tval = None
    mean_ex = float(np.mean(y)) if n else None
    if n >= 3 and np.var(x) > 0 and n_days >= 2:
        X = np.column_stack([np.ones(n), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        k = X.shape[1]
        meat = np.zeros((k, k))
        df_ = pd.DataFrame({"g": g, "u0": X[:, 0] * e, "u1": X[:, 1] * e})
        sums = df_.groupby("g")[["u0", "u1"]].sum().values
        for s in sums:
            meat += np.outer(s, s)
        G = sums.shape[0]
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    sup_pass = (mean_ex > 0) if mean_ex is not None else None
    supporting = {"name": "mean next-bar excess return of cases > 0", "value": mean_ex,
                  "passed": None if sup_pass is None else bool(sup_pass)}
    main = {"name": mm_name, "value": slope,
            "statistic": {"name": "day-clustered slope t", "value": tval} if tval is not None else None,
            "threshold": thr}

    if n < 100 or n_days < 60:
        status = "not observable"
        decided = (f"Minimum count not reached: {n} cases (need 100) on {n_days} distinct days (need 60).")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so neither rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return of the cases is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
