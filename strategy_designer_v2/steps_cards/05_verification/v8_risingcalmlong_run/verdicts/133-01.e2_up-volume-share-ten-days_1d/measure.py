import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.up_vol_share.last_history_value"
    POST = "debug_info.components.up_vol_share.post_pipeline_value"

    # ---------- 1. Situation check ----------
    # The plan's situation is the 20-day up-volume share, read at its raw level, with a graded long
    # position. So a matching bar is an active bar where the raw share is recorded (0..1) and the
    # forecast is long. The regime is not part of this check.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            situ = raw.notna() & (raw >= 0) & (raw <= 1)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are long bars with a recorded raw up-volume share; "
                           "the plan's long, graded share situation does not match the forecast."
                           if n_active > 0 else "The record has no active bars, so the forecast never takes the plan's long position."),
            "reading": "The situation is any bar with a recorded raw 20-day up-volume share in 0..1, on the long side; the regime is not checked here.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    coin_rets = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            post = pd.to_numeric(d[POST], errors="coerce").values if POST in d.columns else np.full(n, np.nan)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                in_reg = (str(d.loc[i, "regime_trend"]) == "rising") and (str(d.loc[i, "regime_agitation"]) == "calm")
                if in_reg:
                    rows.append({"coin": coin, "ret": r, "f": post[i],
                                 "day": ts.iloc[i].strftime("%Y-%m-%d")})
        coin_rets[coin] = float(np.mean(allr)) if len(allr) else np.nan

    df = pd.DataFrame(rows, columns=["coin", "ret", "f", "day"])
    if len(df):
        df["excess"] = df["ret"] - df["coin"].map(coin_rets)
        df = df[np.isfinite(df["excess"]) & np.isfinite(df["f"])].reset_index(drop=True)
    n_cases = int(len(df))
    n_days = int(df["day"].nunique()) if n_cases else 0
    counts = {"independent in-regime grid cases": n_cases, "distinct days": n_days}

    threshold = "slope > 0 with t >= 2 and top-minus-bottom-third > 0 confirms; slope t <= -2 rejects; else inconclusive"
    reading = ("Coin drift is the mean of its non-overlapping 10-bar returns on the per-window grids over all its windows; "
               "cases are in-regime grid bars (regime_trend 'rising' and regime_agitation 'calm') with a recorded post_pipeline_value; "
               "terciles are the bottom and top floor(n/3) cases after a stable sort by forecast; "
               "clustered standard errors use the usual G/(G-1)*(N-1)/(N-K) correction.")

    main_name = "OLS slope of 10-day excess return on forecast, day-clustered t"

    if n_cases < 100 or n_days < 60:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "top-minus-bottom-third mean excess return", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 100 independent in-regime grid cases on at least 60 distinct days is not reached.",
            "reading": reading,
        }

    # OLS with day-clustered standard errors
    y = df["excess"].values.astype(float)
    x = df["f"].values.astype(float)
    X = np.column_stack([np.ones(n_cases), x])
    XtX = X.T @ X
    slope = None
    t_slope = None
    try:
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in df.groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = df["day"].nunique()
        K = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K)) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None
    except np.linalg.LinAlgError:
        slope = None
        t_slope = None

    # Tercile check
    order = np.argsort(x, kind="mergesort")
    k = n_cases // 3
    bottom = y[order[:k]]
    top = y[order[n_cases - k:]]
    diff = float(np.mean(top) - np.mean(bottom)) if k > 0 else None
    welch_t = None
    if k > 1:
        tt = stats.ttest_ind(top, bottom, equal_var=False)
        welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
    sup_passed = bool(diff is not None and diff > 0)

    if t_slope is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (degenerate forecasts), so it meets neither the confirm nor the reject rule."
    elif slope > 0 and t_slope >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the top-minus-bottom-third difference is above 0."
        else:
            status = "inconclusive"
            decided = "The slope t >= 2 but the tercile check fails, which the plan calls inconclusive."
    elif slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "slope t, SE clustered by day", "value": t_slope} if t_slope is not None else None,
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "top-minus-bottom-third mean excess 10-day return (Welch t {})".format(
                "n/a" if welch_t is None else round(welch_t, 3)),
            "value": diff,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
