import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.depth_below_high.last_history_value"

    def _f(x):
        try:
            x = float(x)
        except Exception:
            return None
        return x if np.isfinite(x) else None

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): close below its 14-day highest close (swing-scaled depth < 0); side: short.
    # The regime is not part of this check.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # fallback when the raw value is not recorded: rebuild the sign from closes in this window
            hi14 = close.rolling(14, min_periods=1).max()
            fallback_below = close < hi14
            active = fc.notna() & (fc != 0)
            for i in np.where(active.values)[0]:
                n_active += 1
                r = raw.iloc[i]
                below = (r < 0) if pd.notna(r) else bool(fallback_below.iloc[i])
                if below and fc.iloc[i] < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "size-weighted short excess gain over 5 bars, -forecast/10 x (5-bar return - coin mean 5-bar return)"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    reading_base = ("Situation check uses raw depth < 0 with forecast < 0 on active bars (regime excluded); "
                    "the t is the mean of per-day summed deviations over their standard error (days as units) while the "
                    "reported mean is over cases; the deepest third is the ceil(n/3) most negative forecasts with an "
                    "unweighted mean excess return; the coin mean is over its 5-bar grid returns of all windows; fewer "
                    "than 30 grid days is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the close sits below "
                           "its 14-day high close, so the config does not do what the plan's situation and side say."),
            "reading": reading_base,
        }

    # ---------- 2. Criterion ----------
    cases = []  # (day, forecast, excess)
    for coin, wins in bars.items():
        grid_rets = []
        grid_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if (trend[i] == "falling" and agit[i] == "calm"
                        and np.isfinite(fc[i]) and fc[i] < 0 and pd.notna(ts.iloc[i])):
                    grid_rows.append((ts.iloc[i].strftime("%Y-%m-%d"), float(fc[i]), r))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for day, f, r in grid_rows:
            cases.append((day, f, r - mu))

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "forecast", "excess"])
        cdf["dev"] = -cdf["forecast"] / 10.0 * cdf["excess"]
        n_days = int(cdf["day"].nunique())
    else:
        cdf = None
        n_days = 0

    mean_val = None
    t_val = None
    if cdf is not None:
        mean_val = float(cdf["dev"].mean())
        daily = cdf.groupby("day")["dev"].sum().values
        if len(daily) >= 2:
            sd = float(np.std(daily, ddof=1))
            if sd > 0:
                t_val = float(np.mean(daily) / (sd / np.sqrt(len(daily))))

    sup_val = None
    sup_pass = None
    n_deep = 0
    if cdf is not None:
        n_deep = int(np.ceil(n_cases / 3.0))
        deep = cdf.sort_values("forecast", kind="mergesort").iloc[:n_deep]
        if len(deep) > 0:
            sup_val = float(deep["excess"].mean())
            sup_pass = bool(sup_val < 0)

    counts = {"distinct grid days with a case": n_days, "cases": int(n_cases), "deepest-third cases": n_deep}

    if n_days < 30:
        status = "not observable"
        decided = f"The minimum of 30 distinct grid days with a case is not reached ({n_days})."
    elif t_val is None or mean_val is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_val > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main measure's mean is above 0 with t >= 2 and the deepest third's excess return is below 0."
        else:
            status = "inconclusive"
            decided = "A confirming t with a failed supporting check is inconclusive."
    elif mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "The main measure's mean is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or does not match the mean's sign), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": t_val} if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "deepest third: mean 5-bar return minus coin mean < 0",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
