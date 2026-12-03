import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.vwap_near.last_history_value"

    # ---------- 1. Situation check: close below the 200-day VWAP (raw > 0), side short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situ = raw.notna() & (raw > 0)
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "slope of short-signed 5-bar excess return on |forecast|"
    threshold = "confirm: slope t >= 2 and weighted mean > 0; reject: slope t <= -2; else inconclusive"
    reading = ("Situation bars are those where the raw vwap_near value is above 0 (close below the VWAP), "
               "bars without a recorded raw value count as not in the situation; cases are grid bars "
               "(positions 0,5,10,... of each window) with forecast < 0 and a 5-bar return inside the window; "
               "the coin's drift is the mean 5-bar return on that grid over all its windows; the slope is OLS "
               "with intercept and its standard error sums the (x - mean x) * residual terms per calendar day; "
               "fewer than 30 cases or 30 distinct days gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with the close "
                           "below the 200-day VWAP (raw vwap_near > 0), as the Fidelity's situation and side require"
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, rets, coins_l, days = [], [], [], []
    drift = {}
    for coin, wins in bars.items():
        all_r = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_r.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0 and not pd.isna(ts.iloc[i]):
                    xs.append(abs(float(f)))
                    rets.append(r)
                    coins_l.append(coin)
                    days.append(ts.iloc[i].strftime("%Y-%m-%d"))
        drift[coin] = float(np.mean(all_r)) if len(all_r) else np.nan

    x = np.array(xs, dtype=float)
    y = np.array([-(r - drift[c]) for r, c in zip(rets, coins_l)], dtype=float)
    d = np.array(days)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y, d = x[ok], y[ok], d[ok]
    n_cases = int(len(x))
    n_days = int(len(np.unique(d))) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    slope = None
    t = None
    wmean = None
    if n_cases >= 2:
        xm = x.mean()
        xd = x - xm
        sxx = float(np.sum(xd ** 2))
        if sxx > 0:
            b = float(np.sum(xd * (y - y.mean())) / sxx)
            a = float(y.mean() - b * xm)
            e = y - a - b * x
            s = pd.Series(xd * e).groupby(d).sum().values
            var_b = float(np.sum(s ** 2)) / sxx ** 2
            slope = b
            t = float(b / np.sqrt(var_b)) if var_b > 0 else None
    if n_cases > 0 and np.sum(x) > 0:
        wmean = float(np.sum(x * y) / np.sum(x))
    sup_passed = None if wmean is None else bool(wmean > 0)

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = (f"The plan needs at least 30 cases on at least 30 distinct days; the record has "
                   f"{n_cases} cases on {n_days} days.")
    elif t is None or not np.isfinite(t):
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope on |forecast| has t >= 2 and the |forecast|-weighted mean excess return is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope on |forecast| has t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope has t >= 2 but the weighted mean excess return is not above 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope on |forecast| has t between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t is None else {"name": "slope t, day-clustered standard error", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "|forecast|-weighted mean short-signed excess return > 0",
            "value": wmean,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
