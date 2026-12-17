import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 8
    RAW = "debug_info.components.fade.last_history_value"
    MIN_DAYS, MIN_CASES = 300, 1000

    def to_utc(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = s.astype("float64")
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "ns" if mx > 1e17 else ("us" if mx > 1e14 else ("ms" if mx > 1e11 else "s"))
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    n_active = 0
    n_agree = 0
    cases = []  # (coin, forecast, ret, day)
    coin_grid_rets = {}

    for coin, wins in bars.items():
        coin_grid_rets.setdefault(coin, [])
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            ts = to_utc(df["timestamp"]).reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            n = len(df)
            close_time = ts + pd.Timedelta(hours=1)  # bar start + 1h = bar close (1h bars)
            close_hour = close_time.dt.hour.values
            close_day = close_time.dt.floor("D").values

            # raw component value; fall back to the 4-bar return from prices where not recorded
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(n, np.nan)
            ret4 = np.full(n, np.nan)
            if n > 4:
                ret4[4:] = close[4:] / close[:-4] - 1.0
            raw_eff = np.where(np.isnan(raw), ret4, raw)

            # forward 8-bar returns inside the window
            fwd = np.full(n, np.nan)
            if n > H:
                fwd[:-H] = close[H:] / close[:-H] - 1.0

            # holding: non-overlapping grid 0, H, 2H, ... per window
            grid = np.arange(0, n, H)
            g = fwd[grid]
            coin_grid_rets[coin].extend(list(g[np.isfinite(g)]))

            active = fc != 0
            for i in np.where(active)[0]:
                n_active += 1
                situ = close_hour[i] == 0
                r = raw_eff[i]
                side_ok = np.isfinite(r) and r != 0 and np.sign(fc[i]) == -np.sign(r)
                if situ and side_ok:
                    n_agree += 1
                cases.append((coin, fc[i], fwd[i], pd.Timestamp(close_day[i]).value))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    situation_check = {"agreement": None if agreement is None else float(agreement), "passed": passed}

    main_name = "forecast-weighted excess 8-bar return after the 00:00 UTC bar"
    main_thr = "positive with t >= 2 to confirm; negative with t <= -2 to reject (t from per-day sums)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": int(n_active), "distinct days with cases": None},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are bars closing at 00:00 UTC whose "
                           "forecast sign is opposite to the 4-bar move (the fade the Fidelity keeps)"
                           if n_active > 0 else "The forecast is never nonzero, so the plan's situation is never traded."),
            "reading": "Situation = bar closing at 00:00 UTC (start 23:00) with sign(forecast) = -sign(fade raw value, or the 4-bar return from prices where not recorded); the calm regime is left to code.",
        }

    mu = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_grid_rets.items()}

    cdf = pd.DataFrame(cases, columns=["coin", "f", "r", "day"])
    cdf["mu"] = cdf["coin"].map(mu)
    cdf["ex"] = cdf["r"] - cdf["mu"]
    cdf = cdf[np.isfinite(cdf["ex"].values) & np.isfinite(cdf["f"].values)].reset_index(drop=True)

    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days with cases": n_days}

    M = None
    t = None
    if n_cases > 0:
        f = cdf["f"].values
        ex = cdf["ex"].values
        af = np.abs(f)
        sw = af.sum()
        if sw > 0:
            M = float((f * ex).sum() / sw)
            grp = pd.DataFrame({"day": cdf["day"].values, "y": f * ex, "w": af}).groupby("day").sum()
            D = len(grp)
            resid = grp["y"].values - M * grp["w"].values
            if D > 1:
                var = (D / (D - 1.0)) * np.sum(resid ** 2) / sw ** 2
                se = np.sqrt(var)
                t = float(M / se) if se > 0 else None

    # supporting check: thirds by |forecast|
    sup_val, sup_pass, sup_t = None, None, None
    if n_cases >= 3:
        af = np.abs(cdf["f"].values)
        order = np.argsort(af, kind="mergesort")
        parts = np.array_split(order, 3)
        signed = np.sign(cdf["f"].values) * cdf["ex"].values
        bot, top = signed[parts[0]], signed[parts[2]]
        if len(bot) > 0 and len(top) > 0:
            sup_val = float(np.mean(top) - np.mean(bot))
            sup_pass = bool(sup_val > 0)
            if len(bot) > 1 and len(top) > 1:
                tt = stats.ttest_ind(top, bot, equal_var=False)
                sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None

    supporting = {"name": "top minus bottom third (by |forecast|) mean signed excess 8-bar return (Welch difference)",
                  "value": sup_val, "passed": sup_pass}

    if n_days < MIN_DAYS or n_cases < MIN_CASES:
        status = "not observable"
        missing = []
        if n_days < MIN_DAYS:
            missing.append(f"{n_days} distinct days with cases (< 300)")
        if n_cases < MIN_CASES:
            missing.append(f"{n_cases} cases (< 1,000)")
        decided = "The plan's minimum counts are not reached: " + " and ".join(missing) + "."
    elif M is None or t is None:
        status = "inconclusive"
        decided = "The t of the forecast-weighted excess return could not be computed, so neither rule is met."
    elif M > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The forecast-weighted excess return is positive with t >= 2 and the top third's signed excess return exceeds the bottom third's."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule (positive, t >= 2) but the supporting check fails (top third not above bottom third)."
    elif M < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted excess return is negative with t <= -2: the 00:00 move continues rather than reverses."
    else:
        status = "inconclusive"
        decided = "The t of the forecast-weighted excess return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": {"name": main_name, "value": M,
                         "statistic": None if t is None else {"name": "t from per-day sums (cases of one day as one piece of evidence)", "value": t},
                         "threshold": main_thr},
        "supporting_check": {**supporting, "welch_t": sup_t} if sup_val is not None else supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are all bars with a nonzero forecast (one per coin per day, so their 8-bar returns do not overlap), "
                    "the holding mean is each coin's mean 8-bar return on the non-overlapping grid of all its windows, "
                    "the day is the UTC date of the case bar's close, thirds are cut on all cases pooled sorted by |forecast|, "
                    "the supporting check passes when the top-minus-bottom difference is above 0, and counts below the minimums give 'not observable'."),
    }
