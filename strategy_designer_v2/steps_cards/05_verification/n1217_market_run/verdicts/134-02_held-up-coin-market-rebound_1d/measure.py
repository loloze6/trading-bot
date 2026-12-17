import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    FC = "forecast"
    MKT_COL = "debug_info.components.market_fall.last_history_value"
    TOL = 1e-12

    # ---------- 1. Situation check ----------
    # Plan's situation: market 1-day log move < 0 AND coin log move - market log move >= 0; expected side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(d[FC], errors="coerce").astype(float)
            coin_log = np.log(close / close.shift(1))  # inside the window only
            mkt = pd.Series(np.nan, index=d.index, dtype=float)
            if MKT_COL in d.columns:
                mkt = pd.to_numeric(d[MKT_COL], errors="coerce").astype(float)
            if "market_return" in d.columns:
                mr = pd.to_numeric(d["market_return"], errors="coerce").astype(float)
                fallback = np.log1p(mr)
                mkt = mkt.where(mkt.notna(), fallback)
            rel = coin_log - mkt
            active = fc.notna() & (fc != 0)
            computable = active & mkt.notna() & rel.notna()
            sit = (mkt < 0) & (rel >= -TOL)
            agree = computable & sit & (fc > 0)
            n_active += int(computable.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean next-day excess return (close[t+1]/close[t]-1 minus coin's mean daily return) on forecast>0 bars"
    threshold = "confirm: mean > 0 with t >= 2 (day-summed cases) and slope on forecast > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "distinct days with a case": 0},
            "decided_by": ("Fewer than 90% of the non-zero-forecast bars are long bars where the market's 1-day log move "
                           "is below 0 and the coin's log move minus the market's is at or above 0."
                           if n_active > 0 else "No active bar could be checked against the plan's situation."),
            "reading": "Market move taken from the recorded market_fall raw value (else log1p of market_return); "
                       "bars whose situation cannot be computed (first bar of a window) are left out of the check.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        all_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float)
            fwd = close.shift(-1) / close - 1.0
            all_rets.append(fwd.dropna().values)
            prepared.append((d, fwd))
        if not all_rets:
            continue
        allr = np.concatenate(all_rets)
        if allr.size == 0:
            continue
        hold_mean = float(np.mean(allr))
        for d, fwd in prepared:
            fc = pd.to_numeric(d[FC], errors="coerce").astype(float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            m = (fc > 0) & fwd.notna()
            for i in np.where(m.values)[0]:
                rows.append((ts.iloc[i].normalize(), float(fwd.iloc[i] - hold_mean), float(fc.iloc[i])))

    cases = pd.DataFrame(rows, columns=["day", "excess", "fc"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t = None
    if n_days >= 2:
        daysum = cases.groupby("day")["excess"].sum().values
        sd = float(np.std(daysum, ddof=1))
        if sd > 0:
            t = float(np.mean(daysum) / (sd / np.sqrt(len(daysum))))
    slope = None
    if n_cases >= 2 and cases["fc"].nunique() >= 2:
        slope = float(stats.linregress(cases["fc"].values, cases["excess"].values).slope)

    slope_pass = None if slope is None else bool(slope > 0)
    counts = {"distinct days with a case": n_days, "cases (coin-bars with forecast > 0)": n_cases}

    if n_days < 100:
        status = "not observable"
        decided = f"Only {n_days} distinct days with a case, below the plan's minimum of 100."
    elif t is None or mean_ex is None:
        status = "inconclusive"
        decided = "The t of the day-summed excess returns could not be computed, so neither confirm nor reject is met."
    elif mean_ex > 0 and t >= 2 and slope_pass:
        status = "confirmed"
        decided = "Mean next-day excess return above 0 with t >= 2 and the slope on the forecast above 0."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "Mean next-day excess return below 0 with t <= -2."
    elif mean_ex > 0 and t >= 2:
        status = "inconclusive"
        decided = "A confirming t with a slope on the forecast at or below 0 (or not computable) is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t is None else {"name": "t of the mean of day-summed excess returns", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {"name": "OLS slope of next-day excess return on forecast", "value": slope,
                             "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": "The value is the mean excess return per case while t uses cases summed per UTC day, holding is each "
                   "coin's mean 1-bar return over all its windows, the slope is a per-case OLS, and fewer than 100 "
                   "distinct days is reported as not observable.",
    }
