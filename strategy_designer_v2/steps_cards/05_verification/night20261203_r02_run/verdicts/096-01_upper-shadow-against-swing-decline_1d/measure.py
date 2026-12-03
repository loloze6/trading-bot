import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_DAYS = 30
    RAW = "debug_info.components.upper_wick.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            o = pd.to_numeric(d["open"], errors="coerce")
            h = pd.to_numeric(d["high"], errors="coerce")
            c = pd.to_numeric(d["close"], errors="coerce")
            shadow_px = h - np.maximum(o, c)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                # missing raw value: recompute its sign from prices (mean range is positive)
                raw = raw.where(raw.notna(), shadow_px)
            else:
                raw = shadow_px
            active = fc.notna() & (fc != 0)
            situ = raw > 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
    else:
        agreement = 1.0
    passed = bool(agreement >= 0.9)

    main_name = "mean unusual 3-day move of short signals in choppy calm, signed short"
    thr = "confirm if t >= 2 with the check > 0; reject if t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars with a positive upper shadow, "
                          "so the forecast does not do what the Fidelity's situation and side say.",
            "reading": "The situation is a bar whose upper shadow (raw component value, or high minus max(open, close) "
                       "where unrecorded) is positive, on the short side; the regime is not part of the check.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, date, unusual, size)
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 3-bar returns over all windows of the coin
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                r = c[p + H] / c[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            rt = d["regime_trend"].astype(str).to_numpy()
            ra = d["regime_agitation"].astype(str).to_numpy()
            n = len(d)

            ref = 0.0
            on_short = False
            taken_cells = set()
            for t in range(n):
                f = fc[t]
                bet = False
                if f >= 0:
                    on_short = False
                    ref = 0.0
                else:
                    s = -f
                    if not on_short:
                        ref = 0.0
                        on_short = True
                    if s - ref >= BAND:
                        bet = True
                        ref = s
                    else:
                        ref = min(ref, s)
                if not bet:
                    continue
                if not (rt[t] == "choppy" and ra[t] == "calm"):
                    continue
                cell = t // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if t + H >= n:
                    continue
                r = c[t + H] / c[t] - 1.0
                if not np.isfinite(r) or pd.isna(ts.iloc[t]):
                    continue
                unusual = -(r - drift)
                cases.append((coin, ts.iloc[t].strftime("%Y-%m-%d"), float(unusual), float(-f), ts.iloc[t].value))

    n_cases = len(cases)
    days = sorted(set(cd[1] for cd in cases))
    n_days = len(days)
    counts = {"distinct days with cases": int(n_days), "cases": int(n_cases)}
    reading = ("Cases are short bets (the forecast's size on the short side rising by 2 or more from its lowest level "
               "since the last bet, from 0 after a flat), the first per 3-bar grid cell of each window on a bar read "
               "choppy and calm; the halves are the cases sorted by |forecast| (then time), the middle case left out "
               "when the count is odd; the day-clustered t uses a D/(D-1) correction.")

    mean_u = None
    t_stat = None
    if n_cases > 0:
        x = np.array([cd[2] for cd in cases])
        mean_u = float(x.mean())
        dev = pd.Series(x - mean_u).groupby([cd[1] for cd in cases]).sum().to_numpy()
        D = len(dev)
        if D > 1:
            var = (D / (D - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
            if var > 0:
                t_stat = float(mean_u / np.sqrt(var))

    check_val = None
    if n_cases >= 2:
        order = sorted(cases, key=lambda cd: (cd[3], cd[4], cd[0]))
        k = n_cases // 2
        small = [cd[2] for cd in order[:k]]
        large = [cd[2] for cd in order[n_cases - k:]]
        check_val = float(np.mean(large) - np.mean(small))
    check_pass = None if check_val is None else bool(check_val > 0)

    main = {
        "name": main_name,
        "value": mean_u,
        "statistic": None if t_stat is None else {"name": "t of the mean, cases of one day pooled", "value": t_stat},
        "threshold": thr,
    }
    support = {"name": "mean unusual move of larger-forecast half minus smaller half",
               "value": check_val, "passed": check_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, fewer than the plan's minimum of 30."
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_stat >= 2 and check_pass:
        status = "confirmed"
        decided = "The unusual move's t is 2 or more and the larger-minus-smaller half difference is above 0."
    elif t_stat <= -2:
        status = "rejected"
        decided = "The unusual move's t is -2 or less: the coin rises more than its drift after long upper shadows."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "The t is 2 or more but the supporting check is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
