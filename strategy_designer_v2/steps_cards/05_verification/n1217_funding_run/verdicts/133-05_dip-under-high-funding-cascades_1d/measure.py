import numpy as np
import pandas as pd


def _to_dates(ts):
    s = pd.Series(ts)
    if pd.api.types.is_numeric_dtype(s):
        v = s.astype(float)
        mx = float(np.nanmax(np.abs(v.values))) if len(v) else 0.0
        if mx > 1e17:
            unit = "ns"
        elif mx > 1e14:
            unit = "us"
        elif mx > 1e11:
            unit = "ms"
        else:
            unit = "s"
        d = pd.to_datetime(v, unit=unit, utc=True, errors="coerce")
    else:
        d = pd.to_datetime(s, utc=True, errors="coerce")
    return d.dt.strftime("%Y-%m-%d").values


def _num(x):
    if x is None:
        return None
    try:
        xf = float(x)
    except Exception:
        return None
    if not np.isfinite(xf):
        return None
    return xf


def measure(bars):
    H = 3
    BAND = 2.0
    GN = "debug_info.components.gap_now.last_history_value"
    GA = "debug_info.components.gap_avg.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin in bars:
        for w in bars[coin]:
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            ret1 = np.full(len(df), np.nan)
            if len(df) > 1:
                ret1[1:] = close[1:] / close[:-1] - 1.0
            gn = pd.to_numeric(df[GN], errors="coerce").values if GN in df.columns else np.full(len(df), np.nan)
            ga = pd.to_numeric(df[GA], errors="coerce").values if GA in df.columns else np.full(len(df), np.nan)
            # raw components are minus funding in bps: funding - its mean = gap_avg - gap_now
            gap = ga - gn
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                n_active += 1
                in_sit = (np.isfinite(ret1[i]) and ret1[i] < 0
                          and np.isfinite(gap[i]) and gap[i] > 0)
                if in_sit and fc[i] < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean 3-day excess return of short cases over the coin's normal drift, signed short"
    threshold = "t >= 2 (with supporting check) confirms; t <= -2 rejects"
    reading = ("Cases are short bets (forecast rise on the short side of at least 2 points), the first per 3-bar grid cell "
               "of each window, with a full 3-bar forward return in the window; drift is the coin's mean non-overlapping "
               "3-bar return over all its windows; t clusters deviations by signal day with a D/(D-1) factor; the check "
               "compares cases strictly above vs strictly below the median |forecast|; the first bar of a window "
               "(no prior close) is not counted as in the situation; minimum counts not reached give not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _num(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None, "active bars": int(n_active)},
            "decided_by": ("Fewer than 90 percent of the bars with a nonzero forecast are short bars where the coin fell "
                           "over the last day and funding sat above its 90-day mean (agreement "
                           + str(round(agreement, 4) if agreement is not None else None) + ")."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    vals = []
    absf = []
    days = []
    for coin in bars:
        # normal drift: mean of non-overlapping 3-bar returns over all windows
        grid_rets = []
        for w in bars[coin]:
            df = bars[coin][w].reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                r = c[p + H] / c[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w in bars[coin]:
            df = bars[coin][w].reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            dts = _to_dates(df["timestamp"])
            side = 0
            ref = 0.0
            taken_cells = set()
            for i in range(n):
                f = float(fc[i])
                s = int(np.sign(f))
                if s == 0:
                    side = 0
                    ref = 0.0
                    continue
                if s != side:
                    side = s
                    ref = 0.0
                a = abs(f)
                bet = (a - ref) >= BAND
                if bet:
                    ref = a
                else:
                    ref = min(ref, a)
                if not bet or s >= 0:
                    continue
                cell = i // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if i + H >= n:
                    continue
                r = c[i + H] / c[i] - 1.0
                if not np.isfinite(r):
                    continue
                vals.append(-1.0 * (r - drift))
                absf.append(a)
                days.append(str(dts[i]))

    vals = np.array(vals, dtype=float)
    absf = np.array(absf, dtype=float)
    n_cases = int(len(vals))
    n_days = int(len(set(days)))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_val = float(np.mean(vals)) if n_cases > 0 else None
    tstat = None
    if n_cases > 1 and n_days > 1:
        dev = vals - mean_val
        sums = pd.Series(dev).groupby(pd.Series(days)).sum().values
        D = len(sums)
        var = (D / (D - 1.0)) * float(np.sum(sums ** 2)) / (n_cases ** 2)
        if var > 0:
            tstat = mean_val / np.sqrt(var)

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = float(np.median(absf))
        hi = vals[absf > med]
        lo = vals[absf < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(np.mean(hi) - np.mean(lo))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_cases < 50 or n_days < 30:
        status = "not observable"
        decided = ("The plan's minimum counts are not reached: " + str(n_cases) + " cases (minimum 50) on "
                   + str(n_days) + " distinct days (minimum 30).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main measure's t is 2 or more and the supporting check passes."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The main measure's t is 2 or more but the supporting check fails."
    elif tstat <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less: the coin rises more than its drift after these setups."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": _num(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": _num(mean_val),
            "statistic": ({"name": "t of the mean, cases clustered by day", "value": _num(tstat)}
                          if _num(tstat) is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess of cases above median |forecast| minus below",
            "value": _num(sup_val),
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
