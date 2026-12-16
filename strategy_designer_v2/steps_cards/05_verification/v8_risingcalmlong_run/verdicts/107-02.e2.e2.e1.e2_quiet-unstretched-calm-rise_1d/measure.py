import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    CALM = "debug_info.components.calm.last_history_value"
    SMALL = "debug_info.components.small_rise.last_history_value"

    # ---------- 1. Situation check ----------
    # The plan's situation (graded): the 20-day swing is below the coin's usual swing (calm raw value,
    # vol20/vol365 - 1, below 0), or the 20-day rise is below one usual 20-day rise (small_rise raw value,
    # z - 1, below 0). Expected side: long (forecast > 0).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp") if "timestamp" in df.columns else df
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            if not active.any():
                continue
            calm = pd.to_numeric(d[CALM], errors="coerce") if CALM in d.columns else pd.Series(np.nan, index=d.index)
            small = pd.to_numeric(d[SMALL], errors="coerce") if SMALL in d.columns else pd.Series(np.nan, index=d.index)
            situ = (calm < 0).fillna(False) | (small < 0).fillna(False)
            agree = active & situ & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "pooled OLS slope of 20-bar excess forward return on forecast, rising calm grid bars"
    threshold = "confirm: t >= 2 with supporting check passing; reject: t <= -2"
    reading = ("Situation taken as either graded condition holding (calm raw value below 0 or small_rise raw value below 0) "
               "with a positive forecast, an active bar with a missing raw value counting as not agreeing; the holding mean is "
               "each coin's mean 20-bar return on the non-overlapping grid of all its windows (all regimes); the slope is OLS "
               "with an intercept and its usual t; the plan's minimum counts (100 regime cases, 30 with forecast above 0) "
               "give 'not observable' when not reached.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars where the 20-day swing is "
                           "below usual or the 20-day rise is below one usual rise, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # coin holding mean: mean 20-bar return over the non-overlapping grid of all its windows
    coin_mean = {}
    cases = []  # (coin, forecast, fwd return, in regime)
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True) if "timestamp" in df.columns else df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                in_reg = (rt[i] == "rising") and (ra[i] == "calm")
                cases.append((coin, fc[i], r, in_reg))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    x, y = [], []
    for coin, f, r, in_reg in cases:
        if not in_reg:
            continue
        m = coin_mean.get(coin, np.nan)
        if not (np.isfinite(f) and np.isfinite(r) and np.isfinite(m)):
            continue
        x.append(float(f))
        y.append(float(r - m))
    x = np.array(x)
    y = np.array(y)
    n_reg = int(len(x))
    pos = x > 0
    n_pos = int(pos.sum())

    counts = {"grid cases in the regime": n_reg, "grid cases in the regime with forecast above 0": n_pos}

    slope, tval = None, None
    if n_reg >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(n_reg), x])
        beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ beta
        dof = n_reg - 2
        s2 = float(resid @ resid) / dof
        cov = s2 * np.linalg.inv(X.T @ X)
        se = float(np.sqrt(cov[1, 1]))
        slope = float(beta[1])
        tval = float(slope / se) if se > 0 else None

    sup_val = float(np.mean(y[pos])) if n_pos > 0 else None
    sup_pass = (bool(sup_val > 0) if sup_val is not None else None)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
            "threshold": threshold}
    supporting = {"name": "mean excess 20-bar forward return on regime grid cases with forecast > 0",
                  "value": sup_val, "passed": sup_pass}

    if n_reg < 100 or n_pos < 30:
        status = "not observable"
        if n_reg < 100:
            decided = f"Only {n_reg} grid cases in the rising calm regime, under the plan's minimum of 100."
        else:
            decided = f"Only {n_pos} regime grid cases with forecast above 0, under the plan's minimum of 30."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no variation of the forecast), so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return with forecast above 0 is above 0 (confirm rule)."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
