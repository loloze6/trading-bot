import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_CASE_DAYS = 30

    reading = (
        "Situation is read as the Fidelity's down day (close below open, recomputed from prices because the detector "
        "component is not recorded) on the long side, without the width grade or the regime; a case is a bet as in "
        "forecast.md 7 (a positive forecast rise of at least 2 points from its lowest positive level since the last "
        "bet, from 0 after a flat bar), the first such bet in each 5-bar grid cell counted from each window's first "
        "row, with a full 5-bar return inside the window; the normal drift is the coin's mean non-overlapping 5-bar "
        "return over all its windows; the day-clustered t uses per-day summed deviations with a D/(D-1) correction; "
        "the supporting check compares cases strictly above against strictly below the cases' median forecast; and "
        "the plan's 'fewer than 30 case-days' minimum is applied as 'not observable', per the workflow's rule on "
        "minimum counts."
    )

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = _num(df["forecast"]).fillna(0.0).values
            o = _num(df["open"]).values
            c = _num(df["close"]).values
            active = f != 0
            down = (o - c) > 0
            situ = down & (f > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        if agreement is None:
            msg = ("The book has no active bar, so whether its forecast follows the plan's down day on the long side "
                   "cannot be checked.")
        else:
            msg = (f"Only {agreement:.1%} of the bars with a non-zero forecast are down days (close below open) with a "
                   f"positive forecast, below the 90% the plan's long-on-down-days situation requires.")
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {
                "name": "mean excess 5-bar return of cases over the coin's normal drift",
                "value": None,
                "statistic": None,
                "threshold": "confirm: mean > 0 with day-grouped t >= 2 and supporting check; reject: mean < 0 with t <= -2",
            },
            "supporting_check": None,
            "counts": {"case-days": None},
            "decided_by": msg,
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_rows = []  # (day, forecast, excess)
    for coin, wins in bars.items():
        # normal drift: non-overlapping 5-bar returns over all windows of the coin
        drift_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = _num(df["close"]).values
            for i in range(0, len(c) - H, H):
                a, b = c[i], c[i + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    drift_rets.append(b / a - 1.0)
        if len(drift_rets) == 0:
            continue
        drift = float(np.mean(drift_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = _num(df["forecast"]).fillna(0.0).values
            c = _num(df["close"]).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(f)
            ref = 0.0
            taken_cells = set()
            for t in range(n):
                ft = f[t]
                is_bet = False
                if ft <= 0:
                    ref = 0.0
                else:
                    if ft - ref >= BAND:
                        is_bet = True
                        ref = ft
                    else:
                        ref = min(ref, ft)
                if not is_bet:
                    continue
                cell = t // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if t + H >= n:
                    continue
                a, b = c[t], c[t + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                if pd.isna(ts.iloc[t]):
                    continue
                excess = (b / a - 1.0) - drift
                day = ts.iloc[t].strftime("%Y-%m-%d")
                case_rows.append((day, float(ft), float(excess)))

    n_cases = len(case_rows)
    days = sorted(set(r[0] for r in case_rows))
    n_days = len(days)
    counts = {"case-days": int(n_days), "cases": int(n_cases)}

    mean_ex = None
    t_stat = None
    if n_cases > 0:
        x = np.array([r[2] for r in case_rows])
        mean_ex = float(x.mean())
        if n_days >= 2:
            dev = pd.Series(x - mean_ex).groupby([r[0] for r in case_rows]).sum().values
            var_mean = (np.sum(dev ** 2) / n_cases ** 2) * (n_days / (n_days - 1))
            if var_mean > 0:
                t_stat = float(mean_ex / np.sqrt(var_mean))

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        fc = np.array([r[1] for r in case_rows])
        x = np.array([r[2] for r in case_rows])
        med = np.median(fc)
        hi = x[fc > med]
        lo = x[fc < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    threshold = "confirm: mean > 0 with day-grouped t >= 2 and supporting check passing; reject: mean < 0 with t <= -2; at least 30 case-days"

    if n_days < MIN_CASE_DAYS:
        status = "not observable"
        decided = f"Only {n_days} case-days, fewer than the plan's minimum of 30, so the data could not show the idea."
    elif t_stat is None or mean_ex is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_stat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean excess 5-bar return above 0 with t >= 2 and the wider-day cases beating the narrower ones: the confirm rule."
        else:
            status = "inconclusive"
            decided = "A confirming t (mean above 0, t >= 2) with the supporting check failing: the plan's inconclusive rule."
    elif mean_ex < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Mean excess 5-bar return below 0 with t <= -2: the reject rule."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or the sign and t disagree): the plan's inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "mean excess 5-bar return of cases over the coin's normal drift",
            "value": mean_ex,
            "statistic": None if t_stat is None else {"name": "t of the mean, cases grouped by day", "value": t_stat},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess of cases above median forecast minus below median",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
