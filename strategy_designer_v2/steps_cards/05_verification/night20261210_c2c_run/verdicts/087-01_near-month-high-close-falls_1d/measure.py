import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.near_high.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the proximity to the 30-day closing high, 1/(1+gap %).
    # It is graded and defined on every bar where it can be computed (a value in (0, 1]).
    # Expected side: short (the outcome is a fall).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # Recompute the raw value from closes where it is not recorded (inside the window only)
            hi = close.rolling(30, min_periods=30).max()
            gap_pct = (hi - close) / hi * 100.0
            recomputed = 1.0 / (1.0 + gap_pct)
            raw_full = raw.where(raw.notna(), recomputed)
            situation = raw_full.notna() & np.isfinite(raw_full) & (raw_full > 0) & (raw_full <= 1.0 + 1e-9)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "Top-third minus bottom-third mean excess 3-bar return, thirds of |forecast|"
    threshold = "confirm: difference < 0 with Welch t <= -2 (and top-third mean excess < 0); reject: difference > 0 with Welch t >= +2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are short bars where the 30-day closing-high proximity is defined: the config does not do what the Fidelity says."),
            "reading": "The situation is the graded proximity to the 30-day closing high, held wherever it is defined, on the short side.",
        }

    # ---------- 2. Criterion ----------
    cases_abs = []
    cases_ret = []
    cases_coin = []
    coin_rets = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                f = fc[i]
                if np.isfinite(f) and f != 0:
                    cases_abs.append(abs(f))
                    cases_ret.append(r)
                    cases_coin.append(coin)
        coin_rets[coin] = float(np.mean(allr)) if len(allr) > 0 else np.nan

    abs_f = np.array(cases_abs, dtype=float)
    ret = np.array(cases_ret, dtype=float)
    mean_c = np.array([coin_rets[c] for c in cases_coin], dtype=float)
    excess = ret - mean_c
    ok = np.isfinite(excess) & np.isfinite(abs_f)
    abs_f, excess = abs_f[ok], excess[ok]

    order = np.argsort(abs_f, kind="mergesort")
    groups = np.array_split(order, 3) if len(order) > 0 else [np.array([], int)] * 3
    bottom = excess[groups[0]] if len(order) else np.array([])
    top = excess[groups[2]] if len(order) else np.array([])
    n_top, n_bot = int(len(top)), int(len(bottom))
    counts = {"cases in the top third": n_top, "cases in the bottom third": n_bot,
              "cases (non-zero forecast, 3-bar grid)": int(len(excess))}

    reading = ("Thirds are formed by sorting the pooled grid cases by |forecast| (stable order) and splitting into three "
               "near-equal groups; each coin's mean 3-bar return is the mean over all non-overlapping 3-bar grid returns "
               "of all its windows; the minimum of 30 cases per third is applied as 'not observable'.")

    if n_top < 30 or n_bot < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "top-third mean excess 3-bar return < 0", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "Fewer than 30 cases in the top or the bottom third of |forecast|.",
            "reading": reading,
        }

    diff = float(np.mean(top) - np.mean(bottom))
    t = float(stats.ttest_ind(top, bottom, equal_var=False).statistic)
    top_mean = float(np.mean(top))
    check = bool(top_mean < 0)

    if diff < 0 and t <= -2 and check:
        status = "confirmed"
        decided = "The difference (top minus bottom) is negative with Welch t <= -2 and the top third's mean excess return is below 0."
    elif diff > 0 and t >= 2:
        status = "rejected"
        decided = "The difference (top minus bottom) is positive with Welch t >= +2."
    elif diff < 0 and t <= -2 and not check:
        status = "inconclusive"
        decided = "A confirming Welch t whose supporting check fails (top third's mean excess return is not below 0)."
    else:
        status = "inconclusive"
        decided = "The Welch t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": diff,
                         "statistic": {"name": "Welch t", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": "top-third mean excess 3-bar return < 0", "value": top_mean, "passed": check},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
