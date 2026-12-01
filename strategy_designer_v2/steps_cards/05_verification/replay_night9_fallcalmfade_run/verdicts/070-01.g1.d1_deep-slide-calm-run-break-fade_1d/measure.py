import numpy as np
import pandas as pd


def measure(bars):
    FC = "forecast"
    RAW = "debug_info.components.run_break_fade.last_history_value"
    TOL = 1e-6

    active_total = 0
    active_ok = 0
    case_rows = []  # (day, signed excess, |forecast|)

    for coin, wins in bars.items():
        # coin's mean daily return over all its windows (never across windows)
        all_r = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            if len(c) > 1:
                all_r.append(c[1:] / c[:-1] - 1.0)
        rr = np.concatenate(all_r) if all_r else np.array([])
        rr = rr[np.isfinite(rr)]
        coin_mean = float(rr.mean()) if rr.size else np.nan

        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df[FC], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = (pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
                   if RAW in df.columns else np.full(n, np.nan))
            regime = df["regime"].astype(str).to_numpy() if "regime" in df.columns else np.array([""] * n)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").to_numpy()

            # daily returns inside the window
            dr = np.full(n, np.nan)
            dr[1:] = close[1:] / close[:-1] - 1.0
            # z20: 20-day return / (20-day std of daily returns * sqrt(20)), within window only
            z20 = np.full(n, np.nan)
            dr_s = pd.Series(dr)
            sd = dr_s.rolling(20, min_periods=20).std(ddof=1).to_numpy()
            for t in range(20, n):
                if np.isfinite(sd[t]) and sd[t] > 0:
                    z20[t] = (close[t] / close[t - 20] - 1.0) / (sd[t] * np.sqrt(20.0))

            # situation check on active bars
            for t in range(n):
                if fc[t] == 0:
                    continue
                active_total += 1
                if fc[t] >= 0:
                    continue  # wrong side
                if t == 0:
                    # no prior close in the window: fall back on the recorded component
                    ok = np.isfinite(raw[t]) and raw[t] > 0 and regime[t] == "trending"
                    active_ok += int(bool(ok))
                    continue
                if not (close[t] > close[t - 1]):
                    continue
                k = 0
                i = t - 1
                while i >= 1 and close[i] < close[i - 1]:
                    k += 1
                    i -= 1
                if k < 2:
                    continue
                if np.isfinite(z20[t]):
                    deep = z20[t] <= -1.0 + TOL
                else:
                    deep = (regime[t] == "trending") or (
                        np.isfinite(raw[t]) and raw[t] / (k - 1) >= 1.0 - TOL)
                if deep:
                    active_ok += 1

            # cases: the short forecast deepening by at least 2 points from its lowest level since last bet
            m = np.maximum(-fc, 0.0)
            ref = 0.0
            for t in range(n):
                if m[t] <= 0:
                    ref = 0.0
                    continue
                if m[t] - ref >= 2.0 - 1e-12:
                    ref = m[t]
                    if t + 1 < n and np.isfinite(close[t]) and np.isfinite(close[t + 1]) and np.isfinite(coin_mean):
                        r1 = close[t + 1] / close[t] - 1.0
                        ex = -(r1 - coin_mean)
                        case_rows.append((days[t], ex, abs(fc[t])))
                else:
                    ref = min(ref, m[t])

    agreement = (active_ok / active_total) if active_total > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean short-side next-day return minus the coin's mean daily return, on case bars"
    thr = "confirm: mean > 0 with t >= 2.0 over >= 30 case-days; reject: mean < 0 with t <= -2.0 over >= 30 case-days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(active_total)},
            "decided_by": ("fewer than 90 % of the active bars are short bars on an up day ending a run of at least 2 "
                           "down days with the 20-day return at or below -1 usual 20-day move"
                           if active_total > 0 else "no active bars: the config never takes the plan's position"),
            "reading": "none",
        }

    cdf = pd.DataFrame(case_rows, columns=["day", "ex", "af"])
    N = len(cdf)
    D = int(cdf["day"].nunique()) if N else 0

    mean = float(cdf["ex"].mean()) if N else None
    tval = None
    if N and D >= 2:
        g = cdf.groupby("day")["ex"].agg(["sum", "count"])
        dev = g["sum"].to_numpy() - g["count"].to_numpy() * mean
        var = (dev ** 2).sum() * D / (D - 1)
        se = np.sqrt(var) / N
        if se > 0:
            tval = float(mean / se)

    sup_val, sup_pass = None, None
    if N >= 2:
        med = float(cdf["af"].median())
        up = cdf.loc[cdf["af"] > med, "ex"]
        lo = cdf.loc[cdf["af"] <= med, "ex"]
        if len(up) and len(lo):
            sup_val = float(up.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if D < 30:
        status = "not observable"
        decided = f"fewer than 30 case-days ({D}): the plan's minimum count is not reached"
    elif tval is not None and mean > 0 and tval >= 2.0 and sup_pass:
        status = "confirmed"
        decided = "mean short-side excess return positive with t >= 2.0 over at least 30 case-days, and the upper |forecast| half beats the lower"
    elif tval is not None and mean < 0 and tval <= -2.0:
        status = "rejected"
        decided = "mean short-side excess return negative with t <= -2.0 over at least 30 case-days"
    elif tval is not None and mean > 0 and tval >= 2.0:
        status = "inconclusive"
        decided = "a confirming t with a failed supporting check"
    else:
        status = "inconclusive"
        decided = "t between -2.0 and 2.0 over at least 30 case-days"

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": ({"name": "t of the mean, cases on the same day summed", "value": tval}
                          if tval is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean excess of upper |forecast| half minus lower half",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"case-days": D, "cases": int(N)},
        "decided_by": decided,
        "reading": ("Cases are bars where the short forecast rises at least 2 points above its lowest level since the last "
                    "case (reset at flat), the coin mean is over all its windows' daily returns, the upper half is "
                    "|forecast| strictly above the median and the lower half at or below it, and z20 (std ddof 1) is "
                    "recomputed from the window's closes, falling back to the recorded regime or the raw component where "
                    "fewer than 20 prior bars exist."),
    }
