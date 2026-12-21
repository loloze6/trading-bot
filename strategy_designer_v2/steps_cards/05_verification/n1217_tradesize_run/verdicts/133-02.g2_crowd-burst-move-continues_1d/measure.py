import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    TC_COLS = ["debug_info.components.count_excess_up.last_history_value",
               "debug_info.components.count_excess_dn.last_history_value"]
    ATS_COLS = ["debug_info.components.size_short_up.last_history_value",
                "debug_info.components.size_short_dn.last_history_value"]

    def first_present(df, cols):
        out = pd.Series(np.nan, index=df.index, dtype=float)
        for c in cols:
            if c in df.columns:
                v = pd.to_numeric(df[c], errors="coerce")
                out = out.where(out.notna(), v)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            tc = first_present(df, TC_COLS)
            ats = first_present(df, ATS_COLS)
            mv = close / close.shift(3) - 1.0  # 3-bar price change inside the window only
            active = fc.notna() & (fc != 0) & mv.notna()
            sit = (tc > 0) & (ats < 0)
            side_ok = np.sign(mv) == np.sign(fc)
            n_active += int(active.sum())
            n_agree += int((active & sit & side_ok).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90
    reading = ("Raw count and size values are read from whichever slot's recorded component is present, the 3-day move is "
               "close[t]/close[t-3]-1 inside the window (the first 3 bars of a window, where it cannot be computed, are left "
               "out of the agreement), a case's day is its UTC calendar date, the |forecast| split puts cases strictly above "
               "the median in the upper half and the rest in the lower half, and fewer than 30 independent case-days gives "
               "'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have trade count above its 30-day norm, "
                           "3-day trade size below its 30-day norm and a forecast sign equal to the 3-day move's sign"
                           if n_active > 0 else "No bar has a non-zero forecast with a computable 3-day move."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin's mean 10-bar return over all windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            for i in range(0, len(close) - H, H):
                a, b = close[i], close[i + H]
                if np.isfinite(a) and np.isfinite(b) and a != 0:
                    rets.append(b / a - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        if not np.isfinite(coin_mean.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df) - H, H):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                a, b = close[i], close[i + H]
                if not (np.isfinite(a) and np.isfinite(b)) or a == 0:
                    continue
                x = (b / a - 1.0 - coin_mean[coin]) * np.sign(f)
                rows.append({"day": ts.iloc[i].normalize(), "x": x, "absf": abs(f)})

    cases = pd.DataFrame(rows, columns=["day", "x", "absf"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "independent case-days": n_days}

    mean = float(cases["x"].mean()) if n_cases else None
    t = None
    if n_cases > 0 and n_days > 1:
        dev = cases["x"] - mean
        s = dev.groupby(cases["day"]).sum()
        var = float((s ** 2).sum()) * n_days / (n_days - 1)
        se = np.sqrt(var) / n_cases
        if se > 0:
            t = float(mean / se)

    up_mean = lo_mean = diff = None
    sup_passed = None
    if n_cases > 0:
        med = cases["absf"].median()
        up = cases.loc[cases["absf"] > med, "x"]
        lo = cases.loc[cases["absf"] <= med, "x"]
        if len(up) > 0 and len(lo) > 0:
            up_mean, lo_mean = float(up.mean()), float(lo.mean())
            diff = up_mean - lo_mean
            sup_passed = bool(diff > 0)
        else:
            sup_passed = False

    main = {"name": "mean signed 10-bar excess return over holding",
            "value": mean,
            "statistic": {"name": "t of the mean, cases of one day summed", "value": t} if t is not None else None,
            "threshold": "confirm: mean > 0 with t >= 2 and upper |forecast| half beats lower; reject: mean < 0 with t <= -2"}
    support = {"name": "upper minus lower |forecast| half mean signed excess return",
               "value": diff, "passed": sup_passed}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent case-days, below the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed (no spread among the case-days), so neither rule is met."
    elif mean > 0 and t >= 2 and sup_passed:
        status = "confirmed"
        decided = "The mean signed excess return is above 0 with t >= 2 and the upper |forecast| half beats the lower half."
    elif mean < 0 and t <= -2:
        status = "rejected"
        decided = "The mean signed excess return is below 0 with t <= -2: the crowd-burst moves are given back."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the upper |forecast| half fails to beat the lower half, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
