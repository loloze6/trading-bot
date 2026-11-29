import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    FC = "forecast"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float)
            ret30 = close / close.shift(30) - 1.0
            ret1 = close / close.shift(1) - 1.0
            f = pd.to_numeric(d[FC], errors="coerce")
            active = f.notna() & (f != 0)
            # active bars whose 30-day return cannot be rebuilt inside the window are left out
            ok = active & ret30.notna() & ret1.notna()
            n_active += int(ok.sum())
            agree = ok & (ret30 < 0) & (ret1 > 0) & (f < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    reading_sit = ("the situation is rebuilt from closes inside each window (30-day return "
                   "close[t]/close[t-30]-1 < 0 and one-day return > 0, short side), active bars "
                   "without 30 prior bars in their window are left out")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement),
                                "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("fewer than 90 % of the active bars are short bars with a 30-day return below 0 "
                           "and a one-day return above 0, so the config does not trade the plan's situation"
                           if n_active > 0 else "no active bar could be checked against the plan's situation"),
            "reading": reading_sit,
        }

    # ---------- 2. criterion ----------
    # coin's mean 3-bar return over all windows (non-overlapping grid)
    coin_mean = {}
    grids = {}
    for coin, wins in bars.items():
        allr = []
        glist = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float).values
            n = len(d)
            f = pd.to_numeric(d[FC], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                allr.append(r)
                glist.append((f[i], r, ts.iloc[i].normalize()))
        coin_mean[coin] = float(np.mean(allr)) if allr else np.nan
        grids[coin] = glist

    rows = []
    for coin, glist in grids.items():
        m = coin_mean[coin]
        if not np.isfinite(m):
            continue
        for f, r, day in glist:
            if np.isfinite(f) and f < 0:
                ex = r - m
                rows.append({"f": f, "ex": ex, "gain": (-f / 10.0) * ex, "day": day})
    cases = pd.DataFrame(rows, columns=["f", "ex", "gain", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    main_val = float(cases["gain"].mean()) if n_cases else None
    main_t = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["gain"] - cases["gain"].mean()
        s = dev.groupby(cases["day"]).sum()
        G = len(s)
        var = (s ** 2).sum() / (n_cases ** 2) * (G / (G - 1.0))
        se = np.sqrt(var)
        main_t = float(main_val / se) if se > 0 else None

    diff = None
    welch_t = None
    if n_cases >= 2:
        a = cases["f"].abs()
        med = a.median()
        hi = cases.loc[a > med, "ex"]
        lo = cases.loc[a <= med, "ex"]
        if len(hi) > 0 and len(lo) > 0:
            diff = float(hi.mean() - lo.mean())
            if len(hi) >= 2 and len(lo) >= 2:
                tt = stats.ttest_ind(hi.values, lo.values, equal_var=False)
                welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
    check_pass = None if diff is None else bool(diff < 0)

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = (f"the plan's minimum of 30 grid cases on 20 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days)")
    elif main_val is not None and main_t is not None and main_val > 0 and main_t >= 2 and check_pass:
        status = "confirmed"
        decided = "the main measure is above 0 with t >= 2 and the supporting difference is below 0"
    elif main_val is not None and main_t is not None and main_val < 0 and main_t <= -2:
        status = "rejected"
        decided = "the main measure is below 0 with t <= -2"
    elif diff is not None and welch_t is not None and diff > 0 and welch_t >= 2:
        status = "rejected"
        decided = "the supporting difference is above 0 with Welch t >= 2"
    else:
        status = "inconclusive"
        decided = "neither the confirm nor the reject rule is met (main t between -2 and 2, or the check fails without Welch t >= 2)"

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "mean of (-forecast/10) x excess 3-bar return over holding the coin",
            "value": main_val,
            "statistic": None if main_t is None else {"name": "t of the mean, cases of one day taken together", "value": main_t},
            "threshold": "confirm above 0 with t >= 2; reject below 0 with t <= -2",
        },
        "supporting_check": {
            "name": "mean excess 3-bar return, larger |forecast| half minus smaller half (below 0)",
            "value": diff,
            "passed": check_pass,
        },
        "counts": {"grid cases": n_cases, "distinct days": n_days},
        "decided_by": decided,
        "reading": (reading_sit + "; the coin's mean 3-bar return is taken on the same non-overlapping grid of all its windows, "
                    "the day-clustered t uses deviations summed per UTC day with a G/(G-1) correction, and the median split "
                    "puts |forecast| above the median in the larger half and the rest in the smaller half"),
    }
