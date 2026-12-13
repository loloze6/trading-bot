import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 7
    RAW = "debug_info.components.rise3.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation: a rise over the last 3 days (raw 3-day return > 0). Expected side: short (forecast < 0).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            recomputed = close / close.shift(3) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "OLS slope of 7-bar forward return minus normal drift on |forecast|"
    threshold = "confirm: slope < 0 with t <= -2 and supporting check > 0; reject: slope > 0 with t >= +2"
    support_name = "|forecast|-weighted mean short-side excess return, -(fwd - drift)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of active bars are short bars after a positive 3-day return, "
                           "below the 90% needed for the plan's situation (3-day rise, short side)."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # normal drift: mean 7-bar return over all windows, on each window's non-overlapping grid
        drift_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                drift_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0 and rt[i] == "falling" and ra[i] == "agitated":
                    coin_cases.append((abs(f), r))
        if len(drift_rets) == 0:
            continue
        drift = float(np.mean(drift_rets))
        for a, r in coin_cases:
            xs.append(a)
            ys.append(r - drift)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    counts = {"grid cases across coins": n_cases}

    slope = None
    t = None
    if n_cases >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr is not None and lr.stderr > 0:
            t = float(lr.slope / lr.stderr)

    support = None
    support_pass = None
    if n_cases > 0 and x.sum() > 0:
        support = float(np.sum(x * (-y)) / np.sum(x))
        support_pass = bool(support > 0)

    reading = ("Cases are grid bars (positions 0,7,14,... of each window) with forecast < 0, regime_trend 'falling' "
               "and regime_agitation 'agitated' and a 7-bar forward return inside the window; each coin's drift is "
               "its mean 7-bar return on the same grid over all its windows; the slope t is the OLS t (slope/stderr).")

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold}
    sup = {"name": support_name, "value": support, "passed": support_pass}
    sc = {"agreement": float(agreement) if agreement is not None else None, "passed": True}

    if n_cases < 50:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": f"The plan needs at least 50 grid cases across coins; only {n_cases} were found.",
                "reading": reading}

    if t is None or slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in |forecast|), so neither rule is met."
    elif slope < 0 and t <= -2:
        if support_pass:
            status = "confirmed"
            decided = "The slope is negative with t <= -2 and the weighted short-side excess return is above 0."
        else:
            status = "inconclusive"
            decided = "The slope has t <= -2 but the supporting check is not above 0, which the plan calls inconclusive."
    elif slope > 0 and t >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: larger rises are followed by smaller falls or by rises."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2, which the plan calls inconclusive."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": decided, "reading": reading}
