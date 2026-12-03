import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.scaled_fall.last_history_value"

    # ---------- 1. Situation check: a negative swing-scaled 20-day return, short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if "forecast" not in df.columns or "close" not in df.columns:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            # recompute the sign from prices where the component is not recorded (20-day return, inside the window)
            ret20 = close / close.shift(20) - 1.0
            raw_sign = np.sign(raw)
            raw_sign = raw_sign.where(raw.notna(), np.sign(ret20))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw_sign < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    threshold_txt = ("confirm: |forecast|-weighted mean excess short return t >= 2 with slope on |forecast| > 0; "
                     "reject: t <= -2; at least 30 cases on at least 20 distinct days")
    main_name = "|forecast|-weighted mean 10-day excess short return"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars after a negative "
                           "swing-scaled 20-day return, so the config does not do what the Fidelity's situation says"
                           if n_active > 0 else "The record has no active bars to check against the plan's situation."),
            "reading": "The situation is a negative raw scaled 20-day return (sign recomputed from the 20-day price return where the component is not recorded) with a short forecast; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    coin_cases.append((r, abs(f), ts.iloc[i].floor("D")))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for r, a, d in coin_cases:
            rows.append({"coin": coin, "x": -(r - drift), "w": a, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "x", "w", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    reading = ("Cases are all grid bars (positions 0, 10, 20, ... of each window, with a 10-bar forward close in the "
               "same window) with forecast < 0, with no extra regime filter since the forecast already holds it; the "
               "coin's mean 10-day return is taken on the same grid over all its windows; the t is the weighted mean "
               "over a day-clustered standard error (weighted deviations summed per day, G/(G-1) correction); the "
               "slope is ordinary least squares of excess short return on |forecast|; the plan's minimum counts, if "
               "not reached, give 'not observable'.")

    value = None
    tstat = None
    slope = None
    if n_cases > 0:
        x = cases["x"].values.astype(float)
        wts = cases["w"].values.astype(float)
        sw = wts.sum()
        if sw > 0:
            m = float((wts * x).sum() / sw)
            value = m
            dev = pd.Series(wts * (x - m)).groupby(cases["day"].values).sum().values
            G = len(dev)
            if G > 1:
                var = (G / (G - 1.0)) * float((dev ** 2).sum()) / (sw ** 2)
                se = np.sqrt(var)
                if se > 0:
                    tstat = float(m / se)
        if n_cases >= 2 and np.var(wts) > 0:
            slope = float(np.polyfit(wts, x, 1)[0])

    slope_pass = None if slope is None else bool(slope > 0)

    main = {"name": main_name, "value": value,
            "statistic": None if tstat is None else {"name": "day-clustered t of the weighted mean", "value": tstat},
            "threshold": threshold_txt}
    support = {"name": "OLS slope of excess short return on |forecast| > 0", "value": slope, "passed": slope_pass}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases on 20 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The t could not be computed (no spread in the cases), so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and slope_pass:
        status = "confirmed"
        decided = "The weighted mean excess short return has t >= 2 and the slope on |forecast| is positive."
    elif tstat <= -2:
        status = "rejected"
        decided = "The weighted mean excess short return has t <= -2: the coin rebounds against the short beyond its drift."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the slope on |forecast| is not positive, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
