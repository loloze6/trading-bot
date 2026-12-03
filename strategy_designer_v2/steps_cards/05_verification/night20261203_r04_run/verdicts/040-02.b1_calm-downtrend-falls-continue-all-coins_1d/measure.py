import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.scaled_fall.last_history_value"

    def _prep(df):
        df = df.copy()
        if "timestamp" in df.columns:
            df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            df = df.sort_values("timestamp", kind="mergesort")
        return df.reset_index(drop=True)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = _prep(df)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ret3 = np.full(len(df), np.nan)
            if len(df) > H:
                ret3[H:] = close[H:] / close[:-H] - 1.0
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            # raw value's sign is the 3-day return's sign; recompute from prices where not recorded
            sit_val = np.where(np.isfinite(raw), raw, ret3)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & np.isfinite(sit_val) & (sit_val < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean excess 3-bar decline after forecast < 0 (sign flipped, vs coin's mean 3-bar return)"
    main_thr = "t (days taken together) >= 2 confirms; <= -2 rejects"
    sup_name = "larger-minus-smaller |forecast| half mean excess decline (Welch t)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"independent grid cases": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars after a negative "
                           "3-day scaled return, as the plan's situation (a 3-day fall, short side) requires."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    # coin mean 3-bar return over all its windows (non-overlapping grid)
    coin_mean = {}
    cases = []  # (coin, day, excess_decline, abs_forecast)
    for coin, wins in bars.items():
        all_r = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = _prep(df)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = df["timestamp"].values if "timestamp" in df.columns else np.arange(len(df))
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_r.append(r)
                per_win.append((ts[i], r, fc[i]))
        if not all_r:
            continue
        m = float(np.mean(all_r))
        coin_mean[coin] = m
        for t0, r, f in per_win:
            if np.isfinite(f) and f < 0:
                day = pd.Timestamp(t0).floor("D") if not isinstance(t0, (int, np.integer)) else t0
                cases.append((coin, day, -(r - m), abs(float(f))))

    n_cases = len(cases)
    counts = {"independent grid cases": n_cases}
    if n_cases:
        counts["days"] = int(len(set(c[1] for c in cases)))

    reading = ("Cases are grid bars (positions 0,3,6,... of each window) with forecast < 0 and a close 3 bars later in "
               "the same window; the coin's mean is its mean grid 3-bar return over all windows; the t sums each day's "
               "deviations and takes the ordinary t of those daily sums; the larger half is |forecast| strictly above "
               "the median, the smaller half the rest; fewer than 30 cases gives 'not observable'.")

    sit = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n_cases < 30:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_cases} independent grid cases, below the plan's minimum of 30.",
            "reading": reading,
        }

    ex = np.array([c[2] for c in cases], dtype=float)
    mean_ex = float(np.mean(ex))
    day_sums = pd.Series(ex).groupby([c[1] for c in cases]).sum().values
    nd = len(day_sums)
    t_main = None
    if nd >= 2:
        sd = float(np.std(day_sums, ddof=1))
        if sd > 0:
            t_main = float(np.mean(day_sums) / (sd / np.sqrt(nd)))

    af = np.array([c[3] for c in cases], dtype=float)
    med = float(np.median(af))
    big = ex[af > med]
    small = ex[af <= med]
    diff = None
    t_w = None
    if len(big) >= 1 and len(small) >= 1:
        diff = float(np.mean(big) - np.mean(small))
    if len(big) >= 2 and len(small) >= 2:
        res = stats.ttest_ind(big, small, equal_var=False)
        if np.isfinite(res.statistic):
            t_w = float(res.statistic)
    sup_pass = None if diff is None else bool(diff > 0)
    counts["larger half cases"] = int(len(big))
    counts["smaller half cases"] = int(len(small))

    if t_main is not None and t_main <= -2:
        status = "rejected"
        decided = "The main-measure t is <= -2: a rebound beyond the coin's drift."
    elif mean_ex > 0 and t_w is not None and t_w <= -2:
        status = "rejected"
        decided = "The main measure is positive but the larger-minus-smaller Welch t is <= -2."
    elif t_main is not None and t_main >= 2 and diff is not None and diff > 0:
        status = "confirmed"
        decided = "The main-measure t is >= 2 and the larger-minus-smaller difference is above 0."
    elif t_main is not None and t_main >= 2:
        status = "inconclusive"
        decided = ("The main-measure t is >= 2 but the larger-minus-smaller difference is not above 0, "
                   "so the supporting check fails and neither confirm nor reject applies.")
    else:
        status = "inconclusive"
        decided = "The main-measure t is between -2 and 2 (or undefined) and no reject rule is met."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t_main is None else {"name": "t of the mean, days taken together", "value": t_main},
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": sup_name,
            "value": diff,
            "passed": sup_pass,
            "welch_t": t_w,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
