import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    THR_SIGMA = -2.0
    VOL_N = 20
    MIN_CASES = 30

    def _df(df):
        d = df.copy()
        d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
        d = d.sort_values("timestamp").reset_index(drop=True)
        d["close"] = pd.to_numeric(d["close"], errors="coerce")
        d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce")
        return d

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    n_active_total = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = _df(df)
            prepared[coin][w] = d
            ret1 = d["close"] / d["close"].shift(1) - 1.0
            vol = ret1.rolling(VOL_N, min_periods=VOL_N).std()
            scaled = ret1 / vol
            # sharp fall on bar t-2: its 1-bar return in usual daily moves, lagged 2 bars
            sharp = scaled.shift(2)
            f = d["forecast"]
            active = f.notna() & (f != 0)
            n_active_total += int(active.sum())
            computable = active & sharp.notna()
            n_active += int(computable.sum())
            ok = computable & (sharp <= THR_SIGMA) & (f < 0)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("The situation is rebuilt from closes inside each window as the 1-bar return of bar t-2 over the "
               "20-bar standard deviation (ddof 1) of daily returns ending at t-2, at or below -2, with the short side "
               "expected, and active bars too early in a window to compute it are left out of the agreement; "
               "cases are bars with forecast < 0, one per non-overlapping 10-bar grid cell of each window (the first "
               "such bar in the cell), the drift is the mean of each coin's non-overlapping 10-bar returns over all its "
               "windows, the t clusters cases by UTC day, and the halves split at the median of |forecast| as above "
               "the median versus at or below it (above-or-equal versus below if a half is empty).")

    if agreement is None or not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active_total), "active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90 % of the active bars are short bars two days after a 1-day fall of at least "
                           "2 usual daily moves, so the forecast does not do what the plan's Fidelity says."
                           if agreement is not None else
                           "No active bar could be checked against the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in prepared.items():
        # coin's normal 10-bar drift over all windows (non-overlapping grid)
        grid_rets = []
        for w, d in wins.items():
            c = d["close"].values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for w, d in wins.items():
            c = d["close"].values
            f = d["forecast"].values
            ts = d["timestamp"]
            n = len(d)
            for start in range(0, n, H):
                for i in range(start, min(start + H, n)):
                    if np.isfinite(f[i]) and f[i] < 0:
                        if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                            r = c[i + H] / c[i] - 1.0
                            rows.append({
                                "day": ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None,
                                "x": -(r - drift),
                                "absf": abs(float(f[i])),
                            })
                        break  # one case per grid cell

    cases = pd.DataFrame(rows, columns=["day", "x", "absf"])
    cases = cases.dropna(subset=["x"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean = float(cases["x"].mean()) if n_cases else None
    tstat = None
    if n_cases >= 2:
        dev = cases["x"] - mean
        per_day = dev.groupby(cases["day"].astype(str)).sum()
        se = np.sqrt(float((per_day ** 2).sum())) / n_cases
        if se > 0:
            tstat = float(mean / se)

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = float(cases["absf"].median())
        deep = cases[cases["absf"] > med]
        shallow = cases[cases["absf"] <= med]
        if len(deep) == 0 or len(shallow) == 0:
            deep = cases[cases["absf"] >= med]
            shallow = cases[cases["absf"] < med]
        if len(deep) > 0 and len(shallow) > 0:
            sup_val = float(deep["x"].mean() - shallow["x"].mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": "mean short-side drift-adjusted 10-bar return per case",
        "value": mean,
        "statistic": {"name": "t of the mean, cases of one day together", "value": tstat} if tstat is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 over >= 30 cases; reject: mean < 0 with t <= -2 over >= 30 cases",
    }
    supporting = {"name": "deeper-half minus shallower-half mean (split at median |forecast|)",
                  "value": sup_val, "passed": sup_pass}
    counts = {"cases": n_cases, "days": n_days}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} cases, below the plan's minimum of 30."
    elif tstat is None:
        status = "inconclusive"
        decided = "The t-statistic could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main mean is above 0 with t >= 2 over at least 30 cases and the deeper half beats the shallower half."
        else:
            status = "inconclusive"
            decided = "The main mean meets the confirm rule but the supporting check is not above 0, which the plan calls inconclusive."
    elif mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "The main mean is below 0 with t <= -2 over at least 30 cases."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
