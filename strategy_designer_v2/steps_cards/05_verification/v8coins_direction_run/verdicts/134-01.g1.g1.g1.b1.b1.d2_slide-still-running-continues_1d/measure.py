import numpy as np
import pandas as pd
from scipy import stats


def _to_dt(s):
    if np.issubdtype(s.dtype, np.number):
        mx = float(np.nanmax(s.values)) if len(s) else 0.0
        unit = "ms" if mx > 1e11 else "s"
        return pd.to_datetime(s, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def measure(bars):
    H = 10
    MIN_DAYS = 30
    FALL_THR = -2.0
    VOL_N = 20

    total_active = 0
    agree = 0
    unverifiable = 0
    case_rows = []

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        grid_rets = []
        coin_cases = []
        for w in sorted(wins.keys(), key=lambda x: (len(str(x)), str(x))):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            ts = _to_dt(df["timestamp"])

            # --- situation check: fall of bar t-2 in usual 20-day moves <= -2, short side ---
            r1 = close.pct_change(1)
            vol = r1.rolling(VOL_N, min_periods=VOL_N).std()
            fall_a = (r1 / vol).shift(2)          # vol ending at the fall day
            fall_b = r1.shift(2) / vol            # vol ending at today
            active = fc.notna() & (fc != 0)
            for i in np.where(active.values)[0]:
                a, b = fall_a.iloc[i], fall_b.iloc[i]
                if pd.isna(a) and pd.isna(b):
                    unverifiable += 1
                    continue
                total_active += 1
                in_sit = (pd.notna(a) and a <= FALL_THR) or (pd.notna(b) and b <= FALL_THR)
                if in_sit and fc.iloc[i] < 0:
                    agree += 1

            # --- grid of non-overlapping 10-bar returns for the coin's drift ---
            n = len(close)
            for p in range(0, n - H, H):
                c0, c1 = close.iloc[p], close.iloc[p + H]
                if pd.notna(c0) and pd.notna(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)

            # --- cases: forecast <= -2 ---
            for i in np.where((fc <= -2).values)[0]:
                if i + H >= n:
                    continue
                c0, c1 = close.iloc[i], close.iloc[i + H]
                if pd.isna(c0) or pd.isna(c1) or c0 <= 0:
                    continue
                coin_cases.append((ts.iloc[i].normalize(), abs(float(fc.iloc[i])), c1 / c0 - 1.0))

        if coin_cases and grid_rets:
            drift = float(np.mean(grid_rets))
            for d, af, r in coin_cases:
                case_rows.append((d, af, -(r - drift)))

    agreement = (agree / total_active) if total_active > 0 else None
    passed = True if total_active == 0 else (agreement >= 0.9)
    sit = {"agreement": agreement, "passed": bool(passed)}

    reading = ("The fall day is recomputed from closes as the 1-bar return of bar t-2 over the 20-bar standard deviation "
               "of 1-bar returns (accepted with the deviation ending either at t-2 or at t, active bars without enough "
               "history left out of the check); a case is a bar with forecast <= -2 whose 10-bar forward return lies inside "
               "its window, the drift is the coin's mean 10-bar return on each window's grid 0,10,20,..., the t uses "
               "deviations summed per day (clustered by day), the minimum is 30 distinct days, and the Spearman uses every case.")

    mm_name = "mean short-side unusual 10-bar move of short bets (forecast <= -2)"
    thr = "confirm: mean > 0 with t >= 2 over >= 30 cases (distinct days); reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": sit,
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars checked": int(total_active), "active bars unverifiable": int(unverifiable)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars two days after a fall of "
                           "at least 2 usual daily moves, so the config does not do what the Fidelity's situation says."),
            "reading": reading,
        }

    n_cases = len(case_rows)
    days = sorted(set(r[0] for r in case_rows))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_v = None
    t_v = None
    rho = None
    if n_cases > 0:
        u = np.array([r[2] for r in case_rows], dtype=float)
        af = np.array([r[1] for r in case_rows], dtype=float)
        mean_v = float(u.mean())
        dev = pd.Series(u - mean_v).groupby([r[0] for r in case_rows]).sum().values
        D = len(dev)
        if D > 1:
            se = np.sqrt(D / (D - 1) * np.sum(dev ** 2)) / n_cases
            t_v = float(mean_v / se) if se > 0 else None
        if n_cases > 2 and np.std(af) > 0 and np.std(u) > 0:
            rho = float(stats.spearmanr(af, u).correlation)

    sup_pass = None if rho is None else bool(rho > 0)
    out = {
        "situation_check": sit,
        "main_measure": {"name": mm_name, "value": mean_v,
                         "statistic": ({"name": "t of the mean, cases of a day summed", "value": t_v}
                                       if t_v is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "Spearman |forecast| vs short-side unusual move", "value": rho, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < MIN_DAYS or n_days < MIN_DAYS:
        out["status"] = "not observable"
        out["decided_by"] = f"Only {n_days} distinct days of cases ({n_cases} cases), below the plan's minimum of 30."
        return out

    if t_v is not None and mean_v > 0 and t_v >= 2:
        if sup_pass:
            out["status"] = "confirmed"
            out["decided_by"] = "The mean short-side unusual move is above 0 with t >= 2 over at least 30 cases and the Spearman correlation is above 0."
        else:
            out["status"] = "inconclusive"
            out["decided_by"] = "A confirming t (>= 2, mean above 0) but the Spearman correlation is not above 0."
        return out
    if t_v is not None and mean_v < 0 and t_v <= -2:
        out["status"] = "rejected"
        out["decided_by"] = "The mean short-side unusual move is below 0 with t <= -2 over at least 30 cases."
        return out
    out["status"] = "inconclusive"
    out["decided_by"] = "The t of the mean short-side unusual move lies between -2 and 2."
    return out
