import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "debug_info.components.scaled_rise.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float)

            # 20-day percent return from prices, inside the window
            ret20 = close / close.shift(20) - 1.0
            # fallback where not computable inside the window: the regime detector's decision
            reg = df["regime"].astype(str) if "regime" in df.columns else pd.Series([""] * len(df))
            up20 = pd.Series(np.where(ret20.notna(), ret20 > 0, reg == "trending"), index=df.index)

            # the day's rise: raw component value when recorded, else the day's return from prices
            ret1 = close / close.shift(1) - 1.0
            if COMP in df.columns:
                raw = pd.to_numeric(df[COMP], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rise = pd.Series(np.where(raw.notna(), raw > 0, ret1 > 0), index=df.index)

            situation = up20.astype(bool) & rise.astype(bool)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "forecast-weighted mean excess 5-bar return of cases (forecast > 0)"
    thr = "confirm: > 0 with day-clustered t >= 2 and top-minus-bottom third > 0; reject: < 0 with t <= -2"
    reading = ("The 20-day return is computed from closes inside each window (the regime detector's 'trending' slot "
               "is used on the first 20 bars where it cannot be), the rise is the sign of the recorded raw component "
               "(the day's close-to-close return where not recorded); cases are grid bars (positions 0,5,10,... of each "
               "window) with forecast > 0 and a 5-bar forward return inside the window; the coin's mean 5-bar return is "
               "the mean over the same grid of all its windows; the t clusters cases by UTC date (per-day sums of "
               "forecast-weighted deviations, with a D/(D-1) correction); thirds are split by sorted forecast into three "
               "near-equal groups with unweighted means; the plan's minimum counts (100 cases, 60 days) give "
               "'not observable' when unmet.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars with a positive "
                           "20-day return and an up day, the situation the plan's Fidelity keeps."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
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
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((float(fc[i]), r, ts.iloc[i].normalize()))
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for f, r, d in coin_cases:
            rows.append((coin, f, r - mu, d))

    n_cases = len(rows)
    days = sorted(set(r[3] for r in rows))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    sc = {"agreement": float(agreement), "passed": True}

    m = None
    t = None
    diff = None
    if n_cases > 0:
        cs = pd.DataFrame(rows, columns=["coin", "f", "ex", "day"])
        sw = cs["f"].sum()
        m = float((cs["f"] * cs["ex"]).sum() / sw) if sw > 0 else None
        if m is not None and n_days > 1:
            dev = cs["f"] * (cs["ex"] - m)
            dsum = dev.groupby(cs["day"]).sum().values
            D = len(dsum)
            se = np.sqrt(np.sum(dsum ** 2) * D / (D - 1)) / sw
            t = float(m / se) if se > 0 else None
        if n_cases >= 3:
            order = np.argsort(cs["f"].values, kind="mergesort")
            parts = np.array_split(order, 3)
            ex = cs["ex"].values
            diff = float(np.mean(ex[parts[2]]) - np.mean(ex[parts[0]]))

    sup_pass = None if diff is None else bool(diff > 0)
    main = {"name": main_name, "value": m,
            "statistic": None if t is None else {"name": "t of the weighted mean, cases of one day as one observation", "value": t},
            "threshold": thr}
    sup = {"name": "mean excess 5-bar return, top third minus bottom third by forecast", "value": diff, "passed": sup_pass}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan's minimum is not reached: {n_cases} cases (minimum 100) on {n_days} distinct days "
                   f"(minimum 60).")
    elif m is None or t is None:
        status = "inconclusive"
        decided = "The weighted mean or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The forecast-weighted mean excess 5-bar return is positive with t >= 2 and the top-minus-bottom-third difference is above 0."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess 5-bar return is negative with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "The t is >= 2 but the supporting check (top-minus-bottom third above 0) fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
