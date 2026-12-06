import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.swing_move.last_history_value"

    # ---------- 1. Situation check: active bars must sit on the swing-scaled move's own side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # fallback when the component is not recorded: sign of the 20-day return, inside the window
            ret20 = close / close.shift(20) - 1.0
            raw_sign = np.sign(raw)
            raw_sign = raw_sign.where(raw.notna(), np.sign(ret20))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            ok = active & raw_sign.notna() & (raw_sign != 0) & (np.sign(fc) == raw_sign)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "slope of the 5-day excess return on the forecast, all coins pooled"
    thr = "confirm: slope > 0 with day-clustered t >= 2 and supporting check passing; reject: slope < 0 with t <= -2"
    sup_name = "mean directional excess return, large |forecast| half minus small half"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast have the sign of the raw "
                          "swing-scaled 20-day move (long after a rise, short after a fall) that the Fidelity's situation and outcome require.",
            "reading": "The situation is a non-zero raw swing-scaled move and the expected side is its sign (falling back to the 20-day return's sign where the component is not recorded).",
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
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            tr = d["regime_trend"].astype(str).values
            ag = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                if tr[i] == "choppy" and ag[i] == "calm" and np.isfinite(fc[i]) and fc[i] != 0:
                    rows.append((coin, ts.iloc[i].floor("D"), float(fc[i]), r))
        coin_rets[coin] = float(np.mean(allr)) if allr else np.nan

    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "r"])
    if len(cases):
        cases["mu"] = cases["coin"].map(coin_rets)
        cases["x"] = cases["r"] - cases["mu"]
        cases = cases.dropna(subset=["x", "f"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"independent cases": n_cases, "distinct days": n_days}

    reading = ("Cases are grid bars 0,5,10,... of each window with a full 5-bar forward return in the window; "
               "the coin's mean 5-day return uses all its grid bars over all windows; the slope is OLS with an intercept "
               "and its t uses a day-clustered sandwich error with the G/(G-1) small-sample factor; the large half is "
               "|forecast| > median and the small half |forecast| <= median; the plan's 'fewer than 50 cases or 30 days' "
               "rule is applied as 'not observable' per the workflow.")

    sc_status = {"agreement": float(agreement), "passed": True}

    if n_cases < 50 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": sc_status,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 50 independent cases and 30 distinct days is not reached "
                          f"({n_cases} cases, {n_days} days).",
            "reading": reading,
        }

    f = cases["f"].values
    y = cases["x"].values
    X = np.column_stack([np.ones(len(f)), f])
    XtX = X.T @ X
    slope = np.nan
    t = np.nan
    try:
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        slope = float(beta[1])
        meat = np.zeros((2, 2))
        groups = cases["day"].values
        dfu = pd.DataFrame({"g": groups, "s0": X[:, 0] * u, "s1": X[:, 1] * u})
        S = dfu.groupby("g")[["s0", "s1"]].sum().values
        for s in S:
            meat += np.outer(s, s)
        G = S.shape[0]
        V = XtX_inv @ meat @ XtX_inv
        if G > 1:
            V = V * G / (G - 1)
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        t = float(slope / se) if se and np.isfinite(se) and se > 0 else np.nan
    except np.linalg.LinAlgError:
        pass

    absf = np.abs(f)
    med = float(np.median(absf))
    dirx = y * np.sign(f)
    large = dirx[absf > med]
    small = dirx[absf <= med]
    if len(large) > 0 and len(small) > 0:
        diff = float(np.mean(large) - np.mean(small))
        sup_pass = bool(diff > 0)
    else:
        diff = None
        sup_pass = False

    if np.isfinite(t) and slope > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the large-half minus small-half difference is > 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif np.isfinite(t) and slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: larger moves partly reverse over the next 5 days (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2 (or undefined), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc_status,
        "main_measure": {
            "name": main_name,
            "value": float(slope) if np.isfinite(slope) else None,
            "statistic": {"name": "t with errors clustered by day",
                          "value": float(t) if np.isfinite(t) else None},
            "threshold": thr,
        },
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
