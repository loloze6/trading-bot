import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    DEPTH_COL = "debug_info.components.depth_below_high.last_history_value"
    MIN_CASES = 100
    MIN_DAYS = 30

    def _prep(df):
        df = df.copy().reset_index(drop=True)
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        for c in ["open", "high", "low", "close", "forecast"]:
            df[c] = pd.to_numeric(df[c], errors="coerce")
        rec = pd.to_numeric(df[DEPTH_COL], errors="coerce") if DEPTH_COL in df.columns \
            else pd.Series(np.nan, index=df.index)
        df["_depth_rec"] = rec
        # Recompute the component from the prices inside the window (used only where it is not recorded).
        hi = df["close"].rolling(30, min_periods=30).max()
        rng = (df["high"] - df["low"]).rolling(30, min_periods=30).mean()
        rc = (hi - df["close"]) / rng
        rc = rc.where(rng > 0)
        df["_depth_calc"] = rc
        return df

    frames = {}
    rec_vals = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = _prep(df)
            frames[(coin, w)] = d
            v = d["_depth_rec"].dropna()
            rec_vals.append(v[v != 0].values)

    # Orientation of the recorded value (fixed from its sign, not from any outcome).
    allrec = np.concatenate(rec_vals) if rec_vals else np.array([])
    sign_rec = -1.0 if (allrec.size > 0 and np.median(allrec) < 0) else 1.0
    for d in frames.values():
        d["_depth"] = d["_depth_rec"].where(d["_depth_rec"].notna(), sign_rec * d["_depth_calc"])
        d["_depth_mag"] = sign_rec * d["_depth"]  # positive = below the 30-bar closing high

    # ---------- Situation check ----------
    n_active = 0
    n_agree = 0
    for d in frames.values():
        act = d["forecast"].notna() & (d["forecast"] != 0)
        n_active += int(act.sum())
        ok = act & (d["_depth_mag"] > 0) & (d["forecast"] < 0)
        n_agree += int(ok.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "day-clustered t of the slope of 5-bar excess return on depth below the 30-bar high"
    threshold = "confirm: slope <= 0 with t <= -2 (and deepest third mean excess < 0); reject: slope > 0 with t >= +2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"non-overlapping cases": None, "distinct days": None},
            "decided_by": ("no active bars in the record" if agreement is None else
                           "fewer than 90% of the active bars are short bars with the close below its 30-bar closing high "
                           "(positive depth), as the plan's situation requires"),
            "reading": "situation = recorded depth (or recomputed from prices where missing) above zero, expected side short; regime not part of this check.",
        }

    # ---------- Criterion ----------
    # Coin drift: mean 5-bar return on the non-overlapping grid over all its windows.
    grid_rows = []
    for (coin, w), d in frames.items():
        c = d["close"].values
        n = len(d)
        for i in range(0, n, H):
            if i + H >= n:
                break
            if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                continue
            r = c[i + H] / c[i] - 1.0
            grid_rows.append({
                "coin": coin, "ret": r,
                "regime": (d.at[i, "regime_trend"] == "choppy") and (d.at[i, "regime_agitation"] == "calm"),
                "depth": d.at[i, "_depth_mag"],
                "day": d.at[i, "timestamp"].floor("D"),
            })
    g = pd.DataFrame(grid_rows)
    if len(g) == 0:
        cases = pd.DataFrame(columns=["ret", "depth", "day", "excess"])
    else:
        drift = g.groupby("coin")["ret"].mean()
        g["excess"] = g["ret"] - g["coin"].map(drift)
        cases = g[g["regime"] & g["depth"].notna() & g["excess"].notna()].copy()

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"non-overlapping cases": n_cases, "distinct days": n_days}
    reading = ("Cases are the bars at positions 0,5,10,... of each window that are choppy-calm per the regime columns, "
               "with depth taken as the recorded component (recomputed from 30 in-window bars where not recorded) oriented "
               "so larger = deeper, the slope's t uses day-clustered errors (residual-weighted deviations summed per day), "
               "and the deepest third is cases with depth at or above the 2/3 quantile.")

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"the plan's minimum of {MIN_CASES} non-overlapping cases over {MIN_DAYS} distinct days is not reached",
            "reading": reading,
        }

    x = cases["depth"].values.astype(float)
    y = cases["excess"].values.astype(float)
    xm, ym = x.mean(), y.mean()
    dx = x - xm
    sxx = float(np.sum(dx ** 2))
    if sxx <= 0:
        slope, t = None, None
    else:
        slope = float(np.sum(dx * (y - ym)) / sxx)
        e = (y - ym) - slope * dx
        sc = pd.Series(dx * e).groupby(cases["day"].values).sum().values
        G = len(sc)
        var = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / sxx ** 2 if G > 1 else np.nan
        se = np.sqrt(var) if np.isfinite(var) else np.nan
        t = float(slope / se) if (se is not None and np.isfinite(se) and se > 0) else None

    q = np.quantile(x, 2.0 / 3.0)
    deep = y[x >= q]
    deep_mean = float(deep.mean()) if deep.size else None
    sup_pass = bool(deep_mean is not None and deep_mean < 0)

    if slope is None or t is None:
        status = "inconclusive"
        decided = "the slope's t could not be computed, so neither the confirm nor the reject rule is met"
    elif slope <= 0 and t <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "the slope is <= 0 with t <= -2 and the deepest third's mean excess return is below 0 (confirm rule)"
        else:
            status = "inconclusive"
            decided = "the slope confirms (<= 0, t <= -2) but the deepest third is not below drift (inconclusive rule)"
    elif slope > 0 and t >= 2:
        status = "rejected"
        decided = "the slope is > 0 with t >= +2 (reject rule)"
    else:
        status = "inconclusive"
        decided = "|t| < 2 (or the slope's sign and t disagree), meeting neither confirm nor reject (inconclusive rule)"

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name,
                         "value": None if slope is None else float(slope),
                         "statistic": None if t is None else {"name": "OLS slope t, cases of one day summed", "value": float(t)},
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess 5-bar return of the deepest third of depth below 0",
                             "value": deep_mean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
