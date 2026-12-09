import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.fall_age.last_history_value"

    # ---------- 1. Situation check ----------
    # Fidelity: the coin's run below its 200-day mean, graded (raw MovingAverageAgeComponent < 0);
    # outcome is a fall, so the expected side is short (forecast < 0).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            active = fc != 0
            n_active += int(active.sum())
            situation = np.where(np.isnan(raw), False, raw < 0)
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90

    threshold_txt = ("confirm: slope t >= 2 with at least 100 grid cases and the oldest third's mean "
                     "excess return below the youngest third's; reject: slope t <= -2")
    main_name = "OLS slope t of 10-day excess return on forecast, falling-regime grid cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "grid cases": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with the coin "
                           "below its 200-day mean (raw fall_age < 0), as the Fidelity's situation and side require."),
            "reading": "Situation taken as raw fall_age < 0 with a short forecast; a bar with the raw value missing counts as outside the situation.",
        }

    # ---------- 2. Criterion ----------
    # coin mean 10-day return over all windows (non-overlapping grid, all bars)
    rows = []
    coin_rets = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            reg = d["regime_trend"].astype(str).values
            n = len(d)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                if reg[t] == "falling" and np.isfinite(fc[t]):
                    rows.append((coin, r, float(fc[t])))
        coin_rets[coin] = float(np.mean(allr)) if allr else np.nan

    cases = [(r - coin_rets[c], f) for c, r, f in rows if np.isfinite(coin_rets.get(c, np.nan))]
    n_cases = len(cases)

    slope = None
    t_val = None
    if n_cases >= 3:
        ex = np.array([c[0] for c in cases])
        fx = np.array([c[1] for c in cases])
        if np.std(fx) > 0:
            lr = stats.linregress(fx, ex)
            slope = float(lr.slope)
            t_val = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        order = np.argsort(fx, kind="mergesort")
        k = n_cases // 3
        if k > 0:
            oldest = ex[order[:k]]          # most negative forecasts = oldest falls
            youngest = ex[order[-k:]]       # least negative forecasts = youngest falls
            sup_val = float(oldest.mean() - youngest.mean())
            sup_pass = bool(sup_val < 0)

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} non-overlapping falling-regime grid cases, below the plan's minimum of 100."
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so neither rule is met."
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more with at least 100 grid cases and the oldest third's mean excess return below the youngest third's."
    elif t_val <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: younger falls are followed by larger falls than older ones."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": t_val} if t_val is not None else None),
                         "threshold": threshold_txt},
        "supporting_check": {"name": "oldest third minus youngest third mean 10-day excess return",
                             "value": sup_val, "passed": sup_pass},
        "counts": {"active bars": int(n_active), "grid cases": int(n_cases)},
        "decided_by": decided,
        "reading": ("Grid cases are the bars at positions 0, 10, 20, ... of each window with regime_trend 'falling' and a 10-bar "
                    "forward close in the window, regressed with their recorded forecast (zero included); the coin's mean is over all "
                    "its grid returns in all windows; thirds are n//3 cases sorted by forecast, the most negative being the oldest."),
    }
