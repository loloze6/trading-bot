import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.upshare_excess.last_history_value"
    PERIOD, LONG_PERIOD = 20, 60

    def recompute_raw(close):
        # 20-bar share of up closes minus 60-bar share, bar t included in both
        up = (close.diff() > 0).astype(float)
        up[close.diff().isna()] = np.nan
        s20 = up.rolling(PERIOD, min_periods=PERIOD).mean()
        s60 = up.rolling(LONG_PERIOD, min_periods=LONG_PERIOD).mean()
        return s20 - s60

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rec = recompute_raw(close)
            raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: recent up-close share above the usual share; side: long
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of excess 10-bar return on forecast, rising calm grid cases, date-pooled"
    threshold = "t >= 2 confirms (with supporting check), t <= -2 rejects, over >= 40 cases on >= 30 distinct dates"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct dates": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the 20-day "
                           "up-close share exceeds the 60-day share" if n_active > 0 else
                           "The forecast is never non-zero, so the config never takes the plan's situation"),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        drift_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                drift_rets.append(r)
                if tr[t] == "rising" and ag[t] == "calm" and np.isfinite(fc[t]):
                    coin_cases.append((ts.iloc[t].normalize(), r, float(fc[t])))
        if not drift_rets:
            continue
        drift = float(np.mean(drift_rets))
        for d, r, f in coin_cases:
            rows.append({"date": d, "coin": coin, "excess": r - drift, "forecast": f})

    cases = pd.DataFrame(rows, columns=["date", "coin", "excess", "forecast"])
    n_cases = int(len(cases))
    n_dates = int(cases["date"].nunique()) if n_cases else 0

    # supporting check
    pos = cases[cases["forecast"] > 0] if n_cases else cases
    sup_val = float(pos["excess"].mean()) if len(pos) > 0 else None
    sup_pass = bool(sup_val is not None and sup_val > 0)

    # slope t with same-date cases pooled into one observation (mean per date)
    slope, tval = None, None
    if n_cases:
        g = cases.groupby("date")[["excess", "forecast"]].mean()
        x = g["forecast"].values
        y = g["excess"].values
        if len(g) >= 3 and np.nanstd(x) > 0:
            res = stats.linregress(x, y)
            slope = float(res.slope)
            if res.stderr is not None and np.isfinite(res.stderr) and res.stderr > 0:
                tval = float(res.slope / res.stderr)

    counts = {"cases": n_cases, "distinct dates": n_dates}

    if n_cases < 40 or n_dates < 30:
        status = "not observable"
        decided = (f"The plan's minimum of 40 cases on 30 distinct dates is not reached "
                   f"({n_cases} cases on {n_dates} dates).")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no variation of the forecast), so neither confirm nor reject is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return of forecast > 0 cases is above 0, over at least 40 cases on 30 dates."
    elif tval >= 2:
        status = "inconclusive"
        decided = "A positive slope with t of 2 or more whose supporting check fails is inconclusive."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less over at least 40 cases on at least 30 distinct dates."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t (date-pooled)", "value": tval} if tval is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": "mean excess 10-bar return of cases with forecast > 0",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases on the same date are pooled by averaging their excess returns and forecasts into one "
                    "observation before the OLS regression, the holding drift is the mean of the coin's 10-bar returns "
                    "on the non-overlapping grid of all its windows, the situation is a raw 20-minus-60-day share "
                    "above 0 (recomputed from closes when not recorded), and a case's date is its bar's UTC day."),
    }
