import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.depth.last_history_value"
    PERIOD = 14

    # ---------- 1. Situation check: close below its 14-day closing high, short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # fallback when the component is not recorded: recompute depth sign from closes in-window
            hi14 = close.rolling(PERIOD, min_periods=PERIOD).max()
            depth_fallback = close - hi14
            depth = raw.where(raw.notna(), depth_fallback)
            active = fc.notna() & (fc != 0)
            in_sit = depth.notna() & (depth < 0)
            agree = active & in_sit & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "size-weighted short excess 3-bar return (mean score)"
    threshold = "t >= 2 (with deep-minus-shallow > 0) confirms; t <= -2 rejects; at least 30 cases on 30 distinct days"

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "deep minus shallow mean excess 3-bar fall", "value": None, "passed": None},
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "No bar has a nonzero forecast, so fewer than 30 cases: the minimum count is not reached.",
            "reading": "With no active bar the situation check cannot be computed and the minimum case count is not reached.",
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": "Fewer than 90% of the bars with a nonzero forecast are shorts on bars whose close is below its 14-day closing high, as the plan's situation requires.",
            "reading": "The situation checked is a raw depth below the 14-day closing high (last_history_value < 0, recomputed from closes where not recorded) with a negative forecast; the falling calm regime is left to code as instructed.",
        }

    # ---------- 2. Criterion ----------
    # coin's mean 3-bar return over all windows (non-overlapping grid)
    coin_mu = {}
    grids = {}
    for coin, wins in bars.items():
        allr = []
        glist = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                glist.append((fc[i], r, ts.iloc[i].normalize()))
        coin_mu[coin] = float(np.mean(allr)) if len(allr) else np.nan
        grids[coin] = glist

    scores, absf, excess_fall, days = [], [], [], []
    for coin, glist in grids.items():
        mu = coin_mu[coin]
        if not np.isfinite(mu):
            continue
        for f, r, day in glist:
            if not np.isfinite(f) or f == 0:
                continue
            ef = -(r - mu)
            scores.append((-f / 10.0) * ef)
            absf.append(abs(f))
            excess_fall.append(ef)
            days.append(day)

    scores = np.asarray(scores, dtype=float)
    absf = np.asarray(absf, dtype=float)
    excess_fall = np.asarray(excess_fall, dtype=float)
    n_cases = int(len(scores))
    n_days = int(len(set(days)))

    mean_score = float(np.mean(scores)) if n_cases > 0 else None
    t_val = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(scores - mean_score, index=pd.Index(days))
        day_sums = dev.groupby(level=0).sum().values
        D = len(day_sums)
        se = np.sqrt(D / (D - 1.0) * np.sum(day_sums ** 2)) / n_cases
        t_val = float(mean_score / se) if se > 0 else None

    diff = None
    if n_cases >= 2:
        order = np.argsort(absf, kind="mergesort")
        half = n_cases // 2
        shallow = excess_fall[order[:half]]
        deep = excess_fall[order[n_cases - half:]]
        diff = float(np.mean(deep) - np.mean(shallow))
    sup_passed = None if diff is None else bool(diff > 0)

    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = f"The minimum is not reached: {n_cases} cases on {n_days} distinct days, against 30 cases on 30 distinct days required."
    elif t_val is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed (zero spread), so neither the confirm nor the reject rule is met."
    elif t_val >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The main measure's t is 2 or more and the deep-minus-shallow difference is above 0."
        else:
            status = "inconclusive"
            decided = "The main measure's t is 2 or more but the deep-minus-shallow difference is not above 0, which the plan calls inconclusive."
    elif t_val <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less: deeper swing-scaled declines are followed by a rise against holding."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_score,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed together", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "deep minus shallow mean excess 3-bar fall (halves by |forecast|)", "value": diff, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": "Cases are grid bars (positions 0,3,6,... of each window with t+3 inside it) with a nonzero forecast, the coin mean is the mean 3-bar return on that grid over all its windows, the t uses a day-clustered standard error (deviations summed per UTC day), and the halves are the top and bottom n//2 cases by |forecast| (stable sort, middle case dropped when n is odd).",
    }
