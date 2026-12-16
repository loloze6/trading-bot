import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.lean.last_history_value"

    # ---------- 1. Situation check ----------
    # Fidelity: the lean (ratio minus its 60-bar usual level, the raw value) above its usual level -> long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situ = raw.notna() & (raw > 0)
            n_agree += int((active & situ & (fc > 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    main_name = "slope of drift-removed 10-bar return on forecast (in-regime grid bars)"
    threshold = "confirm: t >= 2 with supporting mean > 0; reject: t <= -2"
    sup_name = "mean drift-removed 10-bar return on grid bars with forecast > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"in-regime grid bars": None, "grid bars with forecast above 0": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the lean "
                           "(raw value) is above its usual level (raw > 0), as the Fidelity's situation and side require."),
            "reading": "Situation = raw lean (already minus its 60-bar mean) above 0, side long; active = forecast != 0.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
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
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_rows.append({
                    "coin": coin,
                    "day": ts.iloc[i].floor("D"),
                    "ret": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "inreg": (tr[i] == "rising") and (ag[i] == "calm"),
                })
        if not coin_rows:
            continue
        cdf = pd.DataFrame(coin_rows)
        drift = cdf["ret"].mean()  # coin's mean 10-bar return over all its windows (grid)
        cdf["dr"] = cdf["ret"] - drift
        rows.append(cdf)

    if rows:
        allr = pd.concat(rows, ignore_index=True)
        samp = allr[allr["inreg"] & allr["fc"].notna() & allr["dr"].notna()].copy()
    else:
        samp = pd.DataFrame(columns=["coin", "day", "ret", "fc", "inreg", "dr"])

    n_grid = int(len(samp))
    n_pos = int((samp["fc"] > 0).sum()) if n_grid else 0
    counts = {"in-regime grid bars": n_grid, "grid bars with forecast above 0": n_pos}

    # Supporting check
    sup_val = None
    sup_pass = None
    if n_pos > 0:
        sup_val = float(samp.loc[samp["fc"] > 0, "dr"].mean())
        sup_pass = bool(sup_val > 0)

    # Pooled OLS slope with standard error clustered by day (each day's cases summed into one)
    slope = None
    tval = None
    n_days = 0
    if n_grid >= 3:
        x = samp["fc"].astype(float).values
        y = samp["dr"].astype(float).values
        X = np.column_stack([np.ones_like(x), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            resid = y - X @ beta
            scores = X * resid[:, None]
            sdf = pd.DataFrame(scores, columns=["a", "b"])
            sdf["day"] = samp["day"].values
            g = sdf.groupby("day")[["a", "b"]].sum().values
            G = g.shape[0]
            n_days = int(G)
            meat = g.T @ g
            if G > 1:
                corr = (G / (G - 1.0)) * ((n_grid - 1.0) / (n_grid - 2.0))
                V = corr * XtX_inv @ meat @ XtX_inv
                se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
                slope = float(beta[1])
                tval = float(slope / se) if np.isfinite(se) and se > 0 else None
            else:
                slope = float(beta[1])
    counts["days of the in-regime grid bars"] = n_days

    reading = ("In-regime = regime_trend 'rising' and regime_agitation 'calm' on the grid bar; grid = positions 0,10,20,... "
               "per window with a full 10-bar forward return; coin drift = mean of its grid 10-bar returns over all its windows; "
               "'cases of the same day summed into one' read as pooled OLS slope with its standard error from per-day summed "
               "scores (day-clustered, CR1); the plan's 'fewer cases -> inconclusive' is reported as 'not observable'.")

    if n_grid < 60 or n_pos < 30:
        status = "not observable"
        decided = ("Minimum count not reached: need at least 60 in-regime grid bars (have %d) including at least 30 "
                   "with forecast above 0 (have %d)." % (n_grid, n_pos))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule: the slope's t is 2 or more and the supporting check's mean is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "Reject rule: the slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t is 2 or more but the supporting check's mean is not above 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "slope t (day-clustered)", "value": tval} if tval is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
