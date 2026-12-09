import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 28
    FD_RAW = "debug_info.components.fall_depth.last_history_value"
    FS_RAW = "debug_info.components.fall_smoothness.last_history_value"
    FS_POST = "debug_info.components.fall_smoothness.post_pipeline_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce").values
            fd = pd.to_numeric(d[FD_RAW], errors="coerce") if FD_RAW in d.columns else pd.Series(np.nan, index=d.index)
            fs = pd.to_numeric(d[FS_RAW], errors="coerce") if FS_RAW in d.columns else pd.Series(np.nan, index=d.index)
            for i in range(len(d)):
                f = fc.iloc[i]
                if pd.isna(f) or f == 0:
                    continue
                n_active += 1
                v = fd.iloc[i]
                if pd.isna(v):
                    v = fs.iloc[i]
                if pd.isna(v):
                    # recompute the 28-day return from prices, inside the window
                    if i - H >= 0 and np.isfinite(close[i]) and np.isfinite(close[i - H]) and close[i - H] > 0:
                        v = close[i] / close[i - H] - 1.0
                    else:
                        v = np.nan
                fell = (not pd.isna(v)) and v < 0
                if fell and f < 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed_sit = bool(n_active > 0 and agreement >= 0.9)

    main_name = "mean of (28-bar return minus coin's mean 28-bar return) x -forecast/10 on grid bars with forecast <= -2"
    main_thr = "confirm: positive with t >= 2 (and check passes); reject: negative with t <= -2"
    sup_name = "mean excess 28-bar return, more-spread half minus less-spread half (split at median fall_smoothness post_pipeline_value)"

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "independent case-days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars after a net 28-day fall "
                           "(fall_depth raw value below 0), the situation and side the plan's Fidelity names."),
            "reading": "The situation is read as a net 28-day fall (raw fall_depth < 0) with the expected side short (forecast < 0).",
        }

    # ---------- 2. Criterion ----------
    grid_rows = []  # all grid returns, for coin means
    cases = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            fsp = pd.to_numeric(d[FS_POST], errors="coerce").values if FS_POST in d.columns else np.full(len(d), np.nan)
            for i in range(0, len(d), H):
                j = i + H
                if j >= len(d):
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[j]) and close[i] > 0):
                    continue
                r = close[j] / close[i] - 1.0
                grid_rows.append((coin, r))
                if np.isfinite(fc[i]) and fc[i] <= -2:
                    cases.append({"coin": coin, "day": ts.iloc[i].floor("D"), "r": r,
                                  "f": fc[i], "fs": fsp[i]})

    coin_mean = {}
    if grid_rows:
        g = pd.DataFrame(grid_rows, columns=["coin", "r"])
        coin_mean = g.groupby("coin")["r"].mean().to_dict()

    c = pd.DataFrame(cases, columns=["coin", "day", "r", "f", "fs"])
    if len(c):
        c["ex"] = c["r"] - c["coin"].map(coin_mean)
        c["val"] = c["ex"] * (-c["f"] / 10.0)
    n_cases = int(len(c))
    n_days = int(c["day"].nunique()) if n_cases else 0

    mean_val = None
    t_val = None
    if n_cases > 0:
        mean_val = float(c["val"].mean())
        dev = c["val"] - mean_val
        per_day = dev.groupby(c["day"]).sum().values
        G = len(per_day)
        if G > 1:
            se = np.sqrt(np.sum(per_day ** 2) * G / (G - 1)) / n_cases
            t_val = float(mean_val / se) if se > 0 else None

    # supporting check
    sup_val = None
    sup_t = None
    sup_pass = None
    if n_cases > 0:
        cs = c.dropna(subset=["fs", "ex"])
        if len(cs) > 0:
            med = cs["fs"].median()
            more = cs.loc[cs["fs"] < med, "ex"].values   # more negative = losses more spread
            less = cs.loc[cs["fs"] >= med, "ex"].values
            if len(more) >= 2 and len(less) >= 2:
                sup_val = float(np.mean(more) - np.mean(less))
                tt = stats.ttest_ind(more, less, equal_var=False)
                sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
                sup_pass = bool(sup_val < 0 and sup_t is not None and sup_t <= -1)
            else:
                sup_pass = False
        else:
            sup_pass = False

    counts = {"independent case-days": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided = f"The plan's minimum of 30 independent case-days is not reached ({n_days})."
    elif mean_val is not None and t_val is not None and mean_val > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main measure is positive with t >= 2 and the supporting check passes (difference < 0, t <= -1)."
        else:
            status = "inconclusive"
            decided = "A main t >= 2 with a failed supporting check is inconclusive."
    elif mean_val is not None and t_val is not None and mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "The main measure is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_val,
                         "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val}
                                       if t_val is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("The main t uses the mean over cases with deviations summed per UTC day (day-clustered standard error), "
                    "the coin's mean 28-bar return is the mean over its non-overlapping grid returns in all windows, and the "
                    "more-spread half is the cases with fall_smoothness post_pipeline_value strictly below the median "
                    "(more negative), with an unweighted excess-return difference tested by Welch t over cases."),
    }
