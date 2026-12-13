import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.giveback.last_history_value"
    MIN_DAYS = 30

    def raw_share(df):
        # Recompute OpenRiseGivebackShareComponent (side rise, cap 1) from prices
        o = df["open"].astype(float).values
        h = df["high"].astype(float).values
        c = df["close"].astype(float).values
        rise = h - o
        with np.errstate(divide="ignore", invalid="ignore"):
            s = np.where(rise > 0, (h - c) / rise, 0.0)
        s = np.clip(np.nan_to_num(s, nan=0.0), 0.0, 1.0)
        if RAW in df.columns:
            rec = pd.to_numeric(df[RAW], errors="coerce").values
            s = np.where(np.isnan(rec), s, rec)
        return s

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            s = raw_share(df)
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & (s > 0) & (f < 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 3-day forward return minus drift on short-forecast size"
    threshold = "confirm: slope < 0 with t <= -2 and supporting mean > 0; reject: slope > 0 with t >= +2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are short bars where the day rose above "
                           "its open and gave back part of the rise (giveback share > 0)"
                           if n_active > 0 else "The forecast is never non-zero, so no active bar matches the situation"),
            "reading": "Situation = giveback share > 0 (recorded raw value, else recomputed from prices) with forecast < 0; regime not checked here.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        cand = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            for i in range(0, len(df) - H, H):
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                grid_rets.append(r)
                if tr[i] == "falling" and ag[i] == "agitated" and np.isfinite(f[i]) and f[i] < 0:
                    cand.append((ts[i].normalize(), -float(f[i]), r))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for day, size, r in cand:
            rows.append({"day": day, "size": size, "ex": r - drift})

    n_cases = len(rows)
    if n_cases > 0:
        d = pd.DataFrame(rows).groupby("day")[["size", "ex"]].sum()
    else:
        d = pd.DataFrame(columns=["size", "ex"])
    n_days = int(len(d))
    counts = {"independent case-days": n_days, "cases (coin-bars)": int(n_cases)}

    slope = None
    tval = None
    if n_days >= 3:
        x = d["size"].values.astype(float)
        y = d["ex"].values.astype(float)
        if np.var(x) > 0:
            res = stats.linregress(x, y)
            slope = float(res.slope)
            tval = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    sup_mean = float(np.mean(-d["ex"].values)) if n_days > 0 else None
    sup_pass = bool(sup_mean is not None and sup_mean > 0)

    reading = ("Cases are regime bars (falling and agitated) with forecast < 0 on each window's 3-bar grid from its "
               "first row; drift is the coin's mean grid 3-bar return over all its windows; cases on the same UTC day "
               "have both their excess returns and their short-forecast sizes (-forecast) summed into one case, and the "
               "supporting mean is taken over these day cases; fewer than 30 case-days is reported as not observable.")

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent case-days, below the plan's minimum of 30."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in forecast size), so neither rule is met."
    elif slope < 0 and tval <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is negative with t <= -2 and the mean short-side excess return is above 0."
        else:
            status = "inconclusive"
            decided = "The slope is negative with t <= -2 but the supporting mean is not above 0."
    elif slope > 0 and tval >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: larger shares given back are followed by larger rises against the drift."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t", "value": tval} if tval is not None else None,
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean 3-day excess return in the short direction",
            "value": sup_mean,
            "passed": sup_pass if sup_mean is not None else None,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
