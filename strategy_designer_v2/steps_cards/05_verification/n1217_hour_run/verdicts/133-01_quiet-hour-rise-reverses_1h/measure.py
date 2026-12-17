import numpy as np
import pandas as pd


def measure(bars):
    H = 8
    BAND = 2.0
    RAW = "debug_info.components.quiet_rise.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            active = f != 0
            if not active.any():
                continue
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            busy = (df["regime"].astype(str).values == "mean_reversion")
            situ = busy & np.isfinite(raw) & (raw > 0)
            ok = active & situ & (f < 0)
            n_active += int(active.sum())
            n_agree += int(ok.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual 8-bar move of short bets, in the short direction, before costs"
    threshold = "confirm: mean > 0 with t >= 2 and larger-|forecast| half above smaller half; reject: mean < 0 with t <= -2"
    reading = ("Busy hours are read from the detector's `regime` column (mean_reversion) because the detector's component "
               "is not recorded, the quiet-hour rise is raw quiet_rise > 0; a case is the first short bet (rise of the short "
               "forecast of >= 2 points from its low since the last bet) in each 8-bar grid cell of a window, t is the mean over "
               "a standard error with the cases' deviations summed per UTC day (clustered by day), the halves are |forecast| above "
               "the median vs at or below it, and the plan's 'fewer than 100 days' rule is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars in busy hours after a "
                           "quiet-hour rise (raw quiet_rise > 0), so the config does not do what the Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. drift per coin ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            idx = np.arange(0, len(c) - H, H)
            r = c[idx + H] / c[idx] - 1.0
            rets.extend(list(r[np.isfinite(r)]))
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. cases ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.strftime("%Y-%m-%d").values
            n = len(df)
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                m = -f[i] if f[i] < 0 else 0.0
                if m <= 0:
                    ref = 0.0
                    continue
                if m - ref >= BAND:
                    bet[i] = True
                    ref = m
                else:
                    ref = min(ref, m)
            seen = set()
            for i in np.where(bet)[0]:
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= n:
                    continue
                r = c[i + H] / c[i] - 1.0
                if not np.isfinite(r) or not np.isfinite(drift.get(coin, np.nan)):
                    continue
                rows.append((coin, days[i], -(r - drift[coin]), abs(f[i])))

    n_cases = len(rows)
    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct days with cases": 0, "cases": 0},
            "decided_by": "No short bet cases: the minimum of 100 distinct days with cases is not reached.",
            "reading": reading,
        }

    cases = pd.DataFrame(rows, columns=["coin", "day", "u", "absf"])
    n_days = int(cases["day"].nunique())
    mean_u = float(cases["u"].mean())
    dev = cases["u"] - mean_u
    day_sums = dev.groupby(cases["day"]).sum().values
    D = len(day_sums)
    if D > 1:
        se = np.sqrt(np.sum(day_sums ** 2) * D / (D - 1)) / n_cases
        t = float(mean_u / se) if se > 0 else None
    else:
        t = None

    med = float(cases["absf"].median())
    big = cases.loc[cases["absf"] > med, "u"]
    small = cases.loc[cases["absf"] <= med, "u"]
    if len(big) > 0 and len(small) > 0:
        diff = float(big.mean() - small.mean())
        sup_passed = bool(diff > 0)
    else:
        diff = None
        sup_passed = False

    counts = {"distinct days with cases": n_days, "cases": n_cases,
              "larger half cases": int(len(big)), "smaller half cases": int(len(small))}

    if n_days < 100:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, below the plan's minimum of 100."
    elif t is not None and mean_u > 0 and t >= 2 and sup_passed:
        status = "confirmed"
        decided = "Mean unusual move above 0 with t >= 2 and the larger-forecast half's mean above the smaller half's."
    elif t is not None and mean_u < 0 and t <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2: quiet-hour rises continue through the busy hours."
    elif t is not None and mean_u > 0 and t >= 2:
        status = "inconclusive"
        decided = "Confirming t but the size check fails (larger-forecast half not above the smaller half)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_u,
                         "statistic": ({"name": "t of the mean, cases summed per day", "value": t}
                                       if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "larger-|forecast| half mean minus smaller half mean",
                             "value": diff, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
