import numpy as np
import pandas as pd


def measure(bars):
    H = 3                # plan horizon, in bars
    BAND = 2.0           # min_allocation_change default (forecast points)
    VOL_MIN = 1.5
    EPS = 1e-9
    BK_COL = "debug_info.components.breakout.last_history_value"
    VOL_COL = "debug_info.components.volume.last_history_value"

    def _ts(s):
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if s.dropna().abs().median() > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            high = df["high"].astype(float)
            low = df["low"].astype(float)
            vol = df["volume"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)

            # Recomputed from prices, used only where the component is not recorded.
            prior_high = high.shift(1).rolling(6, min_periods=6).max()
            rng = (high - low).shift(1).rolling(30, min_periods=30).mean()
            bk_re = (close - prior_high) / rng
            vr_re = vol / vol.shift(1).rolling(30, min_periods=30).mean()

            if BK_COL in df.columns:
                bk = pd.to_numeric(df[BK_COL], errors="coerce").where(lambda x: x.notna(), bk_re)
            else:
                bk = bk_re
            if VOL_COL in df.columns:
                vr = pd.to_numeric(df[VOL_COL], errors="coerce").where(lambda x: x.notna(), vr_re)
            else:
                vr = vr_re

            situation = (bk > 0) & (vr >= VOL_MIN - EPS)
            active = fc != 0
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean 3-bar excess return of long bets over the coin's normal 3-bar drift"
    threshold = "confirm: mean > 0 with day-grouped t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the close "
                           "is above the prior 6-bar high with volume at least 1.5x its prior 30-bar mean."),
            "reading": "Situation taken from recorded raw component values, recomputed from prices where missing.",
        }

    # ---------------- 2. criterion ----------------
    case_rows = []  # (coin, ret, forecast, day)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = _ts(df["timestamp"])
            n = len(df)

            # Coin's normal drift: non-overlapping 3-bar grid, positions 0, 3, 6, ...
            for i in range(0, n - H, H):
                if close[i] > 0 and np.isfinite(close[i]) and np.isfinite(close[i + H]):
                    grid_rets.append(close[i + H] / close[i] - 1.0)

            # Long bets: a rise of the forecast of at least the band from its lowest long level since the last bet.
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND - EPS:
                    bet[i] = True
                    ref = f
                else:
                    ref = min(ref, f)

            # One case per grid cell [3k, 3k+3): the first bet in the cell, return from its close.
            for k in range(0, n, H):
                idx = np.where(bet[k:k + H])[0]
                if len(idx) == 0:
                    continue
                i = k + int(idx[0])
                if i + H >= n:
                    continue
                if not (close[i] > 0 and np.isfinite(close[i]) and np.isfinite(close[i + H])):
                    continue
                r = close[i + H] / close[i] - 1.0
                coin_cases.append((coin, r, float(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan
        case_rows.extend(coin_cases)

    cases = pd.DataFrame(case_rows, columns=["coin", "ret", "fc", "day"])
    if len(cases):
        cases["excess"] = cases["ret"] - cases["coin"].map(drift)
        cases = cases.dropna(subset=["excess"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t = None
    if n_cases >= 2:
        dev = cases["excess"] - mean_ex
        s_day = dev.groupby(cases["day"]).sum()
        se = np.sqrt(float((s_day ** 2).sum())) / n_cases
        t = float(mean_ex / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = cases["fc"].median()
        above = cases.loc[cases["fc"] > med, "excess"]
        below = cases.loc[cases["fc"] < med, "excess"]
        if len(above) and len(below):
            sup_val = float(above.mean() - below.mean())
            sup_pass = bool(sup_val > 0)

    reading = ("A case is the first long bet (forecast rise >= 2 points from its lowest long level since the last bet) "
               "in each non-overlapping 3-bar grid cell, returned from its own close; drift is the coin's mean 3-bar "
               "return on that grid over all windows; t groups cases by UTC date with day-summed deviations and no "
               "small-sample factor; the median split uses strictly above/below; the plan's minimums (100 cases, "
               "60 days) give 'not observable'.")

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan's minimum of 100 cases on 60 distinct days is not reached "
                   f"({n_cases} cases, {n_days} days).")
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed."
    elif mean_ex > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean excess return is positive with t >= 2, and the supporting check is above 0."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess return is negative with t <= -2."
    elif mean_ex > 0 and t >= 2:
        status = "inconclusive"
        decided = "A confirming t, but the supporting check is at or below 0 (or not computable), so inconclusive."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t is None else {"name": "t of the mean, cases grouped by day", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess of cases above median forecast minus below median",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"cases": n_cases, "distinct days": n_days},
        "decided_by": decided,
        "reading": reading,
    }
