import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.updown_vol.last_history_value"

    def recompute_raw(df, i, period=20):
        # Fallback only: ln(mean volume of up days / mean volume of down days) over the last `period` bars,
        # up/down by close-to-close change, inside the window.
        if i < period:
            return np.nan
        c = df["close"].to_numpy(dtype=float)
        v = df["volume"].to_numpy(dtype=float)
        idx = np.arange(i - period + 1, i + 1)
        ch = c[idx] - c[idx - 1]
        up = v[idx][ch > 0]
        dn = v[idx][ch < 0]
        if len(up) == 0 or len(dn) == 0:
            return np.nan
        mu, md = up.mean(), dn.mean()
        if mu <= 0 or md <= 0:
            return np.nan
        return float(np.log(mu / md))

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = (pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
                   if RAW in df.columns else np.full(len(df), np.nan))
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                r = raw[i]
                if not np.isfinite(r):
                    r = recompute_raw(df, i)
                # Situation: up days trade heavier than down days (log ratio > 0); expected side: long.
                if np.isfinite(r) and r > 0 and f > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    threshold_txt = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive"
    mm_name = "OLS slope of 10-bar excess return (vs coin's mean 10-bar return) on forecast, in-regime grid bars"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation on the long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the up-day mean "
                           "volume exceeds the down-day mean volume (log ratio > 0), as the plan's situation requires."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "Situation taken as a positive raw log up/down mean-volume ratio with a positive (long) forecast.",
        }

    # ---------- 2. Criterion ----------
    # Coin's holding mean: mean 10-bar return over the non-overlapping grid of all its windows.
    grid_rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                ret = c[i + H] / c[i] - 1.0
                grid_rows.append((coin, ret, fc[i], tr[i] == "rising" and ag[i] == "calm"))

    g = pd.DataFrame(grid_rows, columns=["coin", "ret", "fc", "inreg"])
    if len(g):
        coin_mean = g.groupby("coin")["ret"].mean()
        g["excess"] = g["ret"] - g["coin"].map(coin_mean)
        s = g[g["inreg"] & np.isfinite(g["fc"]) & np.isfinite(g["excess"])]
    else:
        s = g

    n_cases = int(len(s))
    n_pos = int((s["fc"] > 0).sum()) if n_cases else 0
    counts = {"in-regime grid cases": n_cases, "in-regime grid cases with forecast above 0": n_pos}

    slope = None
    tstat = None
    if n_cases >= 3:
        x = s["fc"].to_numpy(dtype=float)
        y = s["excess"].to_numpy(dtype=float)
        xc = x - x.mean()
        sxx = float((xc ** 2).sum())
        if sxx > 0:
            b = float((xc * (y - y.mean())).sum() / sxx)
            a = y.mean() - b * x.mean()
            resid = y - a - b * x
            dof = n_cases - 2
            s2 = float((resid ** 2).sum() / dof)
            se = np.sqrt(s2 / sxx)
            slope = b
            tstat = float(b / se) if se > 0 else None

    reading = ("Grid = rows 0,10,20,... of each window with the close 10 rows later in the same window; holding = the "
               "coin's mean 10-bar return over that grid in all its windows (all regimes); OLS slope with intercept and "
               "classical t; the plan's 'fewer cases -> inconclusive' is reported as 'not observable' per the workflow.")

    main = {"name": mm_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": tstat} if tstat is not None else None),
            "threshold": threshold_txt}

    if n_cases < 60 or n_pos < 20:
        miss = []
        if n_cases < 60:
            miss.append(f"in-regime grid cases {n_cases} < 60")
        if n_pos < 20:
            miss.append(f"cases with forecast above 0 {n_pos} < 20")
        return {"status": "not observable",
                "situation_check": {"agreement": agreement, "passed": True},
                "main_measure": main, "supporting_check": None, "counts": counts,
                "decided_by": "Minimum count not reached: " + "; ".join(miss) + ".",
                "reading": reading}

    if slope is not None and tstat is not None and slope > 0 and tstat >= 2:
        status, dec = "confirmed", "The slope is positive with t >= 2."
    elif slope is not None and tstat is not None and slope < 0 and tstat <= -2:
        status, dec = "rejected", "The slope is negative with t <= -2."
    else:
        status, dec = "inconclusive", "The slope's t lies between -2 and 2 (or cannot be computed)."

    return {"status": status,
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main, "supporting_check": None, "counts": counts,
            "decided_by": dec, "reading": reading}
