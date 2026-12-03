import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    BAND = 2.0
    MIN_DAYS = 30
    RAW = "debug_info.components.rise_in_ranges.last_history_value"

    # ---------- 1. Situation check ----------
    # The plan's situation: an up day (close-to-close rise > 0) with the close in the top
    # quarter of the day's range. The expected side is short.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            hi = pd.to_numeric(d["high"], errors="coerce")
            lo = pd.to_numeric(d["low"], errors="coerce")
            cl = pd.to_numeric(d["close"], errors="coerce")
            rng = hi - lo
            loc = (cl - lo) / rng.where(rng > 0)
            top_q = loc >= 0.75 - 1e-12
            prev = cl.shift(1)
            rise_px = cl - prev
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # Close-to-close rise from prices; on a window's first bar, the recorded raw value.
            rise_pos = (rise_px > 0) | (prev.isna() & (raw > 0))
            situation = top_q.fillna(False) & rise_pos.fillna(False)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    threshold_txt = ("confirm: mean unusual move > 0 with day-clustered t >= 2 and supporting "
                     "check passing; reject: mean < 0 with t <= -2")
    main_name = "mean unusual move (2-bar return minus normal drift, short side) on short signals"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"distinct case days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars of "
                           "the plan's situation (an up day closing in the top quarter of its range)."),
            "reading": "Situation computed from prices: close location (close-low)/(high-low) >= 0.75 and close above the previous close (raw rise value > 0 on a window's first bar).",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (day, unusual move, |forecast|)
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 2-bar returns over all windows of the coin
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            cl = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            for i in range(0, n - H, H):
                if np.isfinite(cl[i]) and np.isfinite(cl[i + H]) and cl[i] > 0:
                    grid_rets.append(cl[i + H] / cl[i] - 1.0)
            prepared.append(d)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for d in prepared:
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            cl = pd.to_numeric(d["close"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            # short-side bets: rise of the short forecast by >= BAND from its lowest level since last bet
            ref = 0.0
            sig = np.zeros(n, dtype=bool)
            for t in range(n):
                s = max(-fc[t], 0.0)
                if s == 0.0:
                    ref = 0.0
                    continue
                if s - ref >= BAND - 1e-12:
                    sig[t] = True
                    ref = s
                else:
                    ref = min(ref, s)
            # once per 2-bar grid cell: first signal in the cell
            for c0 in range(0, n, H):
                idx = [t for t in range(c0, min(c0 + H, n)) if sig[t]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(cl[t]) and np.isfinite(cl[t + H]) and cl[t] > 0):
                    continue
                ret = cl[t + H] / cl[t] - 1.0
                unusual = -(ret - drift)
                day = ts.iloc[t].normalize()
                cases.append((day, unusual, abs(fc[t])))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)
    counts = {"distinct case days": int(n_days), "cases": int(n_cases)}

    if n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement),
                                "passed": True},
            "main_measure": {"name": main_name,
                             "value": float(np.mean([c[1] for c in cases])) if n_cases else None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_days} distinct case days, fewer than the plan's minimum of 30.",
            "reading": ("A case is the first short bet (short forecast rising >= 2 points from its low since the last bet) in each 2-bar grid cell from each window's first row; "
                        "the minimum-day rule is reported as not observable; the day-clustered t uses the G/(G-1) correction."),
        }

    u = np.array([c[1] for c in cases])
    f = np.array([c[2] for c in cases])
    dd = pd.Series([c[0] for c in cases])
    mean_u = float(u.mean())
    dev = pd.Series(u - mean_u).groupby(dd.values).sum().values
    G = len(dev)
    var = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2) if G > 1 else np.nan
    se = np.sqrt(var) if np.isfinite(var) else np.nan
    t_main = float(mean_u / se) if (np.isfinite(se) and se > 0) else float("nan")

    med = float(np.median(f))
    above = u[f > med]
    below = u[f < med]
    if len(above) >= 2 and len(below) >= 2:
        tw = stats.ttest_ind(above, below, equal_var=False).statistic
        tw = float(tw) if np.isfinite(tw) else None
    else:
        tw = None
    sup_pass = (tw is not None) and (tw >= 1.0)

    if np.isfinite(t_main) and mean_u > 0 and t_main >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean unusual move above 0 with t >= 2 and the supporting check passing (confirm rule)."
    elif np.isfinite(t_main) and mean_u < 0 and t_main <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        if np.isfinite(t_main) and mean_u > 0 and t_main >= 2:
            decided = "Main measure meets the confirm rule but the supporting check fails (inconclusive rule)."
        else:
            decided = "t between -2 and 2 (inconclusive rule)."

    counts.update({"cases above median": int(len(above)), "cases below median": int(len(below))})

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": mean_u,
                         "statistic": {"name": "t of the mean, cases of one day summed",
                                       "value": t_main if np.isfinite(t_main) else None},
                         "threshold": threshold_txt},
        "supporting_check": {"name": "Welch t, unusual move of cases above minus below median |forecast|",
                             "value": tw, "passed": bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first short bet (short forecast rising >= 2 points from its low since the last bet) in each 2-bar grid cell from each window's first row, "
                    "its forecast size is |forecast| at that bar, cases equal to the median are in neither group, and the day-clustered t uses the G/(G-1) correction."),
    }
