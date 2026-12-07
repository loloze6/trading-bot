import numpy as np
import pandas as pd


def measure(bars):
    H = 20          # horizon in bars
    LOOK = 60       # closing-high lookback
    QUIET = 20      # bars before the break with no 60-day closing high
    BAND = 2.0      # rise of the forecast that makes a bet (a case)
    MIN_DAYS = 30   # plan's minimum: cases on distinct days

    # ---------------- situation check ----------------
    n_active_det = 0
    n_agree = 0
    n_active_undet = 0

    cases = []          # dicts: coin, day, ret, forecast
    drift_samples = {}  # coin -> list of non-overlapping 20-bar returns

    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)

            # new 60-day closing high on bar j: close above each of the prior 60 closes
            new_high = np.full(n, np.nan)
            for j in range(LOOK, n):
                prior = close[j - LOOK:j]
                if np.isnan(close[j]) or np.isnan(prior).any():
                    continue
                new_high[j] = 1.0 if close[j] > prior.max() else 0.0
            # break bar: new high at t, none in t-20..t-1
            brk = np.full(n, np.nan)
            for t in range(LOOK + QUIET, n):
                prev = new_high[t - QUIET:t]
                if np.isnan(new_high[t]) or np.isnan(prev).any():
                    continue
                brk[t] = 1.0 if (new_high[t] == 1.0 and prev.sum() == 0) else 0.0

            for t in range(n):
                f = fc[t]
                if np.isnan(f) or f == 0:
                    continue
                if np.isnan(brk[t]):
                    n_active_undet += 1
                    continue
                n_active_det += 1
                if brk[t] == 1.0 and f > 0:
                    n_agree += 1

            # ---------- normal drift samples: grid 0, H, 2H ... of the window ----------
            ds = drift_samples.setdefault(coin, [])
            for p in range(0, n - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a != 0:
                    ds.append(b / a - 1.0)

            # ---------- cases: bets of the forecast on the long side ----------
            base = 0.0
            seen_cells = set()
            for t in range(n):
                f = fc[t]
                if np.isnan(f):
                    continue
                if f <= 0:
                    base = 0.0
                    continue
                if f - base >= BAND:
                    base = f
                    cell = t // H
                    if cell in seen_cells:
                        continue
                    seen_cells.add(cell)
                    if t + H < n and np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] != 0:
                        day = ts.iloc[t].floor("D") if pd.notna(ts.iloc[t]) else None
                        cases.append({"coin": coin, "day": str(day),
                                      "ret": close[t + H] / close[t] - 1.0,
                                      "forecast": float(f)})
                else:
                    base = min(base, f)

    reading = ("Break bars are computed from closes inside each window only, so active bars with fewer than 80 "
               "prior bars in their window are left out of the agreement share; a case is a rise of the forecast "
               "of 2 or more on the long side, kept once per 20-bar grid cell of its window and only when its "
               "20-bar return ends inside the window; the drift is the coin's mean 20-bar return on the "
               "non-overlapping grid of all its windows; cases at the median forecast are left out of the "
               "supporting check; the plan's 'fewer than 30 cases on distinct days' is applied as the minimum "
               "count (not observable).")

    if n_active_det > 0:
        agreement = n_agree / n_active_det
    else:
        agreement = None
    passed = True if agreement is None else bool(agreement >= 0.9)
    situation = {"agreement": None if agreement is None else float(agreement), "passed": passed}

    main_name = "mean unusual 20-bar move after break bets"
    threshold = "confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active_det),
                       "active bars not checkable": int(n_active_undet)},
            "decided_by": ("Only %.1f%% of the active bars are long break bars (close above the prior 60 closes "
                           "with no 60-day closing high in the 20 bars before), below the 90%% required."
                           % (100 * agreement)),
            "reading": reading,
        }

    drift = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in drift_samples.items()}
    rows = []
    for c in cases:
        d = drift.get(c["coin"], np.nan)
        if np.isfinite(d):
            rows.append({"day": c["day"], "u": c["ret"] - d, "forecast": c["forecast"]})
    cdf = pd.DataFrame(rows, columns=["day", "u", "forecast"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    mean_u = float(cdf["u"].mean()) if n_cases else None
    t_val = None
    if n_cases and n_days >= 2:
        e = cdf["u"] - mean_u
        s_day = e.groupby(cdf["day"]).sum().to_numpy()
        G = len(s_day)
        var_m = (s_day ** 2).sum() / (n_cases ** 2) * G / (G - 1)
        if var_m > 0:
            t_val = float(mean_u / np.sqrt(var_m))

    # supporting check
    diff = None
    check_passed = None
    if n_cases:
        med = cdf["forecast"].median()
        hi = cdf.loc[cdf["forecast"] > med, "u"]
        lo = cdf.loc[cdf["forecast"] < med, "u"]
        if len(hi) and len(lo):
            diff = float(hi.mean() - lo.mean())
            check_passed = bool(diff > 0)
        else:
            check_passed = False

    counts = {"cases": n_cases, "cases on distinct days": n_days}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 cases on distinct days (%d), so the data cannot show the idea." % n_days
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move cannot be computed, so it lies in no confirm or reject range."
    elif mean_u > 0 and t_val >= 2 and check_passed:
        status = "confirmed"
        decided = "The mean unusual move is above 0 with t >= 2 and the supporting check passes."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2."
    elif mean_u > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "The main measure confirms but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": situation,
        "main_measure": {"name": main_name,
                         "value": mean_u,
                         "statistic": None if t_val is None else {"name": "t of the mean, cases of one day taken together",
                                                                  "value": t_val},
                         "threshold": threshold},
        "supporting_check": {"name": "mean unusual move above-median forecast minus below-median",
                             "value": diff, "passed": check_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
