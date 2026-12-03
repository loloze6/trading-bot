import numpy as np
import pandas as pd
from scipy import stats

RAW_COL = "debug_info.components.range_top.last_history_value"
H = 5
MIN_CASES = 30


def _raw_position(df):
    """Raw position of the close in its 20-bar high-low range (sign is what matters).
    Uses the recorded raw value; where it is missing, recomputes it from this window's prices."""
    raw = pd.to_numeric(df[RAW_COL], errors="coerce") if RAW_COL in df.columns else pd.Series(np.nan, index=df.index)
    high = pd.to_numeric(df["high"], errors="coerce")
    low = pd.to_numeric(df["low"], errors="coerce")
    close = pd.to_numeric(df["close"], errors="coerce")
    hh = high.rolling(20, min_periods=20).max()
    ll = low.rolling(20, min_periods=20).min()
    rng = hh - ll
    mid = (hh + ll) / 2.0
    recomputed = pd.Series(np.where(rng > 0, 40.0 * (close - mid) / rng, 0.0), index=df.index)
    recomputed[hh.isna() | ll.isna() | close.isna()] = np.nan
    return raw.where(raw.notna(), recomputed)


def _t_mean(x):
    x = np.asarray(x, dtype=float)
    n = len(x)
    if n < 2:
        return None
    sd = np.std(x, ddof=1)
    if not np.isfinite(sd) or sd == 0:
        return None
    return float(np.mean(x) / (sd / np.sqrt(n)))


def measure(bars):
    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win].reset_index(drop=True)
            if len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_position(df)
            active = f.notna() & (f != 0)
            # situation: close above the middle of its 20-day range (raw > 0); expected side: short
            agree = active & (raw > 0) & (f < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean of forecast/10 x (5-bar return - coin's mean 5-bar return) on short grid cases"
    main_threshold = "confirm: mean > 0 with t >= 2 (and supporting difference < 0); reject: mean < 0 with t <= -2"
    sup_name = "mean excess 5-bar return, strongest third minus weakest third by forecast size (Welch)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with the close above "
                           "the middle of its 20-day high-low range, as the plan's situation and side require."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    case_f = []
    case_excess = []
    for coin in sorted(bars.keys()):
        # coin's mean 5-bar return over the non-overlapping grids of all its windows
        grid_rets = []
        per_window = []
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win].reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                per_window.append((f[i], r))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for fv, r in per_window:
            if np.isfinite(fv) and fv < 0:
                case_f.append(fv)
                case_excess.append(r - mu)

    case_f = np.asarray(case_f, dtype=float)
    case_excess = np.asarray(case_excess, dtype=float)
    n_cases = int(len(case_f))
    values = case_f / 10.0 * case_excess

    reading = ("Per case the value is (forecast/10) x (5-bar return minus the coin's mean 5-bar return over the "
               "non-overlapping grids of all its windows); cases are grid bars with forecast < 0 (the record's forecast "
               "is already flat outside choppy calm); thirds are cut by |forecast| after a stable ascending sort with "
               "numpy array_split; the supporting check passes when the strongest-minus-weakest difference of mean "
               "excess returns is below 0, its Welch t reported; fewer than 30 grid cases is read as not observable.")

    mean_val = float(np.mean(values)) if n_cases > 0 else None
    t_val = _t_mean(values) if n_cases > 0 else None

    # supporting check
    sup_diff = None
    sup_t = None
    sup_pass = None
    n_strong = n_weak = 0
    if n_cases >= 3:
        order = np.argsort(np.abs(case_f), kind="stable")
        parts = np.array_split(order, 3)
        weak = case_excess[parts[0]]
        strong = case_excess[parts[-1]]
        n_weak, n_strong = len(weak), len(strong)
        if n_weak > 0 and n_strong > 0:
            sup_diff = float(np.mean(strong) - np.mean(weak))
            sup_pass = bool(sup_diff < 0)
            if n_weak >= 2 and n_strong >= 2:
                tt = stats.ttest_ind(strong, weak, equal_var=False).statistic
                sup_t = float(tt) if np.isfinite(tt) else None

    counts = {"grid cases": n_cases, "strongest third cases": int(n_strong), "weakest third cases": int(n_weak)}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases with a negative forecast, fewer than the plan's minimum of 30."
    elif mean_val is not None and t_val is not None and mean_val > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = ("Confirm rule met: the main measure's mean is above 0 with t >= 2 and the strongest third's "
                       "mean excess return is below the weakest third's.")
        else:
            status = "inconclusive"
            decided = ("The main measure meets the confirm rule (mean > 0, t >= 2) but the supporting check fails "
                       "(strongest minus weakest third not below 0), which the plan calls inconclusive.")
    elif mean_val is not None and t_val is not None and mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "Reject rule met: the main measure's mean is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the main measure's t lies between -2 and 2 (or could not be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": ({"name": "ordinary t of the mean", "value": t_val} if t_val is not None else None),
            "threshold": main_threshold,
        },
        "supporting_check": {
            "name": sup_name + (f" (Welch t {sup_t:.3f})" if sup_t is not None else ""),
            "value": sup_diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
