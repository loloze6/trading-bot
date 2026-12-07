import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.push.last_history_value"
    TH = 2.0
    MIN_CASES = 100
    MIN_DAYS = 100

    def to_days(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = s.astype("float64")
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "s" if mx < 1e11 else ("ms" if mx < 1e14 else ("us" if mx < 1e17 else "ns"))
            dt = pd.to_datetime(v, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.strftime("%Y-%m-%d").values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    coin_frames = {}
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        frames = []
        for w in sorted(wins.keys(), key=lambda x: (len(str(x)), str(x))):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").astype(float)
            else:
                raw = pd.Series(np.nan, index=df.index)
            # recompute the raw component from prices (inside the window) where it is not recorded
            dret = close.pct_change()
            vol = dret.rolling(30, min_periods=30).std(ddof=1)
            rec = (close / close.shift(3) - 1.0) / vol
            raw_full = raw.where(raw.notna(), rec)

            active = fc.notna() & (fc != 0)
            agree = active & (raw_full > 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

            nxt = close.shift(-1) / close - 1.0
            frames.append(pd.DataFrame({
                "day": to_days(df["timestamp"]),
                "f": fc.values,
                "r": nxt.values,
                "trend": df["regime_trend"].astype(str).values,
                "agit": df["regime_agitation"].astype(str).values,
            }))
        if frames:
            coin_frames[coin] = pd.concat(frames, ignore_index=True)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "forecast-weighted mean next-day excess return (regime, forecast > 0)"
    thr = "confirm: > 0 with day-clustered t >= 2 and slope > 0; reject: < 0 with t <= -2, or slope < 0 with t <= -2"
    reading = ("Situation = raw push (3-day return / 30-day std) > 0 with a long forecast, recomputed from prices where "
               "unrecorded; regime = regime_trend 'rising' and regime_agitation 'agitated'; excess = next close-to-close "
               "return minus the coin's mean daily return over all its windows; t of the weighted mean and of the slope "
               "are day-clustered (each day's cases summed into one); counts below the minimum give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": ("No active bars in the record." if agreement is None else
                           f"Only {agreement:.1%} of active bars are long bars after a positive scaled 3-day return, "
                           "below 90 %: the forecast does not follow the plan's situation and side."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []
    for coin, d in coin_frames.items():
        mu = d["r"].dropna().mean()
        sel = d[(d["trend"] == "rising") & (d["agit"] == "agitated") & (d["f"] > 0) & d["r"].notna()].copy()
        if len(sel) == 0:
            continue
        sel["e"] = sel["r"] - mu
        sel["coin"] = coin
        cases.append(sel[["day", "f", "e"]])
    C = pd.concat(cases, ignore_index=True) if cases else pd.DataFrame(columns=["day", "f", "e"])
    n_cases = int(len(C))
    n_days = int(C["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    m = t_m = slope = t_s = None
    if n_cases > 0:
        f = C["f"].values.astype(float)
        e = C["e"].values.astype(float)
        days = C["day"].values
        sf = f.sum()
        m = float((f * e).sum() / sf)
        D = n_days
        if D > 1:
            u = pd.Series(f * (e - m)).groupby(days).sum().values
            var = (u ** 2).sum() / sf ** 2 * D / (D - 1)
            t_m = float(m / np.sqrt(var)) if var > 0 else None
        if n_cases > 1 and np.var(f) > 0:
            fm = f.mean()
            xc = f - fm
            sxx = (xc ** 2).sum()
            slope = float((xc * (e - e.mean())).sum() / sxx)
            a = e.mean() - slope * fm
            res = e - a - slope * f
            if D > 1:
                g = pd.Series(xc * res).groupby(days).sum().values
                vs = (g ** 2).sum() / sxx ** 2 * D / (D - 1)
                t_s = float(slope / np.sqrt(vs)) if vs > 0 else None

    sup = {"name": "OLS slope of next-day excess return on forecast > 0",
           "value": slope, "passed": (None if slope is None else bool(slope > 0))}
    main = {"name": main_name, "value": m,
            "statistic": (None if t_m is None else {"name": "day-clustered t of the weighted mean", "value": t_m}),
            "threshold": thr}
    base = {"situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": main, "supporting_check": sup, "counts": counts, "reading": reading}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        base["status"] = "not observable"
        base["decided_by"] = (f"The plan needs at least {MIN_CASES} cases on at least {MIN_DAYS} distinct days; "
                              f"the record has {n_cases} cases on {n_days} days.")
        return base

    conf = (m is not None and t_m is not None and m > 0 and t_m >= TH and slope is not None and slope > 0)
    rej_main = (m is not None and t_m is not None and m < 0 and t_m <= -TH)
    rej_slope = (slope is not None and t_s is not None and slope < 0 and t_s <= -TH)

    if conf:
        status = "confirmed"
        why = f"Confirm rule met: weighted mean excess {m:.5f} > 0 with t {t_m:.2f} >= 2, and slope {slope:.5f} > 0."
    elif rej_main or rej_slope:
        status = "rejected"
        parts = []
        if rej_main:
            parts.append(f"weighted mean excess {m:.5f} < 0 with t {t_m:.2f} <= -2")
        if rej_slope:
            parts.append(f"slope {slope:.5f} < 0 with t {t_s:.2f} <= -2")
        why = "Reject rule met: " + " and ".join(parts) + "."
    else:
        status = "inconclusive"
        why = ("Inconclusive rule: neither the confirm rule (mean > 0, t >= 2, slope > 0) nor the reject rule is met"
               + (f" (mean {m:.5f}, t {t_m if t_m is None else round(t_m, 2)}, slope {slope})." if m is not None else "."))
    base["status"] = status
    base["decided_by"] = why
    return base
