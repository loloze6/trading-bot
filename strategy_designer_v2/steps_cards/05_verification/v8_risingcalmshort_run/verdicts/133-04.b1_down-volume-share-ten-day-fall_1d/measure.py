import numpy as np
import pandas as pd


def measure(bars):
    H = 10

    # ---------- 1. Situation check: 10-day return above 0, short side ----------
    n_active = 0
    n_agree = 0
    n_active_unknown = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            ret10 = close / close.shift(H) - 1.0  # inside the window only
            active = fc.notna() & (fc != 0)
            known = active & ret10.notna()
            n_active_unknown += int((active & ret10.isna()).sum())
            n_active += int(known.sum())
            n_agree += int((known & (ret10 > 0) & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = (
        "The situation check uses the 10-day close-to-close return recomputed inside each window "
        "(close[t]/close[t-10]-1 > 0) with a short forecast, leaving out active bars whose first 10 bars "
        "of the window give no 10-day return (regime not checked here); the coin's mean 10-bar return is "
        "the mean over all grid bars of all its windows; the slope is ordinary least squares of the excess "
        "return on abs(forecast) with an intercept, its standard error clustered by calendar day "
        "(G/(G-1) correction); independent cases are grid bars with a negative forecast and a full 10-bar "
        "forward return."
    )

    main_name = "OLS slope of coin-demeaned 10-bar forward return on abs(forecast), short grid bars"
    threshold = "slope t <= -2 confirms (with supporting check); t >= +2 rejects; otherwise inconclusive"

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent cases": 0},
            "decided_by": "No bar has a non-zero forecast, so fewer than 30 independent cases exist.",
            "reading": reading,
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars agreeing": n_agree},
            "decided_by": (
                f"Only {agreement:.1%} of active bars are short bars with a positive 10-day return, "
                "below the 90% the plan's situation (10-day return above 0, short only) requires."
            ),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_rows.append({
                    "coin": coin,
                    "fwd": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "day": ts.iloc[i].normalize(),
                })
        if coin_rows:
            cdf = pd.DataFrame(coin_rows)
            cdf["excess"] = cdf["fwd"] - cdf["fwd"].mean()
            rows.append(cdf)

    if rows:
        g = pd.concat(rows, ignore_index=True)
        g = g[g["fc"].notna() & (g["fc"] < 0)].copy()
    else:
        g = pd.DataFrame(columns=["coin", "fwd", "fc", "day", "excess"])

    n_cases = int(len(g))
    n_days = int(g["day"].nunique()) if n_cases else 0
    counts = {"independent cases": n_cases, "days": n_days}

    sc_value = float((-g["excess"]).mean()) if n_cases else None
    sc_pass = bool(sc_value is not None and sc_value > 0)
    supporting = {"name": "mean short-direction excess return (-excess) > 0",
                  "value": sc_value, "passed": sc_pass if n_cases else None}

    if n_cases < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": f"Only {n_cases} independent cases, below the plan's minimum of 30.",
            "reading": reading,
        }

    x = g["fc"].abs().to_numpy(dtype=float)
    y = g["excess"].to_numpy(dtype=float)
    xc = x - x.mean()
    sxx = float(np.sum(xc ** 2))
    slope = None
    t = None
    if sxx > 0:
        slope = float(np.sum(xc * (y - y.mean())) / sxx)
        intercept = y.mean() - slope * x.mean()
        resid = y - intercept - slope * x
        sc = pd.Series(xc * resid).groupby(g["day"].to_numpy()).sum().to_numpy()
        G = len(sc)
        if G > 1:
            var = (G / (G - 1)) * float(np.sum(sc ** 2)) / sxx ** 2
            if var > 0:
                t = float(slope / np.sqrt(var))

    main = {"name": main_name, "value": slope,
            "statistic": {"name": "slope t, cases of the same day pooled (day-clustered)", "value": t},
            "threshold": threshold}

    if t is None or not np.isfinite(t):
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no spread in forecast size or a single day), so it is not -2 or lower nor +2 or higher."
    elif t <= -2:
        if sc_pass:
            status = "confirmed"
            decided = f"The slope's t ({t:.2f}) is -2 or lower and the mean short-direction excess return is above 0."
        else:
            status = "inconclusive"
            decided = f"The slope's t ({t:.2f}) confirms but the supporting check fails (mean short-direction excess return not above 0)."
    elif t >= 2:
        status = "rejected"
        decided = f"The slope's t ({t:.2f}) is +2 or higher."
    else:
        status = "inconclusive"
        decided = f"The slope's t ({t:.2f}) lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
