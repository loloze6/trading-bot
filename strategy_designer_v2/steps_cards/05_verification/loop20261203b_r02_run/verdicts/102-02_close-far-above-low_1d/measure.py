import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    LOC_THR = 0.667
    MIN_DAYS = 30
    EPS = 1e-9

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            hi = df["high"].astype(float).values
            lo = df["low"].astype(float).values
            cl = df["close"].astype(float).values
            fc = df["forecast"].astype(float).values
            rng = hi - lo
            with np.errstate(divide="ignore", invalid="ignore"):
                loc = np.where(rng > 0, (cl - lo) / rng, np.nan)
            active = np.isfinite(fc) & (fc != 0)
            in_sit = np.isfinite(loc) & (loc >= LOC_THR - EPS)
            n_active += int(active.sum())
            n_agree += int((active & in_sit & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess 3-bar return of signal cases over the coin's mean 3-bar return (before costs)"
    thr_text = "confirm: mean > 0 with t >= 2 on >= 30 independent days and positive slope; reject: mean < 0 with t <= -2 on >= 30 independent days"
    sup_name = "OLS slope of cases' excess 3-bar return on forecast at signal bar"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_text},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           "Fewer than 90% of bars with a non-zero forecast are long bars whose close sits at or above 0.667 of the day's range, as the Fidelity's situation requires."),
            "reading": "Situation computed from prices as (close-low)/(high-low) >= 0.667 with a long (positive) forecast; regime not part of this check.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, excess, forecast)
    for coin, wins in bars.items():
        # coin's mean 3-bar return over all windows, on the non-overlapping grid
        grid_rets = []
        for w, df in wins.items():
            cl = df["close"].astype(float).values
            for p in range(0, len(cl) - H, H):
                if np.isfinite(cl[p]) and np.isfinite(cl[p + H]) and cl[p] > 0:
                    grid_rets.append(cl[p + H] / cl[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            cl = df["close"].astype(float).values
            fc = df["forecast"].astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").values
            n = len(df)
            # bets: rise of the long forecast of at least the band from its lowest level since the last bet
            base = 0.0
            signal = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f <= 0:
                    base = 0.0
                    continue
                if f - base >= BAND - EPS:
                    signal[i] = True
                    base = f
                else:
                    base = min(base, f)
            seen_cells = set()
            for i in range(n):
                if not signal[i]:
                    continue
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                if not (np.isfinite(cl[i]) and np.isfinite(cl[i + H]) and cl[i] > 0):
                    continue
                r = cl[i + H] / cl[i] - 1.0
                cases.append((days[i], r - drift, float(fc[i])))

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "ex", "fc"])
        mean_ex = float(cdf["ex"].mean())
        dev = cdf["ex"] - mean_ex
        S = dev.groupby(cdf["day"]).sum().values
        G = len(S)
        if G > 1 and n_cases > 0:
            se = np.sqrt(G / (G - 1.0) * np.sum(S ** 2)) / n_cases
            t = float(mean_ex / se) if se > 0 else None
        else:
            t = None
        if n_cases >= 2 and np.var(cdf["fc"].values) > 0:
            slope = float(np.polyfit(cdf["fc"].values, cdf["ex"].values, 1)[0])
        else:
            slope = None
    else:
        mean_ex, t, slope, G = None, None, None, 0

    slope_pass = (slope > 0) if slope is not None else None
    counts = {"independent days of cases": int(G), "cases": int(n_cases)}

    if G < MIN_DAYS or t is None:
        status = "not observable"
        decided = f"Only {G} independent days of cases, below the plan's minimum of 30."
    elif mean_ex > 0 and t >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "Mean excess 3-bar return above 0 with t >= 2 on at least 30 independent days, and the supporting slope is positive."
        else:
            status = "inconclusive"
            decided = "Confirming mean (t >= 2) but the supporting slope is not positive, which the plan calls inconclusive."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "Mean excess 3-bar return below 0 with t <= -2 on at least 30 independent days."
    else:
        status = "inconclusive"
        decided = "t between -2 and 2 on at least 30 independent days, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, deviations summed per day", "value": t} if t is not None else None),
            "threshold": thr_text,
        },
        "supporting_check": {"name": sup_name, "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": "A signal is a rise of the positive forecast of at least 2 points from its lowest level since the last bet (reset to 0 when flat), the first per 3-bar grid cell of each window counted from its first row, with signals lacking 3 bars ahead in the window dropped; the t uses the per-case mean with a day-clustered standard error (deviations summed per day, G/(G-1) correction) and the slope is ordinary least squares over the cases.",
    }
