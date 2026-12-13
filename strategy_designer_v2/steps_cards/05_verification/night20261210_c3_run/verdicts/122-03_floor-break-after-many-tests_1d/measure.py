import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    PERIOD = 20
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_unverifiable = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            d = df.copy().reset_index(drop=True)
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            d["close"] = pd.to_numeric(d["close"], errors="coerce")
            d["low"] = pd.to_numeric(d["low"], errors="coerce")
            prior_low = d["low"].shift(1).rolling(PERIOD, min_periods=PERIOD).min()
            d["_prior_low"] = prior_low
            prepared[coin][w] = d

            active = d["forecast"] != 0
            verifiable = prior_low.notna() & d["close"].notna()
            n_unverifiable += int((active & ~verifiable).sum())
            act_v = active & verifiable
            situation = d["close"] < prior_low
            n_active += int(act_v.sum())
            n_agree += int((act_v & situation & (d["forecast"] < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = (
        "The floor break is recomputed per window as close below the minimum low of the 20 prior bars of the same window, "
        "active bars whose 20 prior bars are not all in the window are left out of the agreement; a case is the first "
        "short bet (forecast rising in size by at least 2 points from its lowest short level since the last bet, reset "
        "to 0 when not short) in each 5-bar grid cell of its window, its 5-bar return taken from that bar's close inside "
        "the window, the drift is the coin's mean 5-bar return on the non-overlapping grid of all its windows, the t is "
        "the mean over a standard error with case deviations summed per UTC day, and the median split puts |forecast| "
        "above the median in the larger half and the rest in the smaller half."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars unverifiable": n_unverifiable},
            "decided_by": "Fewer than 90 % of the active bars are short bars where the close is below the lowest low "
                          "of the prior 20 days, so the forecast does not do what the plan's situation says.",
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # drift per coin
    drift = {}
    for coin, wins in prepared.items():
        rets = []
        for w, d in wins.items():
            c = d["close"].values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (unusual move, |forecast|, day)
    for coin, wins in prepared.items():
        for w, d in wins.items():
            f = d["forecast"].values
            c = d["close"].values
            ts = d["timestamp"]
            ref = 0.0
            used_cells = set()
            n = len(d)
            for i in range(n):
                fi = f[i]
                if fi < 0:
                    s = -fi
                    if s - ref >= BAND - 1e-12:
                        ref = s
                        cell = i // H
                        if cell in used_cells:
                            continue
                        used_cells.add(cell)
                        if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0 \
                                and np.isfinite(drift[coin]):
                            r = c[i + H] / c[i] - 1.0
                            u = -(r - drift[coin])
                            cases.append((u, s, ts.iloc[i].strftime("%Y-%m-%d")))
                    else:
                        ref = min(ref, s)
                else:
                    ref = 0.0

    n_cases = len(cases)
    days = sorted(set(x[2] for x in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_u = None
    t_val = None
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        u = np.array([x[0] for x in cases], dtype=float)
        a = np.array([x[1] for x in cases], dtype=float)
        dd = np.array([x[2] for x in cases])
        mean_u = float(u.mean())
        dev = u - mean_u
        day_sums = pd.Series(dev).groupby(dd).sum().values
        G = len(day_sums)
        if G > 1:
            var = (day_sums ** 2).sum() * G / (G - 1) / (n_cases ** 2)
            se = np.sqrt(var)
            t_val = float(mean_u / se) if se > 0 else None
        med = float(np.median(a))
        hi = u[a > med]
        lo = u[a <= med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": "mean unusual 5-bar short move per case (drift removed)",
        "value": mean_u,
        "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val}
                      if t_val is not None else None),
        "threshold": "confirm: mean above 0 with t >= 2 and supporting check passing; reject: t <= -2; otherwise inconclusive",
    }
    support = {
        "name": "mean unusual short move, |forecast| above median minus at or below median",
        "value": sup_val,
        "passed": sup_pass,
    }

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of {MIN_CASES} cases on {MIN_DAYS} distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean unusual short move could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual short move is above 0 with t >= 2 and the larger-count half has the larger mean."
    elif t_val <= -2:
        status = "rejected"
        decided = "The mean unusual short move has a t of -2 or less: the coin rises more than its drift after such breaks."
    elif mean_u > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "The main measure meets the confirm rule but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual short move lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
