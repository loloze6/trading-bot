import numpy as np
import pandas as pd


def measure(bars):
    FC = "forecast"
    RAW = "debug_info.components.ac_cont.last_history_value"
    LOOK = 60

    total_active = 0
    agree = 0
    rows = []

    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["_ts"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("_ts").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d[FC], errors="coerce").fillna(0.0)
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
            reg = d["regime"].astype(str) if "regime" in d.columns else pd.Series("", index=d.index)

            # daily returns inside the window
            r = close / close.shift(1) - 1.0
            # lag-one autocorrelation over the last 60 pairs (r_{s-1}, r_s) ending at today's close
            ac = r.shift(1).rolling(LOOK, min_periods=LOOK).corr(r)
            # today's return in its 60-day standard deviations, centred on the 60-day mean
            mu = r.rolling(LOOK, min_periods=LOOK).mean()
            sd = r.rolling(LOOK, min_periods=LOOK).std()
            z = (r - mu) / sd

            # --- situation check ---
            for i in range(len(d)):
                f = fc.iloc[i]
                if f == 0 or not np.isfinite(f):
                    continue
                total_active += 1
                a = ac.iloc[i]
                if np.isfinite(a):
                    in_sit = a > 0
                else:
                    # not enough in-window history: the detector's decision (its rule is ac > 0)
                    in_sit = reg.iloc[i] == "trending"
                zi = z.iloc[i]
                if np.isfinite(zi) and zi != 0:
                    exp_side = np.sign(zi)
                else:
                    rv = raw.iloc[i]
                    exp_side = np.sign(rv) if np.isfinite(rv) else 0.0
                if in_sit and exp_side != 0 and np.sign(f) == exp_side:
                    agree += 1

            # --- next-day returns for the measure ---
            nxt = close.shift(-1) / close - 1.0
            for i in range(len(d)):
                v = nxt.iloc[i]
                if np.isfinite(v):
                    coin_rets.append(v)
                    coin_rows.append((d["_ts"].iloc[i].normalize(), fc.iloc[i], reg.iloc[i], v))
        cmean = float(np.mean(coin_rets)) if coin_rets else np.nan
        for (day, f, rg, v) in coin_rows:
            if rg == "trending" and f != 0 and np.isfinite(f) and np.isfinite(cmean):
                rows.append((day, f, np.sign(f) * (v - cmean)))

    reading = ("In-regime means the detector's 'trending' regime column; the expected side is the sign of today's return "
               "centred on its 60-day mean (raw ac_cont sign where in-window history is short, where the regime column also "
               "stands for the autocorrelation rule); the coin's mean is the mean of all its in-window next-day returns; "
               "the t is the weighted mean over a day-clustered standard error (weighted deviations summed per UTC day); "
               "thirds are the lowest and highest n//3 cases by |forecast| pooled over coins, compared by unweighted mean; "
               "the plan's minimum counts, when not reached, give 'not observable'.")
    threshold = "confirm: weighted mean > 0 with t >= 2 and top-minus-bottom > 0; reject: weighted mean < 0 with t <= -2"
    mm_name = "|forecast|-weighted mean of forecast-signed next-day excess return"

    if total_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"in-regime cases": 0, "distinct days": 0},
            "decided_by": "The record has no bar with a non-zero forecast, so neither the situation nor the idea can be observed.",
            "reading": reading,
        }

    agreement = agree / total_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast have a positive 60-pair lag-one autocorrelation "
                           "with the forecast on the side of the day's (centred) move, as the Fidelity requires."),
            "reading": reading,
        }

    df = pd.DataFrame(rows, columns=["day", "f", "s"])
    n = int(len(df))
    ndays = int(df["day"].nunique()) if n else 0
    counts = {"in-regime cases": n, "distinct days": ndays}

    m = None
    t = None
    diff = None
    if n > 0:
        w = df["f"].abs().values
        s = df["s"].values
        sw = w.sum()
        m = float((w * s).sum() / sw)
        dev = pd.Series(w * (s - m)).groupby(df["day"].values).sum().values
        K = len(dev)
        if K > 1:
            se = np.sqrt((dev ** 2).sum() * K / (K - 1)) / sw
            t = float(m / se) if se > 0 else None
        k = n // 3
        if k > 0:
            order = np.argsort(w, kind="mergesort")
            bottom = s[order[:k]].mean()
            top = s[order[-k:]].mean()
            diff = float(top - bottom)

    check_passed = None if diff is None else bool(diff > 0)
    base = {
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": mm_name, "value": m,
                         "statistic": None if t is None else {"name": "day-clustered t of the weighted mean", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": "top-third minus bottom-third mean signed excess by |forecast|",
                             "value": diff, "passed": check_passed},
        "counts": counts,
        "reading": reading,
    }

    if n < 500 or ndays < 200:
        base["status"] = "not observable"
        base["decided_by"] = (f"The plan requires at least 500 in-regime cases on at least 200 distinct days; "
                              f"the record has {n} cases on {ndays} days.")
        return base

    if t is None or m is None:
        base["status"] = "inconclusive"
        base["decided_by"] = "The t of the weighted mean could not be computed, so neither the confirm nor the reject rule is met."
        return base

    if m > 0 and t >= 2:
        if check_passed:
            base["status"] = "confirmed"
            base["decided_by"] = "The weighted mean is positive with t >= 2 and the top-third minus bottom-third difference is above 0."
        else:
            base["status"] = "inconclusive"
            base["decided_by"] = "The weighted mean is positive with t >= 2 but the top-third minus bottom-third check fails."
    elif m < 0 and t <= -2:
        base["status"] = "rejected"
        base["decided_by"] = "The weighted mean is negative with t <= -2."
    else:
        base["status"] = "inconclusive"
        base["decided_by"] = "The t lies between -2 and 2, meeting neither the confirm nor the reject rule."
    return base
