import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0

    def _ordered_windows(wins):
        def key(w):
            s = str(w)
            digits = "".join(ch for ch in s if ch.isdigit())
            return (int(digits) if digits else 0, s)
        return sorted(wins, key=key)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0

    for coin in bars:
        for w in _ordered_windows(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            low = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            vol = pd.to_numeric(df["volume"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            for t in range(n):
                f = fc[t]
                if not np.isfinite(f) or f == 0:
                    continue
                # Need the prior 30 bars and 20 bars before the low's bar, inside the window.
                if t < 30:
                    n_active_uncomputable += 1
                    continue
                seg = low[t - 30:t]
                if not np.all(np.isfinite(seg)) or not np.isfinite(close[t]):
                    n_active_uncomputable += 1
                    continue
                j = t - 30 + int(np.argmin(seg))
                if j < 20:
                    n_active_uncomputable += 1
                    continue
                vseg = vol[j - 20:j]
                if not np.all(np.isfinite(vseg)) or not np.isfinite(vol[j]):
                    n_active_uncomputable += 1
                    continue
                low30 = seg.min()
                mv = vseg.mean()
                if low30 <= 0 or mv <= 0:
                    n_active_uncomputable += 1
                    continue
                dist = (close[t] / low30 - 1.0) * 100.0
                ratio = vol[j] / mv
                in_sit = (-2.0 <= dist <= 2.0) and (ratio >= 1.5)
                n_active += 1
                if in_sit and f > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Situation recomputed per window from prices (close within -2%..+2% of the lowest low of the prior 30 bars, "
               "that low's bar's volume >= 1.5x the mean of the 20 bars before it, first occurrence on ties), active bars "
               "lacking that in-window history left out of the agreement; cases are long bets (forecast rise >= 2 from "
               "its lowest positive level since the last bet, reset at 0), the first per 5-bar grid cell of each window, "
               "with no extra regime filter; the t clusters deviations summed per UTC day with a D/(D-1) correction; "
               "cases at the median forecast are left out of the supporting check; the plan's 'fewer than 20 cases "
               "(on at least 20 distinct days)' is read as a minimum count, so below it the status is not observable.")

    main_name = "mean excess 5-day return of bets over coin's mean 5-day return"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement) if agreement is not None else None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active),
                       "active bars without history": int(n_active_uncomputable)},
            "decided_by": ("Fewer than 90% of the active bars are long bars where the close is within 2% of the prior "
                           "30-day low and that low's day traded at least 1.5x its prior 20-day mean volume."
                           if n_active > 0 else
                           "No active bar could be checked against the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. coin mean 5-day return (non-overlapping grid, all windows) ----------
    coin_mean = {}
    for coin in bars:
        rets = []
        for w in _ordered_windows(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(close) - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. cases ----------
    cases = []  # (excess, forecast, day)
    for coin in bars:
        for w in _ordered_windows(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            ref = 0.0
            used_cells = set()
            for t in range(n):
                f = fc[t]
                is_bet = False
                if f <= 0:
                    ref = 0.0
                else:
                    if f - ref >= BAND:
                        is_bet = True
                        ref = f
                    else:
                        ref = min(ref, f)
                if not is_bet:
                    continue
                cell = t // H
                if cell in used_cells:
                    continue
                used_cells.add(cell)
                if t + H >= n:
                    continue
                a, b = close[t], close[t + H]
                cm = coin_mean.get(coin, np.nan)
                if not (np.isfinite(a) and np.isfinite(b) and a > 0 and np.isfinite(cm)):
                    continue
                if pd.isna(ts.iloc[t]):
                    continue
                day = ts.iloc[t].normalize()
                cases.append((b / a - 1.0 - cm, f, day))

    n_cases = len(cases)
    days = sorted(set(c[2] for c in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_ex = None
    t_stat = None
    if n_cases > 0:
        x = np.array([c[0] for c in cases], dtype=float)
        mean_ex = float(x.mean())
        if n_days >= 2:
            dev = x - mean_ex
            day_sums = pd.Series(dev).groupby([str(c[2]) for c in cases]).sum().to_numpy()
            var = np.sum(day_sums ** 2) / (n_cases ** 2) * (n_days / (n_days - 1))
            se = np.sqrt(var)
            t_stat = float(mean_ex / se) if se > 0 else None

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        fvals = np.array([c[1] for c in cases], dtype=float)
        x = np.array([c[0] for c in cases], dtype=float)
        med = np.median(fvals)
        hi = x[fvals > med]
        lo = x[fvals < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {"name": main_name,
            "value": mean_ex,
            "statistic": {"name": "t of the mean, clustered by day", "value": t_stat} if t_stat is not None else None,
            "threshold": threshold}
    support = {"name": "mean excess above-median forecast minus below-median", "value": sup_val, "passed": sup_pass}
    sit = {"agreement": float(agreement), "passed": True}

    if n_cases < 20 or n_days < 20:
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": support, "counts": counts,
                "decided_by": "The plan's minimum of 20 cases on at least 20 distinct days is not reached.",
                "reading": reading}

    if mean_ex is not None and t_stat is not None and mean_ex > 0 and t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean excess 5-day return > 0 with t >= 2 and the supporting check passes."
    elif mean_ex is not None and t_stat is not None and mean_ex < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Mean excess 5-day return < 0 with t <= -2."
    elif t_stat is not None and t_stat >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": support, "counts": counts,
            "decided_by": decided, "reading": reading}
