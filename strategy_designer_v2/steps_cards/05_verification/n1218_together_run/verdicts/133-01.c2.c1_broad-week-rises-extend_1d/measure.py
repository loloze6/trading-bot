import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    LHV = "debug_info.components.breadth_up.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            n = len(df)
            # coin's 5-bar return, inside the window
            r5 = np.full(n, np.nan)
            if n > 5:
                r5[5:] = close[5:] / close[:-5] - 1.0
            # breadth share: recorded raw value (centred share) + 0.5 where present
            share = np.full(n, np.nan)
            if LHV in df.columns:
                lhv = pd.to_numeric(df[LHV], errors="coerce").values.astype(float)
                share = lhv + 0.5
            # otherwise recompute from the other coins' closes
            ocols = [c for c in df.columns if c.startswith("other_close_")]
            if ocols and n > 5:
                oc = df[ocols].apply(pd.to_numeric, errors="coerce").values.astype(float)
                up = np.full(n, np.nan)
                for t in range(5, n):
                    a, b = oc[t], oc[t - 5]
                    ok = np.isfinite(a) & np.isfinite(b) & (b > 0)
                    if ok.sum() > 0:
                        up[t] = np.mean(a[ok] > b[ok])
                share = np.where(np.isfinite(share), share, up)
            active = fc != 0
            for t in np.where(active)[0]:
                if not (np.isfinite(r5[t]) and np.isfinite(share[t])):
                    continue  # rows missing a needed value are left out
                n_active += 1
                if r5[t] > 0 and share[t] > 0.5 and fc[t] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    reading = ("Coin 5-bar return recomputed from closes inside each window (first 5 bars of a window, where it cannot be "
               "computed, left out of the check), breadth taken as recorded centred share + 0.5 or recomputed from other "
               "closes; cases are grid bars (positions 0,10,20,...) with forecast > 0 and a full 10-bar forward return in "
               "the window; the coin's mean is over all its grid returns in all windows; cases equal to the median forecast "
               "are in neither half; t uses per-day summed deviations with a D/(D-1) correction; below the minimum counts "
               "the status is 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars (forecast != 0) are long bars with the coin's 5-bar return > 0 "
                           "and more than half of the other coins up over 5 bars."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    coin_means = {}
    for coin, wins in bars.items():
        allret = []
        crow = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                allret.append(r)
                if np.isfinite(fc[t]) and fc[t] > 0:
                    crow.append((coin, ts.iloc[t].normalize(), fc[t], r))
        if allret:
            coin_means[coin] = float(np.mean(allret))
            for c, d, f, r in crow:
                rows.append({"coin": c, "day": d, "fc": f, "ex": r - coin_means[c]})

    cases = pd.DataFrame(rows, columns=["coin", "day", "fc", "ex"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_ex = float(cases["ex"].mean()) if n_cases else None
    t_stat = None
    if n_cases > 1 and n_days > 1:
        dev = cases["ex"] - mean_ex
        s = dev.groupby(cases["day"]).sum().values
        var = (s ** 2).sum() / n_cases ** 2 * n_days / (n_days - 1)
        if var > 0:
            t_stat = float(mean_ex / np.sqrt(var))

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = cases["fc"].median()
        hi = cases.loc[cases["fc"] > med, "ex"]
        lo = cases.loc[cases["fc"] < med, "ex"]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = (f"The minimum of 100 cases over at least 50 distinct days is not reached "
                   f"({n_cases} cases, {n_days} days).")
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither confirm nor reject is met."
    elif mean_ex > 0 and t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean excess return is positive with t >= 2 and the above-minus-below-median difference is above 0."
    elif mean_ex < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean excess return is negative with t <= -2."
    elif mean_ex > 0 and t_stat >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check (above-minus-below-median excess > 0) fails: inconclusive."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess return lies between -2 and 2: inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "mean 10-bar excess return of in-regime cases over holding the coin",
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": "confirm: mean > 0 with t >= 2 (and supporting check > 0); reject: mean < 0 with t <= -2",
        },
        "supporting_check": {
            "name": "mean excess above median forecast minus below median",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"cases": n_cases, "distinct days": n_days},
        "decided_by": decided,
        "reading": reading,
    }
