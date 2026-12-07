import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.scaled_rally.last_history_value"

    # ---------- 1. Situation check: active bars should be bars where the raw scaled
    # 3-day return is positive (a rise), held on the long side.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float)
            high = df["high"].astype(float)
            low = df["low"].astype(float)
            # fallback recomputation where the component was not recorded
            ret3 = close / close.shift(3) - 1.0
            base = ((high - low) / close).rolling(30, min_periods=30).mean()
            recomputed = ret3 / base.replace(0.0, np.nan)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            n_active += int(active.sum())
            agree = active & (fc > 0) & (raw > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)
    main_name = "mean excess 3-day forward return of grid cases (forecast > 0, rising agitated)"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading = ("Situation bars are bars whose recorded raw scaled 3-day return is above 0 (recomputed from prices where not recorded) with a positive forecast; "
               "cases are grid bars (positions 0,3,6,... of each window) with forecast > 0, regime_trend 'rising' and regime_agitation 'agitated', and a 3-bar forward return inside the window; "
               "the coin's mean 3-day return is the mean over all its windows' grid bars; the t is mean over a day-clustered standard error "
               "(deviations from the mean summed per UTC day, with a G/(G-1) correction); the slope is the OLS slope of excess return on the forecast value.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are long bars after a positive range-scaled "
                           "3-day return, so the config does not do what the plan's situation (only rises, long) says."),
            "reading": reading,
        }

    # ---------- 2. Criterion
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[i]
                if (np.isfinite(f) and f > 0 and trend[i] == "rising" and agit[i] == "agitated"):
                    coin_cases.append((r, float(f), ts.iloc[i].floor("D")))
        if len(grid_rets) == 0:
            continue
        mean_coin = float(np.mean(grid_rets))
        for r, f, d in coin_cases:
            case_rows.append((r - mean_coin, f, d))

    n_cases = len(case_rows)
    days = sorted(set(d for _, _, d in case_rows))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = None
    t = None
    slope = None
    if n_cases > 0:
        x = np.array([e for e, _, _ in case_rows], dtype=float)
        f = np.array([fv for _, fv, _ in case_rows], dtype=float)
        d = pd.Series([dd for _, _, dd in case_rows])
        mean_ex = float(np.mean(x))
        dev = pd.Series(x - mean_ex).groupby(d.values).sum().values
        G = len(dev)
        if G >= 2:
            var = (G / (G - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t = float(mean_ex / se) if se > 0 else None
        if n_cases >= 2 and np.var(f) > 0:
            fc_c = f - f.mean()
            slope = float(np.sum(fc_c * (x - mean_ex)) / np.sum(fc_c ** 2))

    slope_pass = None if slope is None else bool(slope > 0)
    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": {"name": "t of the mean, cases of one day summed", "value": t} if t is not None else None,
        "threshold": threshold,
    }
    supp = {"name": "OLS slope of excess 3-day return on forecast", "value": slope, "passed": slope_pass}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = (f"Minimum count not reached: {n_cases} cases on {n_days} distinct days, "
                   "the plan needs at least 30 cases and 30 distinct days.")
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t >= 2 and slope_pass:
        status = "confirmed"
        decided = "Confirm rule met: mean excess 3-day return positive with t >= 2 and slope on the forecast above 0."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "Reject rule met: mean excess 3-day return negative with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: t >= 2 but the slope on the forecast is at or below 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
