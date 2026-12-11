import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    LOC_COL = "debug_info.components.close_pos.last_history_value"
    TOL = 1e-9

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    case_rows = []      # (day, weight, short_excess, |forecast|)

    # Each coin's mean daily return, over all of its windows together.
    coin_mu = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(float)
            r = c[1:] / c[:-1] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mu[coin] = float(np.mean(allr)) if len(allr) else np.nan

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            h = pd.to_numeric(df["high"], errors="coerce").to_numpy(float)
            l = pd.to_numeric(df["low"], errors="coerce").to_numpy(float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(float)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(float)
            n = len(df)

            # Close location in the day's range (raw, from the record when present, else from prices).
            loc_price = np.where(h - l > 0, 2.0 * (c - l) / (h - l) - 1.0, np.nan)
            if LOC_COL in df.columns:
                loc_raw = pd.to_numeric(df[LOC_COL], errors="coerce").to_numpy(float)
                loc = np.where(np.isfinite(loc_raw), loc_raw, loc_price)
            else:
                loc = loc_price
            upper = np.isfinite(loc) & (loc >= 0.0 - TOL)   # position >= 0  <=> CloseLocation >= 0.5

            # Range in 20-day return std, from prices (detector component not recorded).
            ret = np.full(n, np.nan)
            ret[1:] = c[1:] / c[:-1] - 1.0
            sd = pd.Series(ret).rolling(20, min_periods=20).std(ddof=1).to_numpy()
            prev_c = np.full(n, np.nan)
            prev_c[1:] = c[:-1]
            with np.errstate(divide="ignore", invalid="ignore"):
                rng_a = ((h - l) / prev_c) / sd
                rng_b = ((h - l) / c) / sd
            rng_known = np.isfinite(rng_a) | np.isfinite(rng_b)
            wide = (np.nan_to_num(rng_a, nan=-1) >= 2.0 * 0.99) | (np.nan_to_num(rng_b, nan=-1) >= 2.0 * 0.99)
            # Where 20 in-window returns are not yet available, use the detector's recorded decision.
            reg = df["regime"].astype(str).to_numpy() if "regime" in df.columns else np.array([""] * n)
            wide = np.where(rng_known, wide, reg == "mean_reversion")

            situation = wide & upper
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (f < 0)).sum())

            # Cases for the criterion: forecast < 0, next-day return within the window.
            mu = coin_mu.get(coin, np.nan)
            days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").to_numpy()
            for i in range(n - 1):
                if f[i] < 0 and np.isfinite(c[i]) and np.isfinite(c[i + 1]) and np.isfinite(mu) and c[i] != 0:
                    r1 = c[i + 1] / c[i] - 1.0
                    x = -(r1 - mu)
                    case_rows.append((days[i], abs(f[i]), x))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "|forecast|-weighted mean next-day short excess return (vs coin's mean daily return)"
    thr = "confirm: mean > 0 with t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2"
    reading = ("Situation computed from prices as (high-low)/close over the 20-bar std of daily returns >= 2 "
               "(accepting either previous or current close as the range's base, 1% tolerance, and the detector's "
               "recorded regime on a window's first 20 bars) and close position >= 0 (location >= 0.5); the weighted "
               "t uses a day-clustered standard error of the weighted mean; the supporting check uses unweighted "
               "group means; the plan's 30-case-day minimum is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"distinct case days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars on wide-range days "
                           "closing in the upper half of their range, as the plan's situation requires."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    if case_rows:
        cdf = pd.DataFrame(case_rows, columns=["day", "w", "x"])
    else:
        cdf = pd.DataFrame(columns=["day", "w", "x"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    m = None
    t = None
    if n_cases > 0 and cdf["w"].sum() > 0:
        W = float(cdf["w"].sum())
        m = float((cdf["w"] * cdf["x"]).sum() / W)
        dev = cdf["w"] * (cdf["x"] - m)
        per_day = dev.groupby(cdf["day"]).sum().to_numpy(float)
        G = len(per_day)
        if G > 1:
            var = (G / (G - 1)) * float(np.sum(per_day ** 2)) / W ** 2
            se = np.sqrt(var)
            t = float(m / se) if se > 0 else None

    # Supporting check
    diff = None
    welch_t = None
    sup_pass = None
    if n_cases > 0:
        hi = cdf.loc[cdf["w"] >= 10, "x"].astype(float).to_numpy()
        lo = cdf.loc[cdf["w"] < 10, "x"].astype(float).to_numpy()
        if len(hi) >= 1 and len(lo) >= 1:
            diff = float(np.mean(hi) - np.mean(lo))
            if len(hi) >= 2 and len(lo) >= 2:
                tt = stats.ttest_ind(hi, lo, equal_var=False)
                welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(diff > 0)
        else:
            sup_pass = False
        n_hi, n_lo = int(len(hi)), int(len(lo))
    else:
        n_hi, n_lo = 0, 0

    counts = {"distinct case days": n_days, "case bars": n_cases,
              "cases |forecast| >= 10": n_hi, "cases |forecast| < 10": n_lo}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct case days across the coins, below the plan's minimum of 30."
    elif m is not None and t is not None and m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The weighted mean short excess return is above 0 with t >= 2 and the supporting difference is above 0."
    elif m is not None and t is not None and m < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean short excess return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        if m is not None and t is not None and m > 0 and t >= 2:
            decided = "The main measure meets the confirm rule but the supporting difference is not above 0."
        else:
            decided = "Neither the confirm nor the reject rule is met (t between -2 and 2 or the sign does not match)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": ({"name": "t of weighted mean, cases summed per day", "value": t}
                                       if t is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "short excess, |forecast|>=10 minus |forecast|<10 (Welch t "
                                     + (f"{welch_t:.3f}" if welch_t is not None else "n/a") + ")",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
