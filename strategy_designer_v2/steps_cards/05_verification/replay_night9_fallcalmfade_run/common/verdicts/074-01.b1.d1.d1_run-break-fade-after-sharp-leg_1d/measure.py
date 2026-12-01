import numpy as np
import pandas as pd


def measure(bars):
    # ---------- 1. Situation check ----------
    # Situation (Fidelity): an up close that ends a run of at least 2 down closes.
    # Expected side: the close falls over the next day, so short (forecast < 0).
    # The falling-market regime is not part of this check.
    n_active = 0
    n_agree = 0
    n_active_unknown = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(c)
            for t in range(n):
                if not np.isfinite(f[t]) or f[t] == 0:
                    continue
                if t < 3 or not np.all(np.isfinite(c[t - 3:t + 1])):
                    # The run cannot be read inside the window: left out of the share.
                    n_active_unknown += 1
                    continue
                n_active += 1
                up = c[t] > c[t - 1]
                run2 = (c[t - 1] < c[t - 2]) and (c[t - 2] < c[t - 3])
                if up and run2 and f[t] < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    mm_name = "mean short-side unusual next-day move on bars with forecast below -2"
    mm_threshold = ("confirm: mean > 0 with t >= 2 and supporting check passing; "
                    "reject: t <= -2; at least 50 cases on at least 50 distinct days")
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None,
                             "threshold": mm_threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are up closes ending a run of "
                           "at least 2 down closes with a short forecast, as the plan's "
                           "situation and side require."),
            "reading": ("Active bars whose prior 3 closes are not inside the window are left "
                        "out of the agreement share."),
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin's mean daily return over all its windows together
        all_r = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            r = np.full(len(c), np.nan)
            if len(c) > 1:
                r[:-1] = c[1:] / c[:-1] - 1.0
            all_r.append(r[np.isfinite(r)])
            per_win.append((f, r, ts))
        if not all_r:
            continue
        allr = np.concatenate(all_r)
        if allr.size == 0:
            continue
        mu = float(np.mean(allr))
        for f, r, ts in per_win:
            days = ts.dt.floor("D").to_numpy()
            for t in range(len(f)):
                if np.isfinite(f[t]) and f[t] < -2 and np.isfinite(r[t]):
                    u = -(r[t] - mu)
                    rows.append((coin, days[t], abs(f[t]), u))

    cases = pd.DataFrame(rows, columns=["coin", "day", "absf", "u"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    def clustered_t(df):
        n = len(df)
        if n < 2:
            return None, None
        m = float(df["u"].mean())
        d = df["u"] - m
        s = d.groupby(df["day"]).sum().to_numpy()
        g = len(s)
        if g < 2:
            return m, None
        var = (g / (g - 1.0)) * float(np.sum(s ** 2)) / (n ** 2)
        if var <= 0:
            return m, None
        return m, m / np.sqrt(var)

    mean_u, t_u = clustered_t(cases) if n_cases else (None, None)

    # Supporting check
    sc_val = None
    sc_pass = None
    if n_cases:
        med = float(cases["absf"].median())
        top = cases[cases["absf"] > med]
        bot = cases[cases["absf"] <= med]
        if len(top) > 0 and len(bot) > 0:
            sc_val = float(top["u"].mean() - bot["u"].mean())
            sc_pass = bool(sc_val > 0)
        else:
            sc_pass = False

    reading = ("The run is read from closes inside the window (strict down/up closes), active bars "
               "without 3 prior closes are left out of the agreement share; the coin's mean daily "
               "return is over all its windows' 1-bar returns, every bar is a case on the 1-bar grid, "
               "the t pools cases of the same UTC day (summed deviations, G/(G-1) correction), the "
               "median split puts |forecast| above the median in the top half and the rest in the "
               "bottom half (an empty half fails the check), and the plan's 'fewer is inconclusive' "
               "minimum is reported as not observable per the workflow.")

    mm = {"name": mm_name,
          "value": None if mean_u is None else float(mean_u),
          "statistic": None if t_u is None else {"name": "t of the mean, cases of one day pooled",
                                                 "value": float(t_u)},
          "threshold": mm_threshold}
    sc = {"name": "top-half minus bottom-half mean unusual move by |forecast|",
          "value": sc_val, "passed": sc_pass}

    if n_cases < 50 or n_days < 50:
        status = "not observable"
        decided = (f"The plan's minimum of 50 cases on 50 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_u is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_u >= 2:
        if sc_pass:
            status = "confirmed"
            decided = ("The mean short-side unusual move is above 0 with a t of 2 or more and the "
                       "supporting check passes.")
        else:
            status = "inconclusive"
            decided = "A confirming t whose supporting check fails is inconclusive."
    elif t_u <= -2:
        status = "rejected"
        decided = "The mean short-side unusual move has a t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": mm,
        "supporting_check": sc,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
