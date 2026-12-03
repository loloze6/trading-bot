import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW_DIST = "debug_info.components.ma_dist.last_history_value"

    def in_regime(df):
        return (df["regime_trend"].astype(str) == "falling") & (df["regime_agitation"].astype(str) == "calm")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            if not active.any():
                continue
            if RAW_DIST in df.columns:
                dist = pd.to_numeric(df[RAW_DIST], errors="coerce")
            else:
                dist = pd.Series(np.nan, index=df.index)
            situation = in_regime(df) & dist.notna() & (dist < 0)
            agree = active & situation & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean 5-bar forward return, stronger half minus weaker half (split at median |forecast|)"
    threshold = "confirm: Welch t <= -2 with supporting check passing; reject: Welch t >= +2"
    reading = ("Grid positions 0,5,10,... from each window's first row, cases need close[t+5] inside the window; "
               "the stronger half is |forecast| strictly above the median and the weaker half at or below it; "
               "the coin's normal drift is its mean non-overlapping 5-bar return over all its windows, subtracted per case "
               "before averaging the stronger half; a coin counts toward the 3-coin minimum if it has at least one case; "
               "the plan's minimum counts, when not reached, give 'not observable'.")

    if agreement is None:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases": 0, "stronger half cases": 0, "weaker half cases": 0, "coins": 0},
            "decided_by": "No bar of the record has a non-zero forecast, so no case of the idea exists.",
            "reading": reading,
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are falling-calm bars with the close "
                           "below its SMA200 and a short forecast, so the config does not do what the Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    drift = {}
    cases = []  # (coin, |forecast|, return)
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            reg = in_regime(df).values
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if reg[t] and np.isfinite(fc[t]) and fc[t] < 0:
                    cases.append((coin, abs(float(fc[t])), float(r)))
        drift[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    n_cases = len(cases)
    if n_cases > 0:
        absf = np.array([c[1] for c in cases])
        med = float(np.median(absf))
        strong = [c for c in cases if c[1] > med]
        weak = [c for c in cases if c[1] <= med]
    else:
        strong, weak = [], []
    coins = sorted(set(c[0] for c in cases))
    counts = {
        "grid cases": int(n_cases),
        "stronger half cases": int(len(strong)),
        "weaker half cases": int(len(weak)),
        "coins": int(len(coins)),
    }

    if n_cases < 60 or len(strong) < 30 or len(weak) < 30 or len(coins) < 3:
        missing = []
        if n_cases < 60:
            missing.append(f"{n_cases} grid cases < 60")
        if len(strong) < 30:
            missing.append(f"{len(strong)} stronger-half cases < 30")
        if len(weak) < 30:
            missing.append(f"{len(weak)} weaker-half cases < 30")
        if len(coins) < 3:
            missing.append(f"{len(coins)} coins < 3")
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum counts are not reached: " + "; ".join(missing) + ".",
            "reading": reading,
        }

    rs = np.array([c[2] for c in strong])
    rw = np.array([c[2] for c in weak])
    diff = float(rs.mean() - rw.mean())
    t = stats.ttest_ind(rs, rw, equal_var=False).statistic
    t = float(t) if np.isfinite(t) else None

    excess = np.array([c[2] - drift[c[0]] for c in strong if np.isfinite(drift.get(c[0], np.nan))])
    sup_val = float(excess.mean()) if len(excess) else None
    sup_pass = (sup_val is not None) and (sup_val < 0)

    if t is None:
        status = "inconclusive"
        decided = "The Welch t could not be computed, so neither the confirm nor the reject rule is met."
    elif t <= -2 and sup_pass:
        status = "confirmed"
        decided = "The difference has Welch t <= -2 and the stronger half's mean return minus normal drift is below 0 (confirm rule)."
    elif t >= 2:
        status = "rejected"
        decided = "The difference has Welch t >= +2: closes nearer the mean fall less or rise more (reject rule)."
    elif t <= -2:
        status = "inconclusive"
        decided = "The difference has Welch t <= -2 but the supporting check fails (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The difference's Welch t lies between -2 and +2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": diff,
            "statistic": {"name": "Welch t", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "stronger half mean 5-bar return minus coin's normal 5-bar drift, below 0",
            "value": sup_val,
            "passed": bool(sup_pass),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
