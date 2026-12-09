import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    PERIOD = 28
    RAW = "debug_info.components.smooth_fall.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(d), np.nan)
            for i in range(len(d)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                r = raw[i]
                if not np.isfinite(r) and i >= PERIOD:
                    # Recompute the raw value from prices inside the window.
                    seg = close[i - PERIOD:i + 1]
                    if np.all(np.isfinite(seg)) and seg[0] > 0:
                        ret = seg[-1] / seg[0] - 1.0
                        denom = np.sum(np.abs(np.diff(seg)))
                        er = abs(seg[-1] - seg[0]) / denom if denom > 0 else 0.0
                        r = ret * er
                if np.isfinite(r) and r < 0 and f < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else agreement >= 0.90

    main_name = "slope of 14-bar excess return on forecast (forecast < 0 grid cases)"
    thr_text = "confirm: slope > 0 with day-clustered t >= 2 and supporting check passes; reject: slope < 0 with t <= -2"
    sup_name = "mean position-signed 14-bar excess return on grid cases with forecast <= -10"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_text},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on the short side": int(n_agree)},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are short bars after a net 28-day fall "
                          "(negative raw efficiency-weighted return), so the forecast does not trade the plan's situation and side.",
            "reading": "The situation is read as a negative raw component value (a net 28-day fall), recomputed from "
                       "in-window closes where the raw value is missing, with a short (negative) forecast.",
        }

    # ---------- 2. Grid cases ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            for i in range(0, len(d), H):
                if i + H >= len(d):
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                t = ts.iloc[i]
                day = t.strftime("%Y-%m-%d") if pd.notna(t) else None
                rows.append((coin, w, i, day, fc[i], c1 / c0 - 1.0))
    g = pd.DataFrame(rows, columns=["coin", "window", "pos", "day", "forecast", "fwd"])

    if len(g):
        hold = g.groupby("coin")["fwd"].mean()
        g["excess"] = g["fwd"] - g["coin"].map(hold)
    else:
        g["excess"] = []

    neg = g[(g["forecast"] < 0) & np.isfinite(g["forecast"]) & np.isfinite(g["excess"]) & g["day"].notna()].copy()
    big = neg[neg["forecast"] <= -10]
    n_neg = int(len(neg))
    n_big = int(len(big))
    n_days = int(neg["day"].nunique()) if n_neg else 0

    # Supporting check
    sup_val = float((-big["excess"]).mean()) if n_big > 0 else None
    sup_pass = (sup_val is not None) and (sup_val > 0)

    # Regression with day-clustered t
    slope, tstat = None, None
    if n_neg >= 3 and neg["forecast"].nunique() > 1:
        x = neg["forecast"].values.astype(float)
        y = neg["excess"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        scores = pd.DataFrame(X * e[:, None], columns=["a", "b"])
        scores["day"] = neg["day"].values
        S = scores.groupby("day")[["a", "b"]].sum().values
        meat = S.T @ S
        V = XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    counts = {
        "grid cases with forecast below 0": n_neg,
        "grid cases at or below -10": n_big,
        "days of the forecast-below-0 grid cases": n_days,
    }
    reading = ("Grid cases need a full 14-bar forward return inside their window; holding is each coin's mean 14-bar "
               "return over all its windows' grid bars; the slope's t uses day-clustered (sandwich) standard errors "
               "without small-sample correction; the plan's minimum counts, which it calls inconclusive, give "
               "'not observable' as the workflow requires.")

    if n_neg < 150 or n_big < 30:
        status = "not observable"
        decided = ("Minimum count not reached: %d grid cases with forecast below 0 (needs 150) and %d at or below -10 "
                   "(needs 30)." % (n_neg, n_big))
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed on the grid cases."
    elif slope > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Confirm rule met: positive slope with t >= 2 and the largest shorts gain on average."
        else:
            status = "inconclusive"
            decided = "Confirming slope (t >= 2) but the supporting check on the largest shorts fails."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "Reject rule met: negative slope with t <= -2 (a reversal after deeper, smoother falls)."
    else:
        status = "inconclusive"
        decided = "The slope's t is strictly between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "day-clustered OLS slope t", "value": tstat} if tstat is not None else None),
            "threshold": thr_text,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": (bool(sup_pass) if n_big > 0 else None)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
