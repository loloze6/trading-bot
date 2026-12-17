import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    FC = "forecast"
    PPV = "debug_info.components.down_day_volume.post_pipeline_value"
    H = 2
    MIN_DAYS = 100

    # ---------- 1. situation check: active bars must be down days (1-day return < 0), long side ----------
    n_active = 0
    n_agree = 0
    n_active_unknown = 0
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df[FC], errors="coerce").fillna(0.0)
            ret1 = close / close.shift(1) - 1.0  # inside this window only
            active = fc != 0
            for i in np.where(active.values)[0]:
                r = ret1.iloc[i]
                if pd.isna(r):
                    n_active_unknown += 1
                    continue
                n_active += 1
                if r < 0 and fc.iloc[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Situation = close-to-close 1-day return below 0 recomputed inside each window, expected side long; "
               "active bars whose 1-day return cannot be computed (a window's first bar) are left out of the agreement; "
               "a case is the first nonzero-forecast bar of each non-overlapping 2-bar grid cell (positions 0,2,4,... of each window), "
               "its value is post_pipeline_value; the coin's mean 2-bar return uses the same grid over all its windows; "
               "the slope's t is OLS with day-clustered (CR1) standard errors; thirds are by rank of the forecast "
               "(bottom and top floor(n/3) cases, ties broken by time); the minimum count is 100 distinct case days.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a nonzero forecast are down days (1-day return < 0) "
                           "with a positive (long) forecast, as the plan's situation requires."
                           if agreement is not None else
                           "No active bar could be checked against the plan's down-day situation."),
            "reading": reading,
        }

    # ---------- 2. cases and excess returns ----------
    cases = []  # (coin, timestamp, day, forecast_value, ret2)
    coin_mean = {}
    for coin in sorted(bars.keys()):
        grid_rets = []
        coin_cases = []
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df[FC], errors="coerce").fillna(0.0).values
            ppv = (pd.to_numeric(df[PPV], errors="coerce").values
                   if PPV in df.columns else np.full(len(df), np.nan))
            n = len(df)
            for p in range(0, n, H):
                # coin's grid return (normal drift)
                if p + H < n and np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] != 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
                # case in this cell: first nonzero-forecast bar
                for i in range(p, min(p + H, n)):
                    if fc[i] != 0:
                        if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) \
                                and close[i] != 0 and np.isfinite(ppv[i]):
                            coin_cases.append((coin, ts.iloc[i], ts.iloc[i].normalize(),
                                               float(ppv[i]), close[i + H] / close[i] - 1.0))
                        break
        if len(grid_rets) > 0:
            coin_mean[coin] = float(np.mean(grid_rets))
            for c in coin_cases:
                cases.append(c + (c[4] - coin_mean[coin],))

    n_cases = len(cases)
    days = sorted(set(c[2] for c in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "cases on distinct days": int(n_days)}
    threshold = "confirm: slope > 0 with t >= 2 and top-minus-bottom third > 0; reject: slope < 0 with t <= -2"
    mm_name = "slope of excess 2-bar return on forecast"

    def result(status, slope, tval, sup, decided):
        return {
            "status": status,
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": mm_name,
                             "value": None if slope is None else float(slope),
                             "statistic": None if tval is None else {"name": "day-clustered t", "value": float(tval)},
                             "threshold": threshold},
            "supporting_check": sup,
            "counts": counts,
            "decided_by": decided,
            "reading": reading,
        }

    if n_days < MIN_DAYS:
        return result("not observable", None, None, None,
                      f"Fewer than {MIN_DAYS} cases on distinct days ({n_days}): the plan's minimum count is not reached.")

    cases.sort(key=lambda c: (c[1], c[0]))
    f = np.array([c[3] for c in cases], dtype=float)
    y = np.array([c[5] for c in cases], dtype=float)
    day_lab = np.array([str(c[2]) for c in cases])

    # ---------- OLS slope with day-clustered SE ----------
    slope, tval = None, None
    X = np.column_stack([np.ones(n_cases), f])
    XtX = X.T @ X
    if np.linalg.matrix_rank(XtX) == 2:
        bread = np.linalg.inv(XtX)
        beta = bread @ (X.T @ y)
        e = y - X @ beta
        meat = np.zeros((2, 2))
        uniq = np.unique(day_lab)
        for g in uniq:
            m = day_lab == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        G = len(uniq)
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0)) if G > 1 and n_cases > 2 else 1.0
        V = bread @ meat @ bread * corr
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    # ---------- supporting check: top third minus bottom third ----------
    order = np.argsort(f, kind="mergesort")  # stable: ties kept in time order
    k = n_cases // 3
    sup = {"name": "top-minus-bottom third mean excess 2-bar return (Welch t)", "value": None, "passed": None}
    diff = None
    if k >= 2:
        bot = y[order[:k]]
        top = y[order[-k:]]
        diff = float(np.mean(top) - np.mean(bot))
        wt = stats.ttest_ind(top, bot, equal_var=False)
        sup = {"name": "top-minus-bottom third mean excess 2-bar return (Welch t = %.3f)" % float(wt.statistic),
               "value": diff, "passed": bool(diff > 0)}

    if slope is None or tval is None:
        return result("inconclusive", slope, tval, sup,
                      "The slope's t could not be computed, so neither the confirm nor the reject rule is met.")

    if slope > 0 and tval >= 2:
        if diff is not None and diff > 0:
            return result("confirmed", slope, tval, sup,
                          "The slope is positive with t >= 2 and the top-minus-bottom-third difference is above 0.")
        return result("inconclusive", slope, tval, sup,
                      "The slope has t >= 2 but the top-minus-bottom-third difference is at or below 0 (or not computable).")
    if slope < 0 and tval <= -2:
        return result("rejected", slope, tval, sup, "The slope is negative with t <= -2.")
    return result("inconclusive", slope, tval, sup, "The slope's |t| is below 2.")
