import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0

    def _sorted_windows(d):
        def key(w):
            try:
                return int(str(w).lstrip("w"))
            except Exception:
                return str(w)
        return sorted(d.keys(), key=key)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_undeterminable = 0
    for coin in bars:
        for w in _sorted_windows(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            coin_ret3 = close / close.shift(3) - 1.0
            other_cols = [c for c in df.columns if c.startswith("other_close_")]
            ups = []
            valids = []
            for c in other_cols:
                oc = pd.to_numeric(df[c], errors="coerce")
                r = oc / oc.shift(3) - 1.0
                valids.append(r.notna().astype(float).values)
                ups.append((r > 0).astype(float).where(r.notna(), 0.0).values)
            if other_cols:
                n_valid = np.sum(np.vstack(valids), axis=0)
                n_up = np.sum(np.vstack(ups), axis=0)
                share = np.where(n_valid > 0, n_up / np.where(n_valid > 0, n_valid, 1), np.nan)
            else:
                share = np.full(len(df), np.nan)
            cr = coin_ret3.values
            determinable = (~np.isnan(cr)) & (~np.isnan(share))
            situation = determinable & (np.nan_to_num(cr, nan=0.0) > 0) & (np.nan_to_num(share, nan=0.0) > 0.5)
            active = fc.values != 0
            n_active_undeterminable += int(np.sum(active & ~determinable))
            act_det = active & determinable
            n_active += int(np.sum(act_det))
            n_agree += int(np.sum(act_det & situation & (fc.values < 0)))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading_parts = [
        "Situation recomputed from closes inside each window (coin 3-bar return > 0 and share of other coins with a valid 3-bar return that rose > 0.5), active bars whose 3-bar history is not in the window left out of the agreement",
        "a case is the first short bet (forecast magnitude rising >= 2 points above its lowest level since the last bet, reset to 0 when flat) in each 5-bar grid cell from each window's first row, dropped if the 5-bar return leaves the window",
        "drift is the mean of the coin's non-overlapping 5-bar returns over all its windows",
        "t uses the case deviations summed per UTC day (clustered standard error with G/(G-1) correction)",
        "the supporting split puts cases with |forecast| strictly above the median in the upper half and the rest in the lower half",
    ]
    reading = "; ".join(reading_parts) + "."

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars not determinable": n_active_undeterminable},
            "decided_by": "Fewer than 90% of the active bars are bars where the coin rose over 3 bars with more than half of the other coins rising, on the short side, so the config does not do what the plan's Fidelity says.",
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, unusual, |forecast|)
    for coin in bars:
        wins = _sorted_windows(bars[coin])
        # drift
        grid_rets = []
        for w in wins:
            df = bars[coin][w].reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(close) - H, H):
                a, b = close[i], close[i + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w in wins:
            df = bars[coin][w].reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            # bet detection on the short side
            bets = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                m = -fc[i] if fc[i] < 0 else 0.0
                if m <= 0:
                    ref = 0.0
                    continue
                if m - ref >= BAND:
                    bets[i] = True
                    ref = m
                else:
                    ref = min(ref, m)
            for start in range(0, n, H):
                idx = np.where(bets[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                a, b = close[t], close[t + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                ret = b / a - 1.0
                unusual = -(ret - drift)
                cases.append((ts.iloc[t].date().isoformat(), unusual, abs(fc[t])))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_u = None
    t_stat = None
    if n_cases > 0:
        u = np.array([c[1] for c in cases])
        mean_u = float(np.mean(u))
        dev = u - mean_u
        day_sum = {}
        for (d, _, _), dv in zip(cases, dev):
            day_sum[d] = day_sum.get(d, 0.0) + dv
        G = len(day_sum)
        if G > 1:
            S = np.array(list(day_sum.values()))
            var = np.sum(S ** 2) / (n_cases ** 2) * G / (G - 1)
            se = np.sqrt(var)
            t_stat = float(mean_u / se) if se > 0 else None

    sup_value = None
    sup_passed = None
    if n_cases >= 2:
        absf = np.array([c[2] for c in cases])
        u = np.array([c[1] for c in cases])
        med = np.median(absf)
        up = u[absf > med]
        lo = u[absf <= med]
        if len(up) > 0 and len(lo) > 0:
            sup_value = float(np.mean(up) - np.mean(lo))
            sup_passed = bool(sup_value > 0)
        else:
            sup_passed = False

    main = {
        "name": "mean unusual 5-day move in the short direction",
        "value": mean_u,
        "statistic": {"name": "t of the mean, cases summed per day", "value": t_stat} if t_stat is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 and supporting check passed; reject: t <= -2; otherwise inconclusive",
    }
    supporting = {
        "name": "upper minus lower half by |forecast| at signal, mean unusual move",
        "value": sup_value,
        "passed": sup_passed,
    }

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided_by = "The plan's minimum of 30 cases and 20 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days)
    elif t_stat is None:
        status = "inconclusive"
        decided_by = "The t of the mean unusual move could not be computed, so it is not outside -2..2."
    elif t_stat >= 2 and mean_u > 0 and sup_passed:
        status = "confirmed"
        decided_by = "The mean unusual move is positive with t >= 2 and the upper |forecast| half beats the lower half."
    elif t_stat <= -2:
        status = "rejected"
        decided_by = "The mean unusual move has t <= -2: the coin rises beyond its drift after broad 3-day rallies in choppy markets."
    elif t_stat >= 2 and mean_u > 0:
        status = "inconclusive"
        decided_by = "The mean unusual move is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided_by = "The t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
