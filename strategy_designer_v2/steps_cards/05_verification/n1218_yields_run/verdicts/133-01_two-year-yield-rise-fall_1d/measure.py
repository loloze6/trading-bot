import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    RAW = "debug_info.components.y2_change.last_history_value"
    PPV = "debug_info.components.y2_change.post_pipeline_value"
    EPS = 1e-12

    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(df), np.nan)
            # Fallback where the raw value is not recorded: the 2y yield's 20-bar change inside the window.
            if "us_2y_yield" in df.columns:
                y = pd.to_numeric(df["us_2y_yield"], errors="coerce")
                recomputed = (y - y.shift(H)).to_numpy(dtype=float)
                raw = np.where(np.isnan(raw), recomputed, raw)
            active = np.isfinite(fc) & (np.abs(fc) > EPS)
            n_active += int(active.sum())
            situation = np.isfinite(raw) & (np.abs(raw) > EPS)
            expected_sign = -np.sign(np.where(situation, raw, 0.0))  # rise -> short, fall -> long
            agree = active & situation & (np.sign(fc) == expected_sign)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "pooled slope of drift-removed next 20-bar return on post_pipeline_value (non-overlapping grid)"
    threshold = "confirm: slope > 0 with t >= 2 (dates as cases) and supporting difference > 0; reject: slope < 0 with t <= -2"
    reading = ("The slope is an OLS slope with intercept over all grid cases with a recorded post_pipeline_value "
               "(zeros included), its t uses a date-clustered standard error (score deviations summed per grid date, "
               "G/(G-1) correction), the drift is each coin's mean grid 20-bar return over all its windows, and the "
               "plan's minimum counts lead to 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast have a sign opposite to the 2y yield's "
                           "20-bar change (short when it rose, long when it fell), as the Fidelity requires."
                           if n_active > 0 else "The forecast is never nonzero, so the plan's situation is never traded."),
            "reading": reading,
        }

    # ---------------- 2. Criterion ----------------
    rows = []
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win]
            if df is None or len(df) <= H:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            x_all = (pd.to_numeric(df[PPV], errors="coerce").to_numpy(dtype=float)
                     if PPV in df.columns else np.full(len(df), np.nan))
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for p in range(0, len(df) - H, H):
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append({
                    "coin": coin,
                    "date": ts.iloc[p].normalize(),
                    "ret": c1 / c0 - 1.0,
                    "x": x_all[p],
                })

    if not rows:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct grid dates with a nonzero forecast": 0,
                       "cases with forecast >= +5": 0, "cases with forecast <= -5": 0},
            "decided_by": "No grid case exists, so the minimum of 100 grid dates with a nonzero forecast is not reached.",
            "reading": reading,
        }

    g = pd.DataFrame(rows)
    # Drift: each coin's mean grid 20-bar return over all its windows.
    g["drift"] = g.groupby("coin")["ret"].transform("mean")
    g["y"] = g["ret"] - g["drift"]
    g = g[np.isfinite(g["x"]) & np.isfinite(g["y"])].copy()

    n_dates_nonzero = int(g.loc[np.abs(g["x"]) > EPS, "date"].nunique())
    n_pos = int((g["x"] >= 5).sum())
    n_neg = int((g["x"] <= -5).sum())
    counts = {
        "distinct grid dates with a nonzero forecast": n_dates_nonzero,
        "cases with forecast >= +5": n_pos,
        "cases with forecast <= -5": n_neg,
        "grid cases": int(len(g)),
        "grid dates": int(g["date"].nunique()),
    }

    # Main measure: pooled slope, date-clustered t.
    slope = None
    t_stat = None
    x = g["x"].to_numpy(dtype=float)
    y = g["y"].to_numpy(dtype=float)
    if len(g) >= 3:
        xm, ym = x.mean(), y.mean()
        sxx = float(np.sum((x - xm) ** 2))
        if sxx > 0:
            slope = float(np.sum((x - xm) * (y - ym)) / sxx)
            a = ym - slope * xm
            e = y - a - slope * x
            score = pd.Series((x - xm) * e).groupby(g["date"].to_numpy()).sum().to_numpy()
            G = len(score)
            if G > 1:
                var_b = (G / (G - 1)) * float(np.sum(score ** 2)) / (sxx ** 2)
                if var_b > 0:
                    t_stat = float(slope / np.sqrt(var_b))

    # Supporting check.
    diff = None
    if n_pos > 0 and n_neg > 0:
        diff = float(g.loc[g["x"] >= 5, "y"].mean() - g.loc[g["x"] <= -5, "y"].mean())
    check_passed = (diff > 0) if diff is not None else None

    main = {
        "name": main_name,
        "value": slope,
        "statistic": ({"name": "slope t, date-clustered", "value": t_stat} if t_stat is not None else None),
        "threshold": threshold,
    }
    support = {
        "name": "mean drift-removed 20-bar return, forecast >= +5 minus forecast <= -5",
        "value": diff,
        "passed": check_passed,
    }

    # Minimum counts first.
    if n_dates_nonzero < 100:
        status = "not observable"
        decided = f"Only {n_dates_nonzero} distinct grid dates have a nonzero forecast, under the plan's minimum of 100."
    elif n_pos < 30 or n_neg < 30:
        status = "not observable"
        decided = (f"Cases beyond +/-5 ({n_pos} at >= +5, {n_neg} at <= -5) do not reach the plan's minimum "
                   f"of 30 on each side.")
    elif slope is None or t_stat is None:
        status = "inconclusive"
        decided = "The slope or its date-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t_stat >= 2:
        if check_passed:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 (dates as cases) and the supporting difference is above 0."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting difference is not above 0 (a confirming slope whose check fails)."
    elif slope < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (dates as cases)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (dates as cases), meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
