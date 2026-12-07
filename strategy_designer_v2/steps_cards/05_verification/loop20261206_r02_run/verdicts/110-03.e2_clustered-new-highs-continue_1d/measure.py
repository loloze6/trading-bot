import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.high_cluster.last_history_value"
    CNT_WIN, CNT_PER = 20, 60

    def recompute_count(close, i):
        # Days among the 20 before bar i (i-20..i-1) whose close beat every close of the 60 days before it.
        if i - CNT_WIN - CNT_PER < 0:
            return np.nan
        c = 0
        for j in range(i - CNT_WIN, i):
            prev = close[j - CNT_PER:j]
            if len(prev) < CNT_PER or np.any(np.isnan(prev)) or np.isnan(close[j]):
                return np.nan
            if close[j] > np.max(prev):
                c += 1
        return float(c)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(df), np.nan)
            for i in range(len(df)):
                f = fc[i]
                if np.isnan(f) or f == 0:
                    continue
                n_active += 1
                r = raw[i]
                if np.isnan(r):
                    r = recompute_count(close, i)
                if not np.isnan(r) and r > 0 and f > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of excess 10-bar forward return on forecast (rising-calm grid cases, pooled)"
    threshold = "confirm if slope t >= 2 and mean excess return of forecast>0 cases > 0; reject if slope t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars with at least one new "
                           "60-day closing high among the prior 20 days, as the Fidelity's situation requires"
                           if n_active > 0 else "No bar has a non-zero forecast, so the config never takes the plan's situation"),
            "reading": "Situation taken as a raw PriorBreakoutCloseCount above 0 with a positive forecast; raw values missing are recomputed from the window's closes.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if np.isnan(c0) or np.isnan(c1) or c0 == 0:
                    continue
                rows.append({
                    "coin": coin,
                    "ret": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "regime": (tr[i] == "rising") and (ag[i] == "calm"),
                })
    g = pd.DataFrame(rows, columns=["coin", "ret", "fc", "regime"])
    if len(g) > 0:
        hold = g.groupby("coin")["ret"].mean()
        g["excess"] = g["ret"] - g["coin"].map(hold)
    else:
        g["excess"] = []
    cases = g[g["regime"].astype(bool)].dropna(subset=["fc", "excess"])
    n_cases = int(len(cases))
    pos = cases[cases["fc"] > 0]
    n_pos = int(len(pos))

    slope = None
    t_slope = None
    if n_cases >= 3 and np.nanstd(cases["fc"].to_numpy()) > 0:
        lr = stats.linregress(cases["fc"].to_numpy(dtype=float), cases["excess"].to_numpy(dtype=float))
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    sup_mean = float(pos["excess"].mean()) if n_pos > 0 else None
    sup_pass = (sup_mean > 0) if sup_mean is not None else None

    counts = {"grid cases in the regime": n_cases, "grid cases with forecast > 0": n_pos}

    if n_cases < 100:
        status = "not observable"
        decided = f"Fewer than 100 grid cases in the rising-calm regime ({n_cases})."
    elif n_pos < 40:
        status = "not observable"
        decided = f"Fewer than 40 grid cases with forecast > 0 in the regime ({n_pos})."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation of the forecast), so neither rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return of forecast > 0 cases is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "A positive slope with t of 2 or more but a non-positive supporting check is inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": threshold,
        },
        "supporting_check": {"name": "mean excess 10-bar return of forecast > 0 cases", "value": sup_mean,
                             "passed": None if sup_pass is None else bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Grid is bars 0,10,20,... of each window with a full 10-bar forward return inside the window; "
                    "holding is each coin's mean grid return over all its windows (all regimes); cases are grid bars whose "
                    "regime_trend is rising and regime_agitation is calm; the slope t is the ordinary OLS t; the plan's "
                    "minimum counts, if missed, give 'not observable'."),
    }
