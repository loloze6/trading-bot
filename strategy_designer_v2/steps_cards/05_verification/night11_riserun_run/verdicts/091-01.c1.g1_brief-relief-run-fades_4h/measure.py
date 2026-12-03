import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 18
    BAND = 2.0
    RUN_COL = "debug_info.components.run.last_history_value"

    def to_time(s):
        if np.issubdtype(s.dtype, np.number):
            mx = float(np.nanmax(s.values)) if len(s) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def wkey(w):
        try:
            return int(str(w).lstrip("w"))
        except Exception:
            return 10 ** 9

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            run = (pd.to_numeric(df[RUN_COL], errors="coerce").values
                   if RUN_COL in df.columns else np.full(len(df), np.nan))
            regime = df["regime"].astype(str).values
            prev = np.concatenate([[np.nan], close[:-1]])
            down_close = np.where(np.isnan(prev), False, close < prev)
            situation = (regime == "mean_reversion") & (np.nan_to_num(run, nan=0.0) >= 1) & down_close
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "mean unusual 18-bar move in the short direction per case"
    main_thr = "confirm: mean > 0 with day-clustered t >= 2 (and brief-minus-long difference > 0); reject: mean < 0 with t <= -2"
    sup_name = "mean unusual move, runs <= 2 minus runs 3-4 (Welch t)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars of the plan's situation "
                           "(a down close ending an up run, run >= 1, in the falling calm regime)."),
            "reading": ("The situation is read as regime 'mean_reversion' (the detector's falling-calm profile and break rule), "
                        "run.last_history_value >= 1 and a close below the previous close in the same window, on the short side."),
        }

    # ---------- cases ----------
    vals, runs, days = [], [], []
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 18-bar returns over all windows of the coin
        grid_rets = []
        for w in sorted(wins.keys(), key=wkey):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w in sorted(wins.keys(), key=wkey):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            run = (pd.to_numeric(df[RUN_COL], errors="coerce").values
                   if RUN_COL in df.columns else np.full(len(df), np.nan))
            ts = to_time(df["timestamp"])
            ts_days = ts.dt.floor("D").astype(str).values if hasattr(ts, "dt") else pd.Series(ts).dt.floor("D").astype(str).values
            ref = 0.0
            used_cells = set()
            for t in range(len(fc)):
                f = fc[t]
                if f >= 0:
                    ref = 0.0
                    continue
                m = -f
                if m - ref >= BAND:
                    ref = m
                    cell = t // H
                    if cell in used_cells:
                        continue
                    used_cells.add(cell)
                    if t + H >= len(c):
                        continue
                    if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                        continue
                    r = c[t + H] / c[t] - 1.0
                    vals.append(-(r - drift))
                    runs.append(run[t])
                    days.append(ts_days[t])
                else:
                    ref = min(ref, m)

    vals = np.asarray(vals, dtype=float)
    runs = np.asarray(runs, dtype=float)
    days = np.asarray(days, dtype=object)
    n_cases = int(len(vals))
    n_days = int(len(set(days.tolist()))) if n_cases else 0

    mean = float(np.mean(vals)) if n_cases else None
    t_main = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(vals - mean).groupby(pd.Series(days)).sum().values
        var_mean = (n_days / (n_days - 1)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
        if var_mean > 0:
            t_main = float(mean / np.sqrt(var_mean))

    short_g = vals[np.isfinite(runs) & (runs <= 2)]
    long_g = vals[np.isfinite(runs) & (runs >= 3) & (runs <= 4)]
    n_s, n_l = int(len(short_g)), int(len(long_g))
    diff, t_w = None, None
    if n_s >= 2 and n_l >= 2:
        diff = float(np.mean(short_g) - np.mean(long_g))
        tw = stats.ttest_ind(short_g, long_g, equal_var=False).statistic
        t_w = float(tw) if np.isfinite(tw) else None

    counts = {"cases": n_cases, "distinct days": n_days,
              "cases after runs of 1-2 bars": n_s, "cases after runs of 3-4 bars": n_l}
    sup_passed = (diff > 0) if diff is not None else None

    reading = ("A case is a short bet (forecast magnitude rising by >= 2 from its lowest level since the last bet), "
               "the first one per 18-bar grid cell of each window; the day-clustered t sums deviations per UTC day of "
               "the signal bar with a D/(D-1) correction; groups use run.last_history_value at the signal bar "
               "(<= 2 versus 3-4); minimum counts not reached give 'not observable'.")

    if n_cases < 100 or n_days < 30 or n_s < 30 or n_l < 30:
        status = "not observable"
        miss = []
        if n_cases < 100: miss.append("fewer than 100 cases")
        if n_days < 30: miss.append("fewer than 30 distinct days")
        if n_s < 30: miss.append("fewer than 30 cases after runs of 1-2 bars")
        if n_l < 30: miss.append("fewer than 30 cases after runs of 3-4 bars")
        decided = "Minimum count not reached: " + ", ".join(miss) + "."
    else:
        main_conf = mean is not None and t_main is not None and mean > 0 and t_main >= 2
        main_rej = mean is not None and t_main is not None and mean < 0 and t_main <= -2
        diff_rej = t_w is not None and t_w <= -2
        if main_rej or diff_rej:
            status = "rejected"
            decided = ("Reject: the main mean is below 0 with t <= -2." if main_rej else
                       "Reject: the brief-minus-long difference has Welch t <= -2.")
        elif main_conf and diff is not None and diff > 0:
            status = "confirmed"
            decided = "Confirm: the main mean is above 0 with t >= 2 and the brief-minus-long difference is above 0."
        else:
            status = "inconclusive"
            decided = ("Inconclusive: the main mean meets the confirm rule but the difference is at or below 0 with Welch t above -2."
                       if main_conf else
                       "Inconclusive: the main t is between -2 and 2 (or not computable) and no reject rule is met.")

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": ({"name": "t of the mean, cases of a day taken together", "value": t_main}
                                       if t_main is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_passed,
                             "welch_t": t_w} if True else None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
