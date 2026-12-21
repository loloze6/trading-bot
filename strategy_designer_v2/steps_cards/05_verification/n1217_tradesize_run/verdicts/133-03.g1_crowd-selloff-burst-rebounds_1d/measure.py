import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.small_trade_fall.last_history_value"
    H = 2
    BAND = 2.0
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            close = pd.to_numeric(df["close"], errors="coerce")
            ret1 = close / close.shift(1) - 1.0  # inside the window only
            # situation: the gated product is > 0 (fall, count above norm, size below norm);
            # where the bar's own return is computable it must be a fall
            fall_ok = ret1.isna() | (ret1 < 0)
            situation = (raw > 0) & fall_ok
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the component's "
                           "gated product is positive on a one-day fall (count above norm, size below norm)"
                           if n_active > 0 else "The forecast is never non-zero, so no active bar can be checked."),
            "reading": "Situation taken as the raw component value > 0 with a falling close on the bar, expected side long.",
        }

    # ---------- 2. Cases ----------
    rows = []
    for coin, wins in bars.items():
        # normal 2-bar drift of the coin over all its windows, non-overlapping grid
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(close)
            for p in range(0, n - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
            prepared.append(df)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for df in prepared:
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            low = 0.0
            taken_cells = set()
            for t in range(n):
                f = fc[t]
                if not np.isfinite(f) or f <= 0:
                    low = 0.0  # flat (or other side): next long bet measured from 0
                    continue
                if f - low >= BAND:
                    is_bet = True
                    low = f
                else:
                    is_bet = False
                    low = min(low, f)
                if not is_bet:
                    continue
                cell = t // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if t + H >= n:
                    continue
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                rows.append({
                    "coin": coin,
                    "day": ts.iloc[t].normalize(),
                    "x": float(f),
                    "y": float(r - drift),
                })

    cases = pd.DataFrame(rows, columns=["coin", "day", "x", "y"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    main_name = "mean unusual 2-bar return after a forecast rise of at least 2 points (long)"
    main_thr = "confirm: mean > 0 with t >= 2 and slope check passed; reject: mean < 0 with t <= -2"
    sup_name = "slope of unusual 2-bar return on forecast at signal bar, t >= 2 (day-clustered)"
    reading = ("Cases are the first long bet (forecast rise >= 2 from its lowest level since the last bet, from 0 after flat) "
               "in each 2-bar grid cell of a window with its 2-bar return inside the window, drift is the coin's mean "
               "non-overlapping 2-bar return over all its windows, t's use day-clustered standard errors with a D/(D-1) "
               "correction, and the plan's minimum of 100 cases on 60 days yields 'not observable' when unmet.")

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        mean_v = float(cases["y"].mean()) if n_cases else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": mean_v, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"The plan's minimum of {MIN_CASES} cases on {MIN_DAYS} distinct days is not reached "
                          f"({n_cases} cases on {n_days} days).",
            "reading": reading,
        }

    # ---------- 3. Main measure: mean with day-clustered t ----------
    y = cases["y"].to_numpy(dtype=float)
    x = cases["x"].to_numpy(dtype=float)
    days = cases["day"].to_numpy()
    D = n_days
    mean_y = float(y.mean())
    dev = pd.Series(y - mean_y).groupby(days).sum().to_numpy()
    var_mean = (dev ** 2).sum() / (n_cases ** 2) * (D / (D - 1.0))
    se_mean = float(np.sqrt(var_mean))
    t_mean = float(mean_y / se_mean) if se_mean > 0 else float("nan")

    # ---------- 4. Supporting check: slope, day-clustered t ----------
    xc = x - x.mean()
    sxx = float((xc ** 2).sum())
    if sxx > 0:
        b = float((xc * (y - mean_y)).sum() / sxx)
        a = mean_y - b * x.mean()
        e = y - (a + b * x)
        sc = pd.Series(xc * e).groupby(days).sum().to_numpy()
        var_b = (sc ** 2).sum() / (sxx ** 2) * (D / (D - 1.0))
        se_b = float(np.sqrt(var_b))
        t_b = float(b / se_b) if se_b > 0 else float("nan")
        slope_pass = bool(np.isfinite(t_b) and b > 0 and t_b >= 2.0)
    else:
        b, t_b, slope_pass = None, None, False

    # ---------- 5. Decision ----------
    if np.isfinite(t_mean) and mean_y > 0 and t_mean >= 2.0 and slope_pass:
        status = "confirmed"
        decided = "The mean unusual 2-bar return is positive with t >= 2 and the slope check passes."
    elif np.isfinite(t_mean) and mean_y < 0 and t_mean <= -2.0:
        status = "rejected"
        decided = "The mean unusual 2-bar return is negative with t <= -2."
    else:
        status = "inconclusive"
        if np.isfinite(t_mean) and mean_y > 0 and t_mean >= 2.0:
            decided = "The mean unusual 2-bar return is positive with t >= 2 but the slope check fails."
        else:
            decided = "The t of the mean unusual 2-bar return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_y,
            "statistic": {"name": "t of the mean, cases of one day summed",
                          "value": t_mean if np.isfinite(t_mean) else None},
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": sup_name,
            "value": (t_b if (t_b is not None and np.isfinite(t_b)) else None),
            "passed": slope_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
