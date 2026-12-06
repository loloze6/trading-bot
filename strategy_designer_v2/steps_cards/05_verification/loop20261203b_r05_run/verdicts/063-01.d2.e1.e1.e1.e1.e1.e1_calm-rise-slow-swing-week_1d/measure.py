import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.swing_rise.last_history_value"
    MIN_CASES = 30

    def _raw_from_prices(close):
        # MeanAbsScaledReturn: 5-bar return / mean |5-bar return| over the last 60 bars (within the window)
        r5 = close / close.shift(5) - 1.0
        base = r5.abs().rolling(60, min_periods=60).mean()
        out = r5 / base
        out[(base == 0) | base.isna()] = np.nan
        return out

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            recomputed = _raw_from_prices(close)
            raw = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: a 5-day rise in usual swings (raw > 0); expected side: long (forecast > 0)
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 10-bar excess return on forecast (cases forecast > 0, non-overlapping 10-bar grid)"
    main_threshold = "confirm: slope > 0 with t >= 2 and top-minus-bottom third > 0; reject: slope < 0 with t <= -2"
    sup_name = "mean excess return, top third of cases by forecast minus bottom third"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": None,
            "counts": {"cases with forecast above 0": None},
            "decided_by": (
                "Fewer than 90% of active bars are bars where the swing-scaled 5-day return is positive with a long "
                "forecast, so the config does not trade the plan's situation (rises only, long side)."
                if n_active > 0 else "The record has no active bar, so the config's forecast never trades the plan's situation."
            ),
            "reading": "Situation taken as the raw MeanAbsScaledReturn value > 0 (a 5-day rise) with a long forecast; regime not checked here.",
        }

    # ---------------- 2. criterion ----------------
    # coin mean 10-bar return over all windows, on each window's non-overlapping grid
    coin_mean = {}
    grid_rows = []
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                rets.append(r)
                grid_rows.append((coin, r, fc[p], ts.iloc[p].normalize()))
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    cases = [(coin, r - coin_mean[coin], f, d) for coin, r, f, d in grid_rows
             if np.isfinite(f) and f > 0 and np.isfinite(coin_mean[coin])]
    n_cases = len(cases)
    n_days = len(set(c[3] for c in cases))
    counts = {"cases with forecast above 0": n_cases, "days the cases fall on": n_days}

    reading = ("Situation taken as raw swing_rise > 0 with a long forecast; the coin's mean 10-bar return is taken on the "
               "same non-overlapping grid of all its windows; the slope is OLS with an intercept and its t uses a "
               "day-clustered standard error (sum over days of the summed x-deviation times residual, squared, without "
               "small-sample correction); top and bottom thirds are the floor(n/3) cases with the highest and lowest "
               "forecast; the plan's fewer-than-30-cases rule is reported as not observable.")

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_cases} cases with forecast above 0, fewer than the plan's minimum of 30.",
            "reading": reading,
        }

    y = np.array([c[1] for c in cases], dtype=float)
    x = np.array([c[2] for c in cases], dtype=float)
    days = np.array([c[3] for c in cases])

    xc = x - x.mean()
    sxx = float(np.sum(xc ** 2))
    if sxx > 0:
        slope = float(np.sum(xc * (y - y.mean())) / sxx)
        intercept = y.mean() - slope * x.mean()
        resid = y - intercept - slope * x
        s = pd.Series(xc * resid).groupby(pd.Series(days)).sum()
        var = float(np.sum(s.to_numpy() ** 2)) / sxx ** 2
        t = float(slope / np.sqrt(var)) if var > 0 else float("nan")
    else:
        slope, t = float("nan"), float("nan")

    order = np.argsort(x, kind="mergesort")
    k = n_cases // 3
    if k > 0:
        bottom = y[order[:k]].mean()
        top = y[order[-k:]].mean()
        sup_val = float(top - bottom)
        sup_pass = bool(sup_val > 0)
    else:
        sup_val, sup_pass = None, None

    if np.isfinite(t) and slope > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the top third beats the bottom third: the plan's confirm rule."
    elif np.isfinite(t) and slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: the plan's reject rule."
    elif np.isfinite(t) and slope > 0 and t >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the top-minus-bottom-third check fails: inconclusive by the plan."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (or cannot be computed): inconclusive by the plan."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": float(slope) if np.isfinite(slope) else None,
            "statistic": {"name": "t of the OLS slope, cases summed per day (day-clustered)",
                          "value": float(t) if np.isfinite(t) else None},
            "threshold": main_threshold,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
