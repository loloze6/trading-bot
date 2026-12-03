import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.gap_closed.last_history_value"
    MIN_CASES = 30

    # ---------- 1. Situation check ----------
    # Fidelity: the situation is the share of the gap from the 10-day low to the 200-day mean
    # closed by the close (a defined share in 0..1); the outcome is a fall, so the side is short.
    # The regime is not part of this check.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            situation = raw.notna() & np.isfinite(raw) & (raw >= -1e-9) & (raw <= 1 + 1e-9)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of excess 5-bar forward return on gap_closed raw share"
    threshold = "slope t <= -2 confirms (with supporting check), t >= +2 rejects, otherwise inconclusive; at least 30 non-overlapping in-regime cases"
    sup_name = "mean excess 5-bar return in the short's direction > 0"
    reading = ("The situation is a recorded gap_closed share in 0..1 on a short forecast; the coin's mean 5-bar return is "
               "taken over each coin's non-overlapping 5-bar grid of all its windows; the regression is pooled over all "
               "coins and windows with an intercept, and the minimum count is the number of in-regime nonzero-forecast "
               "grid cases with a forward return and a share.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"non-overlapping in-regime cases": None},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are short bars with a defined "
                           "gap-closed share, so the config does not trade the plan's situation on its short side."
                           if n_active > 0 else "No bar has a nonzero forecast, so the plan's situation is never traded."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # coin mean 5-bar return over all windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys = [], []
    for coin, wins in bars.items():
        m = coin_mean.get(coin, np.nan)
        if not np.isfinite(m):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = (pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
                   if RAW in df.columns else np.full(len(df), np.nan))
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            for i in range(0, len(c) - H, H):
                if tr[i] != "falling" or ag[i] != "calm":
                    continue
                if not np.isfinite(fc[i]) or fc[i] == 0:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                if not np.isfinite(raw[i]):
                    continue
                xs.append(float(raw[i]))
                ys.append(float(c[i + H] / c[i] - 1.0 - m))

    n = len(xs)
    counts = {"non-overlapping in-regime cases": n}

    slope = None
    t_val = None
    sup_val = None
    sup_pass = None
    if n >= 1:
        sup_val = float(-np.mean(ys))
        sup_pass = bool(sup_val > 0)
    if n >= 3 and np.std(xs) > 0:
        lr = stats.linregress(np.array(xs), np.array(ys))
        slope = float(lr.slope)
        t_val = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t_val} if t_val is not None else None),
            "threshold": threshold}
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} non-overlapping in-regime cases, fewer than the plan's minimum of 30."
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no variation in the share), so it meets neither the confirm nor the reject rule."
    elif t_val <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope's t is -2 or less and the mean excess return in the short's direction is above 0."
        else:
            status = "inconclusive"
            decided = "The slope's t is -2 or less but the supporting check fails, which the plan calls inconclusive."
    elif t_val >= 2:
        status = "rejected"
        decided = "The slope's t is +2 or more: a larger share goes with a larger excess rise."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
