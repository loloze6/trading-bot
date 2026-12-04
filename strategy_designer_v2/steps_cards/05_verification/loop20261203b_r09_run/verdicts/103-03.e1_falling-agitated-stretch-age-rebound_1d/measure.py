import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.stretch_age.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the coin is in a falling, agitated stretch, whose age is
    # BelowAverageAgitatedAgeComponent's joint run minus the offset of 19, so raw > 0.
    # Side: rise expected -> long, so forecast > 0.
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
            situ = raw.notna() & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    if n_active == 0:
        agreement = None
        passed = False
    else:
        agreement = n_agree / n_active
        passed = agreement >= 0.9

    if not passed:
        if agreement is None:
            why = ("The forecast is never non-zero, so the config never takes the long position "
                   "the plan's situation (a falling, agitated stretch with positive age) calls for.")
        else:
            why = (f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars where the "
                   "stretch age (raw stretch_age minus the offset) is positive, below the 90 % needed.")
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement),
                                "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": None,
            "decided_by": why,
            "reading": ("The situation is taken as a positive raw stretch_age value (the joint run "
                        "minus 19) and the side as a positive forecast."),
        }

    # ---------- 2. Criterion ----------
    # Holding: each coin's mean 10-bar return over all its windows, on the same grid.
    coin_mean = {}
    cases = []  # (forecast, return, coin)
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if rt[i] == "falling" and ra[i] == "agitated" and np.isfinite(fc[i]):
                    cases.append((float(fc[i]), float(r), coin))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    x = np.array([c[0] for c in cases], dtype=float)
    y = np.array([c[1] - coin_mean[c[2]] for c in cases], dtype=float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    n_cases = int(len(x))

    # Thirds: order cases by forecast (stable), bottom = first floor(n/3), top = last floor(n/3).
    k = n_cases // 3
    order = np.argsort(x, kind="mergesort")
    bottom = y[order[:k]] if k > 0 else np.array([])
    top = y[order[n_cases - k:]] if k > 0 else np.array([])
    n_top, n_bottom = int(len(top)), int(len(bottom))

    # Slope t
    slope = None
    slope_t = None
    if n_cases >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            slope_t = float(lr.slope / lr.stderr)

    # Supporting check: Welch t of top minus bottom
    welch_t = None
    diff = None
    support_passed = None
    if n_top >= 2 and n_bottom >= 2:
        diff = float(np.mean(top) - np.mean(bottom))
        tt = stats.ttest_ind(top, bottom, equal_var=False)
        if np.isfinite(tt.statistic):
            welch_t = float(tt.statistic)
            support_passed = bool(welch_t > 0)
        else:
            support_passed = bool(diff > 0)

    counts = {
        "regime grid cases": n_cases,
        "cases in the top third": n_top,
        "cases in the bottom third": n_bottom,
    }

    if n_cases < 30:
        status = "not observable"
        decided_by = f"Fewer than 30 regime grid cases ({n_cases})."
    elif n_top < 10 or n_bottom < 10:
        status = "not observable"
        decided_by = f"Fewer than 10 cases in a third (top {n_top}, bottom {n_bottom})."
    elif slope_t is None:
        status = "inconclusive"
        decided_by = ("The slope's t cannot be computed (the forecast does not vary over the cases), "
                      "so neither the confirm nor the reject rule is met.")
    elif slope_t <= -2:
        status = "rejected"
        decided_by = (f"The slope's t is {slope_t:.2f}, -2 or less: older stretches are followed by "
                      "smaller rises than younger ones.")
    elif slope_t >= 2 and support_passed:
        status = "confirmed"
        decided_by = (f"The slope's t is {slope_t:.2f}, 2 or more, and the top-third mean exceeds the "
                      f"bottom-third mean (Welch t {welch_t if welch_t is not None else float('nan'):.2f}).")
    elif slope_t >= 2:
        status = "inconclusive"
        decided_by = (f"The slope's t is {slope_t:.2f}, 2 or more, but the top third is not above the "
                      "bottom third.")
    else:
        status = "inconclusive"
        decided_by = f"The slope's t is {slope_t:.2f}, between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "slope of 10-bar excess return on the forecast, regime grid cases pooled",
            "value": slope,
            "statistic": None if slope_t is None else {"name": "OLS slope t", "value": slope_t},
            "threshold": "slope t >= 2 (with top third above bottom third) confirms; slope t <= -2 rejects",
        },
        "supporting_check": {
            "name": "top-third minus bottom-third mean excess 10-bar return (Welch t > 0)",
            "value": welch_t,
            "passed": support_passed,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": ("A regime bar is a grid bar with regime_trend 'falling' and regime_agitation 'agitated' "
                    "whose 10-bar forward close lies in the same window. Holding is each coin's mean 10-bar "
                    "return over all its grid cells in all windows. The thirds are the floor(n/3) lowest and "
                    "highest cases after a stable sort by forecast, so tied forecasts are split by time order."),
    }
