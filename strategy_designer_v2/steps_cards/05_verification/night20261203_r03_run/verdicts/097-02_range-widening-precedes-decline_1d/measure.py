import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.range_widening.last_history_value"

    def to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = s.astype(float)
            unit = "ms" if v.abs().median() > 1e11 else "s"
            d = pd.to_datetime(v, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True, errors="coerce")
        return d.dt.floor("D").astype(str).values

    def recompute_raw(df):
        rel = (df["high"].astype(float) - df["low"].astype(float)) / df["close"].astype(float)
        short = rel.rolling(10, min_periods=10).mean()
        long = rel.rolling(90, min_periods=90).mean()
        return short / long - 1.0

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if raw.isna().any():
                rc = recompute_raw(df)
                raw = raw.where(raw.notna(), rc)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean of size-weighted short-direction 5-bar excess return (rising calm, forecast < 0)"
    thr_words = "confirm: mean > 0 with t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2; at least 30 days of cases"
    sup_name = "short-direction excess return, larger half of |forecast| minus smaller half"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the 10-day mean "
                           "relative range exceeds its 90-day mean (raw expansion > 0)"
                           if n_active > 0 else "The record has no bar with a non-zero forecast to compare with the plan's situation."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    # coin's normal 5-bar drift: mean of non-overlapping grid returns over all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            days = to_day(df["timestamp"])
            for i in range(0, len(df) - H, H):
                if not (tr[i] == "rising" and ag[i] == "calm"):
                    continue
                f = fc[i]
                if not np.isfinite(f) or f >= 0:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                ex_short = -(r - drift[coin])
                size = -f / 10.0
                rows.append({"day": days[i], "f": f, "ex": ex_short, "val": size * ex_short})

    cases = pd.DataFrame(rows, columns=["day", "f", "ex", "val"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_val = float(cases["val"].mean()) if n_cases else None
    t = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["val"] - mean_val
        S = dev.groupby(cases["day"]).sum().values
        G = len(S)
        se = np.sqrt(np.sum(S ** 2) * G / (G - 1)) / n_cases
        if se > 0:
            t = float(mean_val / se)

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        a = cases["f"].abs()
        med = a.median()
        big = cases.loc[a > med, "ex"]
        small = cases.loc[a <= med, "ex"]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_days < 30:
        status = "not observable"
        decided = f"The minimum of 30 days of cases is not reached ({n_days} days)."
    elif t is None:
        status = "inconclusive"
        decided = "No t could be computed, so neither the confirm nor the reject rule is met."
    elif mean_val > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The weighted short-direction excess mean is above 0 with t >= 2 over at least 30 days, and the gradient (larger minus smaller half) is above 0."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule but the supporting check (larger minus smaller half) is not above 0."
    elif mean_val < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted short-direction excess mean is below 0 with t <= -2 over at least 30 days of cases."
    else:
        status = "inconclusive"
        decided = "The t lies strictly between -2 and 2 (or its sign disagrees with the mean), so neither confirm nor reject is met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": ({"name": "t of the mean, deviations summed per day", "value": t} if t is not None else None),
            "threshold": thr_words,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": {"days of cases": n_days, "cases": n_cases},
        "decided_by": decided,
        "reading": ("The main measure is the plain mean of (-forecast/10) x short-direction excess return per case "
                    "(the plan says 'the mean of these values'), the drift is each coin's mean 5-bar return on the "
                    "non-overlapping grid of all its windows, the day-clustered t uses a G/(G-1) correction, the "
                    "halves split at the median of |forecast| (above vs at-or-below) with unweighted means, and the "
                    "situation check counts an active bar as agreeing when its raw expansion is above 0 and its "
                    "forecast is negative (raw recomputed from prices where not recorded)."),
    }
