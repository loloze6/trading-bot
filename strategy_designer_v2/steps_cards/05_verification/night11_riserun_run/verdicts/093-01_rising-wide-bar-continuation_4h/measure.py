import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 6
    RAW = "debug_info.components.bar_width.last_history_value"
    RISING_REGIME = "unknown"  # the regime whose strategy runs when profile_trend > 10 (the "rising" profile)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            if not active.any():
                continue
            regime = df["regime"].astype(str)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # The plan's situation: inside the rising profile, the bar's range ratio
            # (always positive) drives a long forecast.
            situation = (regime == RISING_REGIME) & raw.notna() & np.isfinite(raw) & (raw > 0)
            # Expected side: long (the coin rises).
            on_side = fc > 0
            n_active += int(active.sum())
            n_agree += int((active & situation & on_side).sum())

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "OLS slope of next 6-bar return minus normal drift on forecast (grid bars with forecast > 0)"
    main_threshold = "confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2"
    sup_name = "top fifth by forecast: mean 6-bar return minus normal drift > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars inside the rising "
                           "profile with a positive bar-range ratio, so the config does not do what the Fidelity says."
                           if n_active > 0 else "No bar has a non-zero forecast, so the plan's situation is never traded."),
            "reading": "The rising profile is read from the recorded regime ('unknown', the regime run when profile_trend > 10), "
                       "and the situation as that regime with a positive recorded range ratio on a long forecast.",
        }

    # ---------- 2. Criterion ----------
    # Non-overlapping 6-bar grid per window: positions 0, 6, 12, ...
    all_rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            for i in range(0, n - H, H):
                c0 = close[i]
                c1 = close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                all_rows.append((coin, w, fc[i], c1 / c0 - 1.0))

    grid = pd.DataFrame(all_rows, columns=["coin", "window", "forecast", "ret"])
    if len(grid) > 0:
        drift = grid.groupby("coin")["ret"].mean()
        grid["excess"] = grid["ret"] - grid["coin"].map(drift)
    else:
        grid["excess"] = []

    cases = grid[grid["forecast"].notna() & (grid["forecast"] > 0) & grid["excess"].notna()].copy()
    n_cases = int(len(cases))

    slope = None
    t_slope = None
    if n_cases >= 3 and cases["forecast"].nunique() > 1:
        lr = stats.linregress(cases["forecast"].to_numpy(float), cases["excess"].to_numpy(float))
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    n_top = 0
    top_mean = None
    if n_cases > 0:
        q80 = float(np.quantile(cases["forecast"].to_numpy(float), 0.8))
        top = cases[cases["forecast"] >= q80]
        n_top = int(len(top))
        if n_top > 0:
            top_mean = float(top["excess"].mean())
    sup_passed = None if top_mean is None else bool(top_mean > 0)

    counts = {"grid cases": n_cases, "top fifth cases": n_top}
    reading = ("The rising profile is read from the recorded regime ('unknown', run when profile_trend > 10); the normal drift "
               "is each coin's mean 6-bar return over all grid bars of all its windows; the slope and its t are one pooled "
               "OLS over all coins' cases; the top fifth is the cases with a forecast at or above the cases' 80th percentile.")

    statistic = {"name": "OLS slope t", "value": t_slope} if t_slope is not None else None
    main = {"name": main_name, "value": slope, "statistic": statistic, "threshold": main_threshold}
    sup = {"name": sup_name, "value": top_mean, "passed": sup_passed}

    if n_cases < 200 or n_top < 40:
        status = "not observable"
        decided_by = (f"The plan needs at least 200 grid cases with at least 40 in the top fifth; "
                      f"the record has {n_cases} and {n_top}.")
    elif slope is None or t_slope is None:
        status = "inconclusive"
        decided_by = "The slope's t cannot be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t_slope >= 2:
        if sup_passed:
            status = "confirmed"
            decided_by = "The slope is positive with t >= 2 and the top fifth's mean excess return is above 0."
        else:
            status = "inconclusive"
            decided_by = "The slope is positive with t >= 2 but the top fifth's mean excess return is at or below 0."
    elif slope < 0 and t_slope <= -2:
        status = "rejected"
        decided_by = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
