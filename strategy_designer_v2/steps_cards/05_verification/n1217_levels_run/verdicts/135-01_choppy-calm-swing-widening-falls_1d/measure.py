import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.swing_widening.last_history_value"

    # ---------- 1. Situation check: raw widening > 0 and forecast short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if "forecast" not in df.columns or len(df) == 0:
                continue
            close = df["close"].astype(float)
            ret = close.pct_change()
            # fallback recomputation (inside the window only) where the raw value is not recorded
            recomputed = ret.rolling(10).std() / ret.rolling(90).std() - 1.0
            raw = df[RAW].astype(float) if RAW in df.columns else pd.Series(np.nan, index=df.index)
            raw = raw.where(raw.notna(), recomputed)
            fc = df["forecast"].astype(float)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "t of slope of 10-bar excess return on forecast, choppy-calm grid cases"
    threshold = "confirm if t >= 2 (with check passing); reject if t <= -2; otherwise inconclusive"
    reading = ("Grid = rows 0,10,20,... of each window with a full 10-bar return inside the window; the coin's mean "
               "10-bar return is taken over all its grid points in all windows (any regime); the regression pools all "
               "coins with an intercept by OLS; choppy calm = regime_trend 'choppy' and regime_agitation 'calm'; "
               "below the minimum counts the status is 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the 10-day over "
                           "90-day return std minus 1 is above 0, as the Fidelity's situation requires."
                           if n_active > 0 else "No bar has a non-zero forecast, so the forecast never takes the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            close = df["close"].astype(float).values
            for i in range(0, n, H):
                if i + H >= n:
                    break
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                coin_rets.append(r)
                tr = df.at[i, "regime_trend"]
                ag = df.at[i, "regime_agitation"]
                if tr == "choppy" and ag == "calm":
                    f = df.at[i, "forecast"]
                    if pd.notna(f):
                        coin_cases.append((r, float(f)))
        if not coin_rets:
            continue
        m = float(np.mean(coin_rets))
        for r, f in coin_cases:
            rows.append((r - m, f))

    n_cases = len(rows)
    ex = np.array([r[0] for r in rows], dtype=float)
    fc = np.array([r[1] for r in rows], dtype=float)
    strong = fc <= -2
    n_strong = int(strong.sum())

    t_val = None
    slope = None
    if n_cases >= 3 and np.std(fc) > 0:
        lr = stats.linregress(fc, ex)
        slope = float(lr.slope)
        if lr.stderr and lr.stderr > 0:
            t_val = float(lr.slope / lr.stderr)

    sup_val = float(np.mean(ex[strong])) if n_strong > 0 else None
    sup_pass = (sup_val < 0) if sup_val is not None else None

    counts = {"grid cases in the regime": int(n_cases), "grid cases with forecast <= -2": n_strong}

    if n_cases < 30 or n_strong < 15:
        status = "not observable"
        decided = ("Minimum counts not reached: the plan needs at least 30 grid cases in the regime and at least 15 "
                   "with forecast <= -2 (got %d and %d)." % (n_cases, n_strong))
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return on cases with forecast <= -2 is below 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger widening is followed by higher excess returns."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": t_val,
            "statistic": None if t_val is None else {"name": "OLS slope t (slope %.6g)" % slope, "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean 10-bar excess return on grid cases with forecast <= -2 below 0",
            "value": sup_val,
            "passed": None if sup_pass is None else bool(sup_pass),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
