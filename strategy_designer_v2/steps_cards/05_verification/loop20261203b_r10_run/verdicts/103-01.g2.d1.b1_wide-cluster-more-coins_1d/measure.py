import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RET_N = 20
    RAW = "debug_info.components.range_widening.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    per_coin = {}
    for coin, wins in bars.items():
        per_coin[coin] = {}
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).values
            n = len(df)

            # 20-day close-to-close return, computed inside the window only
            ret20 = np.full(n, np.nan)
            if n > RET_N:
                ret20[RET_N:] = close[RET_N:] / close[:-RET_N] - 1.0

            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            active = (fc != 0) & ~np.isnan(ret20)
            agree = active & (ret20 > 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

            # forward 3-bar return, inside the window only
            fwd = np.full(n, np.nan)
            if n > H:
                fwd[:-H] = close[H:] / close[:-H] - 1.0

            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(n, np.nan))
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values

            per_coin[coin][w] = dict(n=n, fwd=fwd, raw=raw, ret20=ret20, rt=rt, ra=ra)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 3-bar excess return on raw range-expansion ratio"
    main_thr = "slope t >= 2 confirms (with check); t <= -2 rejects; otherwise inconclusive"
    check_name = "mean excess return of widest third minus narrowest third of ratios"
    reading = ("Bars in the first 20 of a window, whose 20-day return cannot be computed inside the window, are left out "
               "of the situation check; the in-situation sample is bars with regime_trend 'choppy' and regime_agitation "
               "'calm' and a positive 20-day return and a recorded range_widening value, on the 0,3,6,... grid of each "
               "window; the coin's mean 3-day return is taken over that same grid on all its bars of all windows; "
               "thirds are formed by sorting the ratios and splitting the cases into three near-equal groups "
               "(np.array_split); fewer than 100 grid cases gives 'not observable' as a minimum count.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars with a positive 20-day "
                           "return, so the config does not trade the plan's situation on its side."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in per_coin.items():
        # coin's mean 3-day return over all windows (non-overlapping grid)
        all_f = []
        for w, d in wins.items():
            g = np.arange(0, d["n"], H)
            f = d["fwd"][g]
            all_f.append(f[~np.isnan(f)])
        all_f = np.concatenate(all_f) if all_f else np.array([])
        if len(all_f) == 0:
            continue
        coin_mean = float(np.mean(all_f))
        for w, d in wins.items():
            g = np.arange(0, d["n"], H)
            for i in g:
                if np.isnan(d["fwd"][i]) or np.isnan(d["raw"][i]) or np.isnan(d["ret20"][i]):
                    continue
                if not (d["rt"][i] == "choppy" and d["ra"][i] == "calm" and d["ret20"][i] > 0):
                    continue
                xs.append(float(d["raw"][i]))
                ys.append(float(d["fwd"][i]) - coin_mean)

    x = np.array(xs)
    y = np.array(ys)
    n_cases = int(len(x))
    counts = {"grid cases": n_cases}

    slope = None
    t = None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    diff = None
    check_pass = None
    if n_cases >= 3:
        order = np.argsort(x, kind="mergesort")
        parts = np.array_split(order, 3)
        diff = float(np.mean(y[parts[2]]) - np.mean(y[parts[0]]))
        check_pass = bool(diff > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": main_thr}
    sup = {"name": check_name, "value": diff, "passed": check_pass}

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} grid cases, under the plan's minimum of 100."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the ratio), so neither rule is met."
    elif t >= 2 and check_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the widest-minus-narrowest third difference is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
