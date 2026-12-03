import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    BAND = 2.0
    RAW = "debug_info.components.scaled_fall.last_history_value"
    MIN_DAYS = 30

    # ---------- 1. Situation check: active bars must be one-day falls (scaled), on the short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            ret1 = close.pct_change(1)
            vol30 = ret1.rolling(30, min_periods=30).std()
            recomputed = ret1 / vol30
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            situation = raw < 0  # a one-day fall in usual moves
            agree = active & situation & (fc < 0)  # expected side: short
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean short-side unusual 20-bar move per bet",
                             "value": None, "statistic": None,
                             "threshold": "confirm: mean > 0 with day-clustered t >= 2 and slope t >= 1; reject: t <= -2 or slope t <= -2"},
            "supporting_check": None,
            "counts": {"separate days with cases": 0, "cases": 0},
            "decided_by": "The forecast is never active, so there are no bets and fewer than 30 separate days with cases.",
            "reading": "With no active bar the situation check cannot be made and no case exists.",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {},
            "decided_by": "Fewer than 90 % of the active bars are short forecasts on a day whose return over its 30-day standard deviation is negative, as the Fidelity's one-day fall on the short side requires.",
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    case_rows = []  # (coin, day, forward return, forecast size)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            n = len(df)
            for i in range(0, n, H):
                if i + H < n and close[i] > 0 and np.isfinite(close[i]) and np.isfinite(close[i + H]):
                    grid_rets.append(close[i + H] / close[i] - 1.0)
        drift[coin] = float(np.mean(grid_rets)) if len(grid_rets) else np.nan

        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            # bets on the short side: rise in short size of >= BAND from lowest level since last bet
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f >= 0:
                    ref = 0.0
                    continue
                m = -f
                if m - ref >= BAND:
                    bet[i] = True
                    ref = m
                else:
                    ref = min(ref, m)
            # once per 20-bar grid cell: first bet in each cell
            for c0 in range(0, n, H):
                idx = np.where(bet[c0:min(c0 + H, n)])[0]
                if len(idx) == 0:
                    continue
                i = c0 + int(idx[0])
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                case_rows.append((coin, ts.iloc[i].strftime("%Y-%m-%d"), r, abs(fc[i])))

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "ret", "size"])
    if len(cases):
        cases["drift"] = cases["coin"].map(drift)
        cases["unusual"] = -(cases["ret"] - cases["drift"])
        cases = cases.dropna(subset=["unusual", "size"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    threshold = ("confirm: mean > 0 with day-clustered t >= 2 and slope > 0 with t >= 1; "
                 "reject: mean < 0 with t <= -2, or slope < 0 with t <= -2; at least 30 separate days with cases")
    reading = ("Cases are the first short-side bet (forecast falling by >= 2 points from its lowest short level since the last bet, reset at flat or long) "
               "in each 20-bar grid cell counted from each window's first row, dropped when the 20-bar return leaves the window; drift is the coin's mean "
               "non-overlapping 20-bar return over all its windows; the main t clusters deviations by UTC day with a D/(D-1) correction; the slope is ordinary "
               "least squares of the unusual move on |forecast| with its ordinary t.")

    mean_val = None
    t_main = None
    slope = None
    t_slope = None
    if n_cases >= 2:
        x = cases["unusual"].values.astype(float)
        mean_val = float(np.mean(x))
        dev = pd.Series(x - mean_val).groupby(cases["day"].values).sum().values
        D = len(dev)
        if D > 1:
            var_mean = (np.sum(dev ** 2) / n_cases ** 2) * D / (D - 1)
            se = np.sqrt(var_mean)
            t_main = float(mean_val / se) if se > 0 else None
        s = cases["size"].values.astype(float)
        if n_cases >= 3 and np.std(s) > 0:
            lr = stats.linregress(s, x)
            slope = float(lr.slope)
            t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    elif n_cases == 1:
        mean_val = float(cases["unusual"].iloc[0])

    slope_pass = (slope is not None and t_slope is not None and slope > 0 and t_slope >= 1)
    main = {"name": "mean short-side unusual 20-bar move per bet (fraction)",
            "value": mean_val,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_main}
                          if t_main is not None else None),
            "threshold": threshold}
    support = {"name": "OLS slope of short-side unusual move on forecast size (t shown)",
               "value": t_slope, "passed": bool(slope_pass) if t_slope is not None else (False if n_cases >= 2 else None)}
    counts = {"separate days with cases": n_days, "cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} separate days with cases, fewer than the 30 the plan requires."
    elif t_main is None:
        status = "inconclusive"
        decided = "The t of the main measure cannot be computed, so neither the confirm nor the reject rule is met."
    else:
        rej_main = mean_val < 0 and t_main <= -2
        rej_slope = slope is not None and t_slope is not None and slope < 0 and t_slope <= -2
        conf_main = mean_val > 0 and t_main >= 2
        if rej_main or rej_slope:
            status = "rejected"
            decided = ("Reject rule: the mean short-side unusual move is below 0 with t <= -2."
                       if rej_main else
                       "Reject rule: the slope on forecast size is negative with t <= -2.")
        elif conf_main and slope_pass:
            status = "confirmed"
            decided = "Confirm rule: mean short-side unusual move above 0 with t >= 2, and the slope positive with t >= 1."
        elif conf_main:
            status = "inconclusive"
            decided = "Inconclusive rule: the main measure meets the confirm rule but the slope check (positive, t >= 1) fails."
        else:
            status = "inconclusive"
            decided = "Inconclusive rule: the t of the mean short-side unusual move lies between -2 and 2 and the slope does not reject."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
