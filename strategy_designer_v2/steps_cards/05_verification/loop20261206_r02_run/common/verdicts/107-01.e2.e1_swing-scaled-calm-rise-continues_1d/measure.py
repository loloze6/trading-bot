import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    PERIOD = 20
    VOLP = 20
    RAW = "debug_info.components.swing_scaled_rise.last_history_value"

    # ---------------- 1. Situation check ----------------
    # Fidelity: the situation is a 20-bar rise (20-bar return over the 20-day swing > 0); the outcome is a rise, so long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # Fallback from prices, inside the window only, where the raw value is not recorded.
            r20 = close / close.shift(PERIOD) - 1.0
            dr = close.pct_change()
            sd = dr.rolling(VOLP, min_periods=VOLP).std()
            recomputed = r20 / (sd * np.sqrt(PERIOD))
            val = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situ = (val > 0) & (fc > 0)
            n_agree += int((active & situ).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = bool(agreement >= 0.90)
    else:
        agreement = None
        passed = True

    main_name = "slope of excess 10-bar return on forecast (in-regime grid)"
    main_thr = "t >= 2 confirms (with upper-minus-lower > 0); t <= -2 rejects; otherwise inconclusive"
    sup_name = "mean excess return, forecast above vs at/below median of positive forecasts"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the coin's "
                           "20-bar swing-scaled return is positive, as the Fidelity's situation requires."),
            "reading": "Situation taken as the raw component value > 0 with a positive forecast; regime not part of this check.",
        }

    # ---------------- 2. Criterion ----------------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append({
                    "coin": coin,
                    "day": ts.iloc[i].normalize(),
                    "fwd": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "inreg": (rt[i] == "rising") and (ra[i] == "calm"),
                })

    g = pd.DataFrame(rows, columns=["coin", "day", "fwd", "fc", "inreg"])
    if len(g):
        drift = g.groupby("coin")["fwd"].mean()
        g["ex"] = g["fwd"] - g["coin"].map(drift)
    else:
        g["ex"] = []

    s = g[g["inreg"] & g["fc"].notna() & g["ex"].notna()].copy()
    pos = s[s["fc"] > 0]
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique()) if n_pos else 0

    counts = {
        "in-regime grid cases with forecast above 0": n_pos,
        "distinct days of those cases": n_pos_days,
        "in-regime grid cases (regression)": int(len(s)),
        "distinct days (regression)": int(s["day"].nunique()) if len(s) else 0,
    }

    # Slope with day-clustered standard error.
    slope = None
    t = None
    if len(s) >= 3 and s["fc"].var() > 0:
        x = s["fc"].values.astype(float)
        y = s["ex"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        b = float(np.sum(xc * (y - y.mean())) / sxx)
        a = y.mean() - b * x.mean()
        e = y - a - b * x
        score = pd.Series(xc * e).groupby(s["day"].values).sum().values
        G = len(score)
        if G > 1:
            var = (G / (G - 1)) * float(np.sum(score ** 2)) / sxx ** 2
            if var > 0:
                slope = b
                t = b / np.sqrt(var)

    # Supporting check.
    diff = None
    sup_passed = None
    if n_pos > 0:
        med = float(pos["fc"].median())
        up = s[s["fc"] > med]["ex"]
        lo = s[s["fc"] <= med]["ex"]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())
            sup_passed = bool(diff > 0)

    if n_pos < 100 or n_pos_days < 40:
        status = "not observable"
        decided = (f"The plan's minimum of 100 in-regime grid cases with forecast above 0 on at least 40 distinct days "
                   f"is not reached ({n_pos} cases on {n_pos_days} days).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the upper-minus-lower difference is positive."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the upper-minus-lower difference is 0 or below (or missing)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": None if slope is None else float(slope),
            "statistic": None if t is None else {"name": "OLS slope t, day-clustered", "value": float(t)},
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Grid of bars 0,10,20,... per window with the 10-bar return inside the window; drift is each coin's mean "
                    "grid 10-bar return over all its windows and regimes; the regression uses all in-regime grid cases "
                    "including forecast 0, with residual scores summed per UTC day (cluster SE with G/(G-1) correction); "
                    "the lower group includes zero forecasts; the plan's minimum counts, when unmet, give 'not observable'."),
    }
