import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 8
    RAW = "debug_info.components.day_turn_fade.last_history_value"
    MIN_DAYS = 500

    def to_ts(s):
        if np.issubdtype(s.dtype, np.number):
            v = s.astype(float)
            unit = "ms" if np.nanmax(np.abs(v.values)) > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- situation check + case collection ----------
    n_active = 0
    n_agree = 0
    cases = []  # (coin, day, forecast, raw outcome)
    coin_mean_h = {}

    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            ts = to_ts(df["timestamp"])
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            n = len(df)

            # coin's mean 8-bar return: non-overlapping grid 0, 8, 16, ... of each window
            for i in range(0, n - H, H):
                if close[i] > 0 and np.isfinite(close[i]) and np.isfinite(close[i + H]):
                    grid_rets.append(close[i + H] / close[i] - 1.0)

            # situation: the coming bar starts at 00:00 UTC
            next_start = ts + pd.Timedelta(hours=1)
            is_turn = (next_start.dt.hour == 0).values

            # raw scaled move: recorded raw value, else the 4-bar return from prices
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(n, np.nan)
            ret4 = np.full(n, np.nan)
            if n > 4:
                ret4[4:] = close[4:] / close[:-4] - 1.0
            move = np.where(np.isfinite(raw), raw, ret4)
            expected = -np.sign(move)  # fade the move

            active = fc != 0
            n_active += int(active.sum())
            agree = active & is_turn & np.isfinite(move) & (np.sign(fc) == expected) & (expected != 0)
            n_agree += int(agree.sum())

            days = next_start.dt.strftime("%Y-%m-%d").values
            for i in np.where(active & is_turn)[0]:
                if i + H < n and np.isfinite(close[i + H]) and close[i] > 0:
                    cases.append((coin, days[i], float(fc[i]), close[i + H] / close[i] - 1.0))
        coin_mean_h[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    reading = ("Situation bars are those whose next hourly bar starts at 00:00 UTC, the expected side is minus the sign of the "
               "recorded raw scaled 4-bar move (price 4-bar return where unrecorded); the slope's t is clustered by the UTC day "
               "the case's close falls on (CR1 correction), the halves are |forecast| above the median versus at or below it, "
               "the size check's Welch t is on per-case directional excess returns, and the 500-day minimum counts distinct days "
               "of cases with an 8-bar outcome inside their window.")
    thr = "confirm: slope > 0 with t >= 2 and larger half above smaller half; reject: slope < 0 with t <= -2, or larger half below smaller with Welch t <= -2"
    mm_name = "OLS slope of 8-bar excess return on forecast (day-clustered t)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are day-turn bars (coming bar at 00:00 UTC) "
                           "with a forecast fading the scaled 4-hour move, below the 90 % required."),
            "reading": reading,
        }

    df = pd.DataFrame(cases, columns=["coin", "day", "f", "r"])
    if len(df):
        df["y"] = df["r"] - df["coin"].map(coin_mean_h)
        df = df[np.isfinite(df["y"]) & np.isfinite(df["f"])]
    n_cases = int(len(df))
    n_days = int(df["day"].nunique()) if n_cases else 0

    # ---------- main measure: slope with day-clustered t ----------
    slope = None
    t_slope = None
    if n_cases >= 3 and df["f"].nunique() > 1:
        X = np.column_stack([np.ones(n_cases), df["f"].values])
        y = df["y"].values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        groups = df["day"].values
        G = 0
        for g in pd.unique(groups):
            m = groups == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
            G += 1
        K = 2
        corr = (G / (G - 1)) * ((n_cases - 1) / (n_cases - K)) if G > 1 and n_cases > K else 1.0
        V = XtX_inv @ meat @ XtX_inv * corr
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None

    # ---------- supporting check ----------
    diff = None
    welch_t = None
    large_mean = small_mean = None
    n_large = n_small = 0
    if n_cases:
        a = df["f"].abs()
        med = float(a.median())
        d = np.sign(df["f"].values) * df["y"].values
        large = d[(a > med).values]
        small = d[(a <= med).values]
        n_large, n_small = int(len(large)), int(len(small))
        if n_large > 0 and n_small > 0:
            large_mean, small_mean = float(large.mean()), float(small.mean())
            diff = large_mean - small_mean
            if n_large > 1 and n_small > 1:
                tt = stats.ttest_ind(large, small, equal_var=False)
                welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
    sup_pass = None if diff is None else bool(diff > 0)

    counts = {"distinct days with cases": n_days, "cases": n_cases,
              "larger-half cases": n_large, "smaller-half cases": n_small}

    # ---------- decision ----------
    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, below the required 500."
    elif slope is not None and t_slope is not None and slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "Reject rule: the slope is negative with t <= -2, so the move continues."
    elif diff is not None and welch_t is not None and diff < 0 and welch_t <= -2:
        status = "rejected"
        decided = "Reject rule: the larger half's mean directional excess return is below the smaller half's with Welch t <= -2."
    elif slope is not None and t_slope is not None and slope > 0 and t_slope >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Confirm rule: the slope is positive with t >= 2 and the larger half's mean directional excess return is above the smaller half's."
        else:
            status = "inconclusive"
            decided = "Inconclusive rule: a positive slope with t >= 2 whose size check fails without Welch t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's |t| is below 2 and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": mm_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "day-clustered t of the slope", "value": t_slope},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "larger-|forecast| half minus smaller half, mean directional excess 8-bar return",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
