import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    RAW = "debug_info.components.y2_fall.last_history_value"

    # ---------- 1. Situation check ----------
    # Fidelity: the situation is the 2y yield's change over the past 20 days.
    # A fall should give a long, a rise a short.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d.get("forecast"), errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # Where the component is not recorded, rebuild it from the yield, inside the window.
            if raw.isna().any() and "us_2y_yield" in d.columns:
                y = pd.to_numeric(d["us_2y_yield"], errors="coerce")
                rebuilt = y - y.shift(H)
                raw = raw.fillna(rebuilt)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            expected_sign = -np.sign(raw)  # a fall (raw < 0) means long
            agree = active & raw.notna() & (raw != 0) & (np.sign(fc) == expected_sign)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "t of the slope of date-level 20-bar excess coin return on forecast"
    threshold = ("confirm: slope > 0 with t >= 2.0; reject: slope < 0 with t <= -2.0; "
                 "at least 100 grid dates")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid dates": 0, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where "
                           "the forecast's sign is opposite to the 2-year yield's 20-day change "
                           "(long after a fall, short after a rise), as the Fidelity states."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for t in range(0, n, H):
                if t + H > n - 1:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append({"coin": coin, "ts": ts.iloc[t],
                             "ret": c1 / c0 - 1.0, "forecast": fc[t]})

    if rows:
        g = pd.DataFrame(rows)
        g["coin_mean"] = g.groupby("coin")["ret"].transform("mean")
        g["excess"] = g["ret"] - g["coin_mean"]
        g = g.dropna(subset=["excess", "forecast"])
        date = g.groupby("ts").agg(excess=("excess", "mean"),
                                   forecast=("forecast", "mean")).reset_index()
    else:
        date = pd.DataFrame(columns=["ts", "excess", "forecast"])

    n_dates = int(len(date))
    counts = {"grid dates": n_dates}

    slope = None
    tval = None
    if n_dates >= 3 and date["forecast"].nunique() > 1:
        lr = stats.linregress(date["forecast"].astype(float).values,
                              date["excess"].astype(float).values)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    reading = ("Grid dates are the timestamps of each window's bars 0, 20, 40, ... (with t+20 in the "
               "window), pooled across coins; a date's forecast is the mean forecast of the coins "
               "on it; the coin's mean 20-bar return is the mean of its grid returns over all its "
               "windows; the slope's t is the OLS slope over its standard error.")

    main = {"name": main_name, "value": tval,
            "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
            "threshold": threshold}
    sit = {"agreement": agreement, "passed": True}

    if n_dates < 100:
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": None, "counts": counts,
                "decided_by": f"Only {n_dates} grid dates, fewer than the 100 the plan requires.",
                "reading": reading}

    if tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2.0:
        status = "confirmed"
        decided = "The slope is positive with t >= 2.0 over at least 100 grid dates (confirm rule)."
    elif slope < 0 and tval <= -2.0:
        status = "rejected"
        decided = "The slope is negative with t <= -2.0 over at least 100 grid dates (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2.0 and 2.0 (inconclusive rule)."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": None, "counts": counts,
            "decided_by": decided, "reading": reading}
