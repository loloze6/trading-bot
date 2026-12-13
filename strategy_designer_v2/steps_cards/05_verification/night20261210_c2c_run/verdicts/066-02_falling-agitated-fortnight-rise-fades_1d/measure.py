import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.rise14_swing.last_history_value"
    MIN_CASES = 30

    # ---------- 1. Situation check: active bars must be 14-day rises (raw > 0), on the short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # fallback where the component is not recorded: its sign is the sign of the 14-day return
            ret14 = close / close.shift(14) - 1.0
            raw = raw.where(raw.notna(), ret14)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of drift-adjusted 5-bar forward return on |forecast|, regime bars with forecast < 0"
    threshold = "confirm: slope t <= -2 with mean drift-adjusted return < 0; reject: slope t >= +2 or mean drift-adjusted return t >= +2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"non-overlapping cases": None, "active bars": int(n_active)},
            "decided_by": ("No active (non-zero forecast) bars in the record." if n_active == 0 else
                           f"Only {agreement:.1%} of active bars are short positions after a positive swing-scaled "
                           f"14-day return, below the 90% required by the plan's situation (rises only, short side)."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    # coin drift: mean 5-bar return over all windows' non-overlapping grids
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(close)
            for i in range(0, n, H):
                if i + H < n:
                    c0, c1 = close[i], close[i + H]
                    if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                        rets.append(c1 / c0 - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys = [], []
    for coin, wins in bars.items():
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (rt[i] == "falling" and ra[i] == "agitated"):
                    continue
                f = fc[i]
                if not (np.isfinite(f) and f < 0):
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                xs.append(abs(f))
                ys.append(c1 / c0 - 1.0 - d)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(y))

    slope = slope_t = None
    mean_adj = mean_t = None
    if n_cases >= 2:
        mean_adj = float(np.mean(y))
        sd = float(np.std(y, ddof=1))
        mean_t = float(mean_adj / (sd / np.sqrt(n_cases))) if sd > 0 else None
    if n_cases >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        slope_t = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    sup_pass = None if mean_adj is None else bool(mean_adj < 0)
    counts = {"non-overlapping cases": n_cases, "active bars": int(n_active)}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Fewer than 30 non-overlapping cases across all coins and windows ({n_cases})."
    elif (slope_t is not None and slope_t >= 2) or (mean_t is not None and mean_t >= 2):
        status = "rejected"
        if slope_t is not None and slope_t >= 2:
            decided = f"Reject: the slope has t = {slope_t:.2f} >= +2 (larger rises followed by larger further rises)."
        else:
            decided = f"Reject: the mean drift-adjusted 5-bar return has t = {mean_t:.2f} >= +2 (rises continue)."
    elif slope_t is not None and slope_t <= -2 and sup_pass:
        status = "confirmed"
        decided = f"Confirm: slope t = {slope_t:.2f} <= -2 and the mean drift-adjusted 5-bar return is below 0."
    else:
        status = "inconclusive"
        if slope_t is not None and slope_t <= -2:
            decided = "Inconclusive: slope t <= -2 but the supporting check (mean drift-adjusted return < 0) fails."
        elif slope_t is None:
            decided = "Inconclusive: the slope's t could not be computed (no spread in forecast size)."
        else:
            decided = f"Inconclusive: slope t = {slope_t:.2f} lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if slope_t is None else {"name": "OLS slope t", "value": slope_t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean drift-adjusted 5-bar return below 0",
            "value": mean_adj,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Regime bars are those with regime_trend 'falling' and regime_agitation 'agitated' at grid positions "
                    "0,5,10,... of each window, the drift is the coin's mean 5-bar return on that grid over all its "
                    "windows, the slope t is the ordinary OLS t, and a reject rule met takes precedence over the confirm rule."),
    }
