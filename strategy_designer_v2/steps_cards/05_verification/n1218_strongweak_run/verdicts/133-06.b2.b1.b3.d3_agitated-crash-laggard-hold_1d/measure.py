import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MKT_LEVEL = -0.05
    MIN_DAYS = 30
    EPS = 1e-12

    def col(df, name):
        return df[name] if name in df.columns else pd.Series(np.nan, index=df.index)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    # case store
    cases = []  # dicts: excess, day, fall

    for coin, wins in bars.items():
        # normal drift: mean 3-bar return on the non-overlapping grid of all windows
        grid_rets = []
        prepared = {}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            n = len(close)
            for i in range(0, n - H, H):
                if np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    grid_rets.append(close[i + H] / close[i] - 1.0)
            prepared[w] = df
        drift = float(np.mean(grid_rets)) if len(grid_rets) else np.nan

        for w, df in prepared.items():
            close = df["close"].astype(float)
            own_lr = np.log(close / close.shift(1))
            lrs = [own_lr]
            k = 1
            while ("other_close_%d" % k) in df.columns:
                oc = pd.to_numeric(df["other_close_%d" % k], errors="coerce").astype(float)
                lrs.append(np.log(oc / oc.shift(1)))
                k += 1
            lr_mat = pd.concat(lrs, axis=1)
            mkt_re = lr_mat.mean(axis=1, skipna=True)
            rel_re = own_lr - mkt_re

            mkt_raw = pd.to_numeric(col(df, "debug_info.components.crash.last_history_value"), errors="coerce")
            rel_raw = pd.to_numeric(col(df, "debug_info.components.lag.last_history_value"), errors="coerce")
            mkt = mkt_raw.where(mkt_raw.notna(), mkt_re)
            rel = rel_raw.where(rel_raw.notna(), rel_re)

            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            situation = ((mkt <= MKT_LEVEL + EPS) & (rel < 0)).values

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            # ---------- bets (long side) ----------
            low = 0.0
            bet = np.zeros(len(fc), dtype=bool)
            for i, f in enumerate(fc):
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND - EPS:
                    bet[i] = True
                    low = f
                else:
                    low = min(low, f)

            closev = close.values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(fc)
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(closev[t]) and np.isfinite(closev[t + H]) and closev[t] > 0):
                    continue
                if not np.isfinite(drift):
                    continue
                ret = closev[t + H] / closev[t] - 1.0
                m = mkt.iloc[t]
                cases.append({
                    "excess": ret - drift,
                    "day": ts.iloc[t].floor("D").isoformat(),
                    "fall": -float(m) if np.isfinite(m) else np.nan,
                })

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean excess 3-bar return of long cases over the coin's normal 3-bar drift"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    sup_name = "OLS slope of excess 3-bar return on the market's one-day fall (-crash raw)"
    reading = ("Cases are long bets (forecast rise >= 2 points from its lowest long level since the last bet), "
               "the first bet of each 3-bar grid cell per window; the market's move is the mean one-day log move of the 12 coins "
               "(recorded raw values, recomputed from closes where missing); the day-clustered t uses deviations summed per UTC day "
               "with a D/(D-1) correction; the plan's 30-crash-day minimum is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the 12 coins' mean one-day "
                           "log move is <= -0.05 and the coin's move is below it."),
            "reading": reading,
        }

    cdf = pd.DataFrame(cases, columns=["excess", "day", "fall"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"crash days carrying cases": n_days, "cases": n_cases}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": passed}

    mean = float(cdf["excess"].mean()) if n_cases else None
    tval = None
    if n_cases >= 2 and n_days >= 2:
        dev = cdf["excess"] - mean
        S = dev.groupby(cdf["day"]).sum().values
        var = float(np.sum(S ** 2)) / (n_cases ** 2) * (n_days / (n_days - 1.0))
        if var > 0:
            tval = mean / np.sqrt(var)

    slope = None
    sub = cdf.dropna(subset=["excess", "fall"])
    if len(sub) >= 3 and np.var(sub["fall"].values) > 0:
        x = sub["fall"].values
        y = sub["excess"].values
        slope = float(np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2))
    slope_pass = (slope > 0) if slope is not None else None

    mm = {"name": main_name, "value": mean,
          "statistic": ({"name": "t of the mean, deviations summed per day", "value": float(tval)}
                        if tval is not None else None),
          "threshold": thr}
    sup = {"name": sup_name, "value": slope, "passed": slope_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than the plan's 30 distinct crash days carrying cases (%d)." % n_days
    elif tval is not None and mean > 0 and tval >= 2 and slope_pass:
        status = "confirmed"
        decided = "Mean excess 3-bar return above 0 with t >= 2 and a positive slope on the market's fall."
    elif tval is not None and mean < 0 and tval <= -2:
        status = "rejected"
        decided = "Mean excess 3-bar return below 0 with t <= -2."
    else:
        status = "inconclusive"
        if tval is not None and tval >= 2:
            decided = "t >= 2 but the slope on the market's fall is at or below 0 (or undefined): inconclusive."
        else:
            decided = "|t| < 2 (or t undefined): inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": mm,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
