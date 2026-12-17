import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    RAW = "debug_info.components.break.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            active = f != 0
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            reg = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            # situation: touches >= 3 (detector's decision "mean_reversion") and the close sits below the level (depth > 0)
            situ = (reg == "mean_reversion") & np.isfinite(raw) & (np.nan_to_num(raw, nan=0.0) > 0)
            agree = active & situ & (f < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    threshold_txt = "confirm: mean unusual fall > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "mean unusual 10-bar fall per short case", "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": ("The active (non-zero forecast) bars are not, at 90 % or more, short bars where the "
                           "detector found a level of 3+ swing lows and the close sits below it (break depth > 0)"
                           if n_active > 0 else "The forecast is never active, so no bar shows the plan's situation"),
            "reading": "Situation read as regime == 'mean_reversion' (touches >= 3) with a positive raw break depth and a negative forecast.",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (coin, day, ret, size)
    for coin, wins in bars.items():
        # coin's mean 10-bar return over all windows (non-overlapping grid)
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").values
            n = len(df)
            # short bets: a rise of the short forecast's size of >= 2 from its lowest level since the last bet
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                mag = -f[i] if f[i] < 0 else 0.0
                if mag <= 0:
                    ref = 0.0
                    continue
                if mag - ref >= BAND - 1e-12:
                    bet[i] = True
                    ref = mag
                else:
                    ref = min(ref, mag)
            # once per non-overlapping 10-bar grid cell: the first bet in the cell
            for start in range(0, n, H):
                idx = np.where(bet[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                unusual_fall = -(r - drift)
                cases.append((coin, pd.Timestamp(ts[t]), float(unusual_fall), float(abs(f[t]))))

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["coin", "day", "dev", "size"])
        n_days = int(cdf["day"].nunique())
    else:
        cdf = pd.DataFrame(columns=["coin", "day", "dev", "size"])
        n_days = 0

    reading = ("Situation read as regime == 'mean_reversion' (touches >= 3) with a positive raw break depth and a negative "
               "forecast; a case is the first short bet (rise of >= 2 in short forecast size from its low since the last bet) "
               "in each 10-bar grid cell from each window's first row, cases without 10 later bars in the window are dropped, "
               "the t is the mean over its standard error of the per-day summed deviations, the halves split as size > median "
               "vs size <= median of |forecast| at the case, no extra calm filter is applied (the forecast is already 0 outside "
               "calm), and fewer than 30 cases or 30 days gives 'not observable'.")

    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    if n_cases < 30 or n_days < 30:
        mean_dev = float(cdf["dev"].mean()) if n_cases > 0 else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": "mean unusual 10-bar fall per short case", "value": mean_dev,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum of 30 cases on 30 distinct days is not reached.",
            "reading": reading,
        }

    mean_dev = float(cdf["dev"].mean())
    day_sums = cdf.groupby("day")["dev"].sum().values
    D = len(day_sums)
    sd = float(np.std(day_sums, ddof=1)) if D > 1 else 0.0
    t_stat = float(np.mean(day_sums) / (sd / np.sqrt(D))) if sd > 0 else 0.0

    med = float(cdf["size"].median())
    large = cdf.loc[cdf["size"] > med, "dev"]
    small = cdf.loc[cdf["size"] <= med, "dev"]
    if len(large) > 0 and len(small) > 0:
        diff = float(large.mean() - small.mean())
        check_pass = bool(diff > 0)
    else:
        diff = None
        check_pass = False

    if mean_dev > 0 and t_stat >= 2:
        if check_pass:
            status = "confirmed"
            decided = "The mean unusual fall is above 0 with t >= 2 and the larger-forecast half falls more than the smaller half."
        else:
            status = "inconclusive"
            decided = "The mean unusual fall meets the confirm rule but the supporting check fails, which the plan calls inconclusive."
    elif mean_dev < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean unusual fall is below 0 with t <= -2: the coin rebounds beyond its drift after the break."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": "mean unusual 10-bar fall per short case", "value": mean_dev,
                         "statistic": {"name": "t of the mean, cases of one day summed", "value": t_stat},
                         "threshold": threshold_txt},
        "supporting_check": {"name": "mean unusual fall, larger-forecast half minus smaller half",
                             "value": diff, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
