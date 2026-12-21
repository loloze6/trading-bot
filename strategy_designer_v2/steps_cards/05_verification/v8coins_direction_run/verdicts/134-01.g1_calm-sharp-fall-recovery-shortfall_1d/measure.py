import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    THRESH_FALL = -2.0
    MIN_CASES = 30
    TOL = 1e-9

    def _prep(df):
        df = df.copy()
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.sort_values("timestamp").reset_index(drop=True)
        df["close"] = pd.to_numeric(df["close"], errors="coerce")
        df["forecast"] = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
        return df

    # ---------- 1. situation check ----------
    # Fall component (VolatilityScaledReturnComponent, period 1, vol_period 20, lag 2),
    # recomputed from prices inside each window because detector components are not recorded.
    n_active = 0
    n_agree = 0
    n_active_unknown = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = _prep(df)
            r1 = d["close"].pct_change(1)
            vol = r1.rolling(20, min_periods=20).std(ddof=1)
            raw = r1 / vol.replace(0, np.nan)
            d["fall"] = raw.shift(2)
            prepared[(coin, w)] = d
            act = d["forecast"] != 0
            known = d["fall"].notna()
            n_active_unknown += int((act & ~known).sum())
            a = act & known
            n_active += int(a.sum())
            ok = a & (d["fall"] <= THRESH_FALL + TOL) & (d["forecast"] < 0)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading_base = (
        "The fall is recomputed per window as the 1-day return two bars back over the std (ddof 1) of the 20 daily returns ending on that day, "
        "active bars too early in a window to compute it are left out of the agreement; cases are bars where the forecast turns negative from >= 0 "
        "(within a window), per coin a case less than 10 days after the previous kept case is dropped, the forecast's size is its absolute value, "
        "the day-clustered t uses the per-day sums of deviations with a G/(G-1) correction, and the 30 'independent cases' are the kept cases with a 10-day return."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars without fall history": n_active_unknown},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the fall day's "
                           "volatility-scaled return (lag 2) is at or below -2 usual moves"
                           if n_active > 0 else "No active bar where the plan's situation could be checked."),
            "reading": reading_base,
        }

    # ---------- 2. criterion ----------
    # coin drift: mean 10-day return on non-overlapping grid of all windows
    drift = {}
    for coin in bars.keys():
        rets = []
        for (c, w), d in prepared.items():
            if c != coin:
                continue
            cl = d["close"].values
            for i in range(0, len(cl) - H, H):
                if np.isfinite(cl[i]) and np.isfinite(cl[i + H]) and cl[i] != 0:
                    rets.append(cl[i + H] / cl[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []
    for coin in bars.keys():
        cand = []
        for (c, w), d in prepared.items():
            if c != coin:
                continue
            f = d["forecast"].values
            cl = d["close"].values
            ts = d["timestamp"]
            for i in range(len(d)):
                prev = f[i - 1] if i > 0 else 0.0
                if f[i] < 0 and prev >= 0:
                    ret = np.nan
                    if i + H < len(d) and np.isfinite(cl[i]) and np.isfinite(cl[i + H]) and cl[i] != 0:
                        ret = cl[i + H] / cl[i] - 1.0
                    cand.append((ts.iloc[i], f[i], ret))
        cand.sort(key=lambda x: x[0])
        last = None
        for t, f, ret in cand:
            if last is not None and (t - last) < pd.Timedelta(days=H):
                continue
            last = t
            if np.isfinite(ret) and np.isfinite(drift.get(coin, np.nan)):
                ex = -(ret - drift[coin])
                cases.append({"coin": coin, "day": t.normalize(), "size": abs(f), "x": ex})

    n_cases = len(cases)
    cdf = pd.DataFrame(cases) if n_cases else pd.DataFrame(columns=["coin", "day", "size", "x"])
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    mean_x = float(cdf["x"].mean()) if n_cases else None
    t_val = None
    if n_cases >= 2:
        dev = cdf["x"] - mean_x
        S = dev.groupby(cdf["day"]).sum().values
        G = len(S)
        if G >= 2:
            var = (G / (G - 1)) * np.sum(S ** 2) / (n_cases ** 2)
            if var > 0:
                t_val = float(mean_x / np.sqrt(var))

    rho = None
    if n_cases >= 3 and cdf["size"].nunique() > 1 and cdf["x"].nunique() > 1:
        r = stats.spearmanr(cdf["size"].values, cdf["x"].values).correlation
        rho = float(r) if np.isfinite(r) else None
    sup_pass = (rho > 0) if rho is not None else None

    main = {
        "name": "mean short-side excess 10-day return per case",
        "value": mean_x,
        "statistic": {"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None,
        "threshold": "confirm: positive with t >= 2 (and rank correlation > 0); reject: negative with t <= -2",
    }
    sup = {"name": "Spearman rank correlation of forecast size vs short-side excess return",
           "value": rho, "passed": sup_pass}
    counts = {"independent cases": n_cases, "days with cases": n_days}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} independent cases, below the plan's minimum of 30."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_x > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean short-side excess 10-day return is positive with t >= 2 and the rank correlation is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming t whose rank correlation is not above 0 is inconclusive."
    elif mean_x < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean short-side excess 10-day return is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
