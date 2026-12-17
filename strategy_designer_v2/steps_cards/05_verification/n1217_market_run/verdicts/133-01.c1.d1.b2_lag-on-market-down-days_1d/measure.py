import json
import numpy as np
import pandas as pd


def measure(bars):
    def _get_comp(row_val, comp_id, field):
        d = row_val
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(comp_id)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get(field)
        try:
            return float(v) if v is not None else np.nan
        except Exception:
            return np.nan

    def _lag_raw(df):
        flat = "debug_info.components.lag.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            return np.array([_get_comp(v, "lag", "last_history_value")
                             for v in df["debug_info.components"]], dtype=float)
        return np.full(len(df), np.nan)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    case_rows = []
    coin_means = {}

    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).to_numpy()
            r = np.full(len(df), np.nan)
            if len(df) > 1:
                r[1:] = close[1:] / close[:-1] - 1.0
            all_rets.append(r[1:])
        allr = np.concatenate(all_rets) if all_rets else np.array([])
        allr = allr[np.isfinite(allr)]
        coin_means[coin] = float(np.mean(allr)) if len(allr) else np.nan

    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            mkt = pd.to_numeric(df.get("market_return", pd.Series(np.nan, index=df.index)),
                                errors="coerce").to_numpy(dtype=float)
            # coin's own 1-day log move, inside the window
            coin_lr = np.full(len(df), np.nan)
            if len(df) > 1:
                coin_lr[1:] = np.log(close[1:] / close[:-1])
            gap_rec = _lag_raw(df)
            gap_recomp = coin_lr - mkt
            gap = np.where(np.isfinite(gap_rec), gap_rec, gap_recomp)

            active = fc != 0
            situation = (mkt < 0) & (gap < 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            # cases for the criterion
            nxt = np.full(len(df), np.nan)
            if len(df) > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0
            days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            for i in np.where(fc > 0)[0]:
                if np.isfinite(nxt[i]) and np.isfinite(coin_means[coin]):
                    case_rows.append((days.iloc[i], float(fc[i]), nxt[i] - coin_means[coin]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean excess next-bar return on forecast > 0 bars (vs coin's mean daily return)"
    thr = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    sup_name = "mean excess above median forecast minus at/below median (> 0)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are long bars where the market's "
                           "1-day move < 0 and the coin's 1-day move minus the market's < 0"
                           if n_active > 0 else "No active bars: the config never takes the plan's position."),
            "reading": "Gap read from the recorded lag component's raw value, recomputed as coin log move minus market_return where missing.",
        }

    # ---------- 2. criterion ----------
    cases = pd.DataFrame(case_rows, columns=["day", "fc", "ex"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = float(cases["ex"].mean()) if n_cases else None
    t = None
    if n_cases > 0:
        dev = cases["ex"] - mean_ex
        S = dev.groupby(cases["day"]).sum().to_numpy()
        D = len(S)
        if D > 1:
            var_sum = np.sum(S ** 2) * D / (D - 1)
            se = np.sqrt(var_sum) / n_cases
            t = float(mean_ex / se) if se > 0 else None

    sup_val, sup_pass = None, None
    if n_cases > 0:
        med = cases["fc"].median()
        hi = cases.loc[cases["fc"] > med, "ex"]
        lo = cases.loc[cases["fc"] <= med, "ex"]
        if len(hi) and len(lo):
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (need 100) over {n_days} distinct days (need 50).")
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess could not be computed."
    elif mean_ex > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean excess next-bar return positive with t >= 2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "Main measure meets the confirm rule but the supporting check fails, which the plan calls inconclusive."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "Mean excess next-bar return negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_ex,
                         "statistic": ({"name": "t of the mean, same-day cases summed", "value": t}
                                       if t is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are every bar with forecast > 0 whose next bar is in the same window, the coin's mean "
                    "daily return is the mean of all its one-bar returns across its windows, the t uses a standard "
                    "error with deviations summed per UTC day, and the median split puts cases equal to the median "
                    "in the lower group."),
    }
