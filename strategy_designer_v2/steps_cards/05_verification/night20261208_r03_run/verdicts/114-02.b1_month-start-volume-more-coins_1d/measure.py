import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    WK_POST = "debug_info.components.wkday_vol.post_pipeline_value"
    OFF_POST = "debug_info.components.offset.post_pipeline_value"
    WK_RAW = "debug_info.components.wkday_vol.last_history_value"

    def to_ts(s):
        if np.issubdtype(s.dtype, np.number):
            v = float(np.nanmax(np.abs(s.values))) if len(s) else 0.0
            unit = "ns" if v > 1e17 else ("us" if v > 1e14 else ("ms" if v > 1e11 else "s"))
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    cases = []          # (coin, date, forecast, fwd_return)
    hold_rets = {}      # coin -> list of non-overlapping 2-bar returns

    for coin, wins in bars.items():
        hold_rets.setdefault(coin, [])
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            ts = to_ts(df["timestamp"])
            is_first = (ts.dt.day == 1).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            wk = pd.to_numeric(df[WK_POST], errors="coerce").values if WK_POST in df.columns else np.full(len(df), np.nan)
            off = pd.to_numeric(df[OFF_POST], errors="coerce").values if OFF_POST in df.columns else np.full(len(df), np.nan)
            raw = pd.to_numeric(df[WK_RAW], errors="coerce").values if WK_RAW in df.columns else np.full(len(df), np.nan)

            # situation: bar stamped the 1st; side graded by volume heaviness:
            # long when the same-weekday volume ratio exceeds its usual size (standardised > 10), short when lighter.
            for i in np.where(fc != 0)[0]:
                n_active += 1
                if not is_first[i]:
                    continue
                if np.isnan(wk[i]) or np.isnan(raw[i]) or raw[i] <= 0:
                    continue
                o = off[i] if not np.isnan(off[i]) else -10.0
                expected = np.clip((wk[i] + o) / 2.0, -20, 20)
                if abs(expected) < 0.5 or np.sign(expected) == np.sign(fc[i]):
                    n_agree += 1

            # holding: non-overlapping 2-bar returns on the grid 0, 2, 4, ...
            for i in range(0, len(df) - H, H):
                if np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    hold_rets[coin].append(close[i + H] / close[i] - 1.0)

            # cases: first-of-month bars with a 2-bar forward return inside the window
            for i in np.where(is_first)[0]:
                if i + H < len(df) and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    cases.append((coin, ts.iloc[i].strftime("%Y-%m-%d"), float(fc[i]),
                                  close[i + H] / close[i] - 1.0))

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    situation = {"agreement": float(agreement), "passed": passed}

    main_name = "OLS slope of excess 2-day return on forecast, first-of-month cases"
    thr = "confirm: slope > 0 with day-clustered t >= 2 and top-minus-bottom third > 0; reject: slope < 0 with t <= -2"
    reading = ("Cases are all first-of-month bars (UTC timestamp day 1) with a 2-bar forward return inside their window, "
               "including forecast-0 cases; holding is each coin's mean non-overlapping 2-bar return over all its windows; "
               "the clustered t uses the CR1 sandwich with clusters by calendar date; thirds are the n//3 lowest and n//3 "
               "highest cases sorted by forecast (ties by date then coin); the plan's 'fewer cases' rule is reported as "
               "'not observable'; the situation check takes the expected side as the sign of the rebuilt "
               "(wkday_vol post-pipeline + offset)/2 on first-of-month bars, near-zero values counted as agreeing.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"distinct first-of-month dates": None, "coin-cases": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are first-of-month bars whose forecast "
                           "sign follows the same-weekday volume excess (heavier = long, lighter = short)."),
            "reading": reading,
        }

    hold_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in hold_rets.items()}
    cdf = pd.DataFrame(cases, columns=["coin", "date", "f", "r"])
    if len(cdf):
        cdf["excess"] = cdf["r"] - cdf["coin"].map(hold_mean)
        cdf = cdf.dropna(subset=["f", "excess"]).reset_index(drop=True)
    n_cases = int(len(cdf))
    n_dates = int(cdf["date"].nunique()) if n_cases else 0
    counts = {"distinct first-of-month dates": n_dates, "coin-cases": n_cases}

    if n_dates < 60 or n_cases < 600:
        return {
            "status": "not observable",
            "situation_check": situation,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": ("The plan's minimum of 60 distinct first-of-month dates and 600 coin-cases is not reached "
                           f"({n_dates} dates, {n_cases} cases)."),
            "reading": reading,
        }

    # OLS with day-clustered standard error
    y = cdf["excess"].values.astype(float)
    f = cdf["f"].values.astype(float)
    X = np.column_stack([np.ones(n_cases), f])
    XtX = X.T @ X
    slope = None
    t_slope = None
    if np.linalg.matrix_rank(XtX) == 2:
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in cdf.groupby("date").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = n_dates
        K = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K)) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None

    # supporting check: top third minus bottom third of forecast
    srt = cdf.sort_values(["f", "date", "coin"], kind="mergesort").reset_index(drop=True)
    k = n_cases // 3
    diff = None
    if k > 0:
        diff = float(srt["excess"].iloc[-k:].mean() - srt["excess"].iloc[:k].mean())
    sup_pass = (diff is not None and diff > 0)
    supporting = {"name": "mean excess 2-day return, top third minus bottom third of forecast",
                  "value": diff, "passed": bool(sup_pass) if diff is not None else None}

    if slope is None or t_slope is None:
        status = "inconclusive"
        decided = "The slope or its day-clustered t could not be computed (no variation in the forecast), so neither rule is met."
    elif slope > 0 and t_slope >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with a day-clustered t of 2 or more and the top-minus-bottom third difference is above 0."
        else:
            status = "inconclusive"
            decided = "The slope is positive with a day-clustered t of 2 or more, but the top-minus-bottom third difference is not above 0."
    elif slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "The slope is negative with a day-clustered t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The slope's day-clustered t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": situation,
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "day-clustered t of the slope", "value": t_slope}
                                       if t_slope is not None else None),
                         "threshold": thr},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
