import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    RAW_COL = "debug_info.components.rank_jump.last_history_value"

    # ---------- 1. Situation check ----------
    # Fidelity: the situation is the coin's 1-bar rank (minus 0.5) above the middle (> 0); the side is short.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if RAW_COL in df.columns:
                raw = pd.to_numeric(df[RAW_COL], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(df), np.nan)
            # Fallback for bars without the recorded component: the record's coin_rank feed.
            if "coin_rank" in df.columns:
                cr = pd.to_numeric(df["coin_rank"], errors="coerce").values.astype(float)
                finite = cr[np.isfinite(cr)]
                # The plan describes coin_rank as a share (0..1) minus 0.5; centre it if it is given as a share.
                if finite.size and finite.min() >= 0.0 and finite.max() <= 1.0 and finite.max() > 0.5:
                    cr = cr - 0.5
                raw = np.where(np.isfinite(raw), raw, cr)
            active = fc != 0
            n_active += int(active.sum())
            agree = active & np.isfinite(raw) & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90

    main_name = "mean unusual move per case, short direction, 3 bars"
    threshold = "confirm: mean > 0 with t >= 2 (cases of one day summed); reject: mean < 0 with t <= -2"
    support_name = "mean unusual move of larger-|forecast| half minus smaller half"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the coin's 1-bar rank "
                           "is above the middle with a short forecast, as the Fidelity's situation and side require."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (day, deviation, abs_forecast)
    for coin, wins in bars.items():
        # coin's normal 3-bar drift over all its windows (non-overlapping grid from each window's first row)
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").values
            n = len(df)

            # bets on the short side: a rise of |forecast| of at least the band from its lowest level since last bet
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            for i in range(n):
                if fc[i] < 0:
                    m = -fc[i]
                    if m - low >= BAND:
                        bet[i] = True
                        low = m
                    else:
                        low = min(low, m)
                else:
                    low = 0.0

            # one case per non-overlapping 3-bar grid cell: the first bet in the cell
            for start in range(0, n, H):
                idx = None
                for i in range(start, min(start + H, n)):
                    if bet[i]:
                        idx = i
                        break
                if idx is None or idx + H >= n:
                    continue
                if not (np.isfinite(c[idx]) and np.isfinite(c[idx + H]) and c[idx] > 0):
                    continue
                r = c[idx + H] / c[idx] - 1.0
                dev = -(r - drift)
                cases.append((days[idx], dev, abs(fc[idx])))

    n_cases = len(cases)
    if n_cases:
        cdf = pd.DataFrame(cases, columns=["day", "dev", "absf"])
        n_days = int(cdf["day"].nunique())
    else:
        cdf = pd.DataFrame(columns=["day", "dev", "absf"])
        n_days = 0

    mean_dev = float(cdf["dev"].mean()) if n_cases else None
    t_val = None
    if n_days >= 2:
        daily = cdf.groupby("day")["dev"].sum().values.astype(float)
        sd = float(np.std(daily, ddof=1))
        if sd > 0:
            t_val = float(np.mean(daily) / (sd / np.sqrt(len(daily))))

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases:
        med = float(cdf["absf"].median())
        big = cdf.loc[cdf["absf"] > med, "dev"]
        small = cdf.loc[cdf["absf"] <= med, "dev"]
        if len(big) and len(small):
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"cases": n_cases, "distinct days carrying cases": n_days}
    statistic = {"name": "t of the mean (cases of one day summed)", "value": t_val} if t_val is not None else None

    if n_days < 100:
        status = "not observable"
        decided = "Fewer than 100 distinct days carry cases, the plan's minimum count."
    elif t_val is None or mean_dev is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_dev > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = ("The mean unusual move is positive with t >= 2 and the larger-forecast half shows "
                       "a larger unusual move than the smaller half.")
        else:
            status = "inconclusive"
            decided = "t >= 2 but the larger-forecast half does not show the larger unusual move."
    elif mean_dev < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2: the coin keeps rising after its place jumps."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean), meeting neither confirm nor reject."

    reading = ("A case is the first short bet (a rise of |forecast| of at least 2 points from its lowest level since "
               "the last bet, reset at flat) in each 3-bar grid cell counted from each window's first row, the drift "
               "is the coin's mean 3-bar return on that grid over all its windows, the value is the mean per case while "
               "t uses day-summed deviations, the larger half is |forecast| strictly above the median, and the plan's "
               "100-day minimum is treated as the minimum count giving 'not observable'.")

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_dev, "statistic": statistic, "threshold": threshold},
        "supporting_check": {"name": support_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
