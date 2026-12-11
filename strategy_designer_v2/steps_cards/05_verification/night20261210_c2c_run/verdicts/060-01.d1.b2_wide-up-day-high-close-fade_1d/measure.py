import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    THRESH_RANGE = 2.0
    VOL_PERIOD = 20
    MIN_DAYS = 30
    EPS = 1e-9

    # ---------- coin mean daily return over all windows ----------
    coin_mu = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            r = (c.shift(-1) / c - 1.0).iloc[:-1]
            rets.append(r.dropna())
        allr = pd.concat(rets) if rets else pd.Series(dtype=float)
        coin_mu[coin] = float(allr.mean()) if len(allr) else np.nan

    # ---------- situation check and case collection ----------
    n_active_checkable = 0
    n_agree = 0
    n_active_total = 0
    cases = []  # (day, weight, excess_gain)

    for coin, wins in bars.items():
        mu = coin_mu.get(coin, np.nan)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            o = pd.to_numeric(df["close"], errors="coerce")
            h = pd.to_numeric(df["high"], errors="coerce")
            l = pd.to_numeric(df["low"], errors="coerce")
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

            ret1 = o / o.shift(1) - 1.0
            up = ret1 > 0
            sd = ret1.rolling(VOL_PERIOD, min_periods=VOL_PERIOD).std()
            rng = ((h - l) / o) / sd
            checkable = ret1.notna() & rng.notna() & np.isfinite(rng)
            situation = up & (rng >= THRESH_RANGE - EPS)

            active = f != 0
            n_active_total += int(active.sum())
            ac = active & checkable
            n_active_checkable += int(ac.sum())
            n_agree += int((ac & situation & (f < 0)).sum())

            # cases for the criterion
            nxt = o.shift(-1) / o - 1.0
            for i in np.where((f < 0).values)[0]:
                r = nxt.iloc[i]
                if pd.isna(r) or pd.isna(mu) or pd.isna(ts.iloc[i]):
                    continue
                x = -(float(r) - mu)
                cases.append((ts.iloc[i].floor("D"), abs(float(f.iloc[i])), x))

    agreement = (n_agree / n_active_checkable) if n_active_checkable > 0 else None
    passed = agreement is not None and agreement >= 0.90

    reading = ("The situation is rebuilt per window as close > prior close and ((high-low)/close) / "
               "std(ddof=1) of the last 20 one-bar returns including bar t >= 2, active bars whose "
               "situation cannot be computed (first bars of a window) are left out of the agreement; "
               "the day-clustered t uses per-day sums of w*(x-mean) over sum(w) with a G/(G-1) correction, "
               "and the plan's 'fewer than 30 distinct days' minimum is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active_total,
                       "active bars checkable": n_active_checkable},
            "decided_by": ("Fewer than 90 % of the active bars are wide up-days (close above prior close, "
                           "range >= 2 x 20-day return std) with a short forecast, as the Fidelity requires."),
            "reading": reading,
        }

    # ---------- criterion ----------
    main_name = "|forecast|-weighted mean excess next-bar gain of the short"
    thr = "confirm: mean > 0 with t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2"
    cdf = pd.DataFrame(cases, columns=["day", "w", "x"]) if cases else pd.DataFrame(columns=["day", "w", "x"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"active bars (distinct days)": n_days, "active bars": n_cases}

    if n_days < MIN_DAYS or n_cases == 0 or cdf["w"].sum() <= 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "Spearman(|forecast|, excess next-day fall) > 0",
                                 "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_days} distinct days with active bars, below the plan's minimum of 30.",
            "reading": reading,
        }

    W = cdf["w"].sum()
    m = float((cdf["w"] * cdf["x"]).sum() / W)
    dev = cdf["w"] * (cdf["x"] - m)
    per_day = dev.groupby(cdf["day"]).sum()
    G = len(per_day)
    var = float((per_day ** 2).sum()) / (W ** 2)
    if G > 1:
        var *= G / (G - 1.0)
    se = np.sqrt(var)
    t = float(m / se) if se > 0 else (np.inf if m > 0 else (-np.inf if m < 0 else 0.0))

    if cdf["w"].nunique() > 1 and cdf["x"].nunique() > 1:
        rho = float(stats.spearmanr(cdf["w"], cdf["x"]).correlation)
    else:
        rho = np.nan
    sup_pass = bool(np.isfinite(rho) and rho > 0)

    if m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The weighted mean excess gain is positive with t >= 2 and the rank correlation is above 0."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean excess gain is negative with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the rank correlation is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of the weighted mean, cases of one day summed",
                                       "value": float(t) if np.isfinite(t) else None},
                         "threshold": thr},
        "supporting_check": {"name": "Spearman(|forecast|, excess next-day fall) > 0",
                             "value": rho if np.isfinite(rho) else None, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
