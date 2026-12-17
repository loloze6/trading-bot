import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    BAND = 2.0
    RAW = "debug_info.components.broken_low.last_history_value"

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = _num(df["forecast"]).fillna(0.0).values
            if RAW in df.columns:
                raw = _num(df[RAW]).values
            else:
                raw = np.full(len(df), np.nan)
            reg = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            active = f != 0
            # situation: close under a broken swing low (raw proximity N/(1+D) recorded and > 0)
            # with N >= 3 (the touch-count rule, whose decision is the detector's 'trending' slot)
            situ = np.isfinite(raw) & (raw > 0) & (reg == "trending")
            agree = active & situ & (f < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean drift-adjusted 20-day short return per case"
    main_thr = "t >= 2 confirms (with slope t >= 2); t <= -2 rejects"
    sup_name = "slope of drift-adjusted short return on forecast size at signal"
    reading = ("Situation bars are bars with a recorded positive broken_low raw value (close under a broken swing low) "
               "on which the detector's touch-count regime ('trending', N >= 3) is active, side short; a case is the "
               "first short bet (forecast magnitude rising >= 2 points from its low since the last bet) in each "
               "20-bar grid cell of a window, its size is |forecast| at the signal, the drift is the coin's mean "
               "non-overlapping 20-bar return over all its windows, the main t pools same-day deviations, and the "
               "slope t is the ordinary least-squares t.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars under a broken swing low "
                           "with 3 or more swing lows within 2 %, so the config does not do what the Fidelity says."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # coin drift: mean non-overlapping 20-bar return over all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = _num(df["close"]).values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, short_adj_return, size)
    for coin, wins in bars.items():
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = _num(df["forecast"]).values
            c = _num(df["close"]).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").values
            n = len(df)
            side = 0
            ref = 0.0
            taken_cells = set()
            for t in range(n):
                ft = f[t]
                if not np.isfinite(ft) or ft == 0:
                    side, ref = 0, 0.0
                    continue
                s = 1 if ft > 0 else -1
                a = abs(ft)
                bet = False
                if s != side:
                    side, ref = s, 0.0
                if a - ref >= BAND:
                    bet = True
                    ref = a
                else:
                    ref = min(ref, a)
                if not bet or s != -1:
                    continue
                cell = t // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                cases.append((days[t], -(r - d), a))

    n_cases = len(cases)
    n_days = len(set(x[0] for x in cases))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_val = None
    t_main = None
    slope_val = None
    t_slope = None
    if n_cases > 0:
        x = np.array([v[1] for v in cases], dtype=float)
        sz = np.array([v[2] for v in cases], dtype=float)
        dd = pd.Series([v[0] for v in cases])
        mean_val = float(x.mean())
        dev = pd.Series(x - mean_val).groupby(dd.values).sum().values
        G = len(dev)
        if G > 1:
            var_mean = (G / (G - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
            if var_mean > 0:
                t_main = float(mean_val / np.sqrt(var_mean))
        if n_cases > 2 and np.std(sz) > 0:
            lr = stats.linregress(sz, x)
            slope_val = float(lr.slope)
            if lr.stderr and lr.stderr > 0:
                t_slope = float(lr.slope / lr.stderr)

    main = {"name": main_name, "value": mean_val,
            "statistic": ({"name": "t of the mean, same-day cases pooled", "value": t_main}
                          if t_main is not None else None),
            "threshold": main_thr}
    sup_pass = (t_slope is not None and slope_val is not None and slope_val > 0 and t_slope >= 2)
    sup = {"name": sup_name, "value": t_slope, "passed": (sup_pass if t_slope is not None else None)}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = "The plan's minimum of 30 cases on at least 30 distinct days is not reached."
    elif (t_main is not None and t_main <= -2) or (t_slope is not None and t_slope <= -2):
        status = "rejected"
        decided = ("Reject rule met: the mean drift-adjusted short return has t <= -2 or the slope on size has t <= -2.")
    elif t_main is not None and t_main >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: the mean drift-adjusted short return has t >= 2 and the slope on size has t >= 2."
    else:
        status = "inconclusive"
        if t_main is not None and t_main >= 2:
            decided = "The main measure meets the confirm rule (t >= 2) but the slope check fails, which the plan calls inconclusive."
        else:
            decided = "The main measure's t lies between -2 and 2 and no reject rule is met, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
