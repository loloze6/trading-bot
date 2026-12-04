import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    PERIOD = 20
    MIN_DAYS = 30
    COMP = "sweep_depth"

    def to_time(s):
        if np.issubdtype(s.dtype, np.number):
            v = s.astype(float)
            med = np.nanmedian(np.abs(v.values)) if len(v) else 0
            unit = "ms" if med > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def comp_series(df, field):
        flat = "debug_info.components.%s.%s" % (COMP, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].values):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and c.get(field) is not None:
                        try:
                            out[i] = float(c.get(field))
                        except Exception:
                            pass
        return pd.Series(out)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            low = pd.to_numeric(df["low"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = comp_series(df, "last_history_value")
            post = comp_series(df, "post_pipeline_value")
            prior_low = low.shift(1).rolling(PERIOD, min_periods=PERIOD).min()
            price_sit = (low < prior_low) & (close >= prior_low)
            price_ok = prior_low.notna()
            sit = np.where(raw.notna().values, (raw.values > 0),
                           np.where(price_ok.values, price_sit.values, False))
            active = fc.values != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc.values > 0)).sum())
            prepared[coin][w] = dict(close=close.values.astype(float), fc=fc.values.astype(float),
                                     post=post.values.astype(float), ts=to_time(df["timestamp"]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9
    main_name = "mean excess 3-bar return on case bars (vs coin's mean 3-bar return), before costs"
    thr = "confirm: mean > 0 with t >= 2 over >= 30 case-days and slope > 0; reject: mean < 0 with t <= -2 over >= 30 case-days"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of a sweep-and-reclaim of the "
                           "prior 20-day low (or no active bars at all), so the config does not do what the Fidelity says."),
            "reading": "Situation read from the recorded raw sweep_depth value (> 0) where recorded, else from prices "
                       "(low below the prior 20-bar lowest low of the window and close at or above it).",
        }

    # ---------- criterion ----------
    case_rows = []
    for coin, wins in prepared.items():
        grid_rets = []
        for w, d in wins.items():
            c = d["close"]
            n = len(c)
            for p in range(0, n - H, H):
                if c[p] > 0 and np.isfinite(c[p]) and np.isfinite(c[p + H]):
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for w, d in wins.items():
            c, fc, post, ts = d["close"], d["fc"], d["post"], d["ts"]
            n = len(c)
            ref = 0.0
            used_cells = set()
            for t in range(n):
                f = fc[t]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND:
                    ref = f
                    cell = t // H
                    if cell in used_cells:
                        continue
                    used_cells.add(cell)
                    if t + H < n and c[t] > 0 and np.isfinite(c[t]) and np.isfinite(c[t + H]):
                        ex = c[t + H] / c[t] - 1.0 - drift
                        case_rows.append((ts.iloc[t].floor("D"), ex, post[t]))
                else:
                    ref = min(ref, f)

    n_cases = len(case_rows)
    if n_cases > 0:
        cdf = pd.DataFrame(case_rows, columns=["day", "ex", "post"])
        daily = cdf.groupby("day")["ex"].sum()
        n_days = int(len(daily))
        mean_case = float(cdf["ex"].mean())
    else:
        cdf = None
        daily = pd.Series(dtype=float)
        n_days = 0
        mean_case = None

    t_stat = None
    if n_days >= 2:
        sd = float(daily.std(ddof=1))
        if sd > 0:
            t_stat = float(daily.mean() / (sd / np.sqrt(n_days)))

    slope = None
    if cdf is not None:
        s = cdf.dropna(subset=["ex", "post"])
        if len(s) >= 2 and s["post"].nunique() >= 2:
            slope = float(np.polyfit(s["post"].values, s["ex"].values, 1)[0])
    slope_pass = (slope > 0) if slope is not None else None

    counts = {"case-days": n_days, "cases": n_cases}
    reading = ("Cases are long forecast rises of at least 2 points from the lowest positive forecast since the last bet "
               "(reset at flat), the first such bet in each 3-bar cell of a window counted from its first row; the "
               "reported value is the mean excess over cases, the t is over per-day summed deviations; the slope is "
               "fitted on cases with a recorded sweep_depth post_pipeline_value.")

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 case-days (%d), the minimum the plan requires for any verdict." % n_days
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t over case-days could not be computed (zero dispersion), so neither confirm nor reject is met."
    elif mean_case > 0 and t_stat >= 2 and slope_pass is True:
        status = "confirmed"
        decided = "Mean excess 3-bar return > 0 with t >= 2 over at least 30 case-days, and the slope on the forecast is above 0."
    elif mean_case < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Mean excess 3-bar return < 0 with t <= -2 over at least 30 case-days."
    elif mean_case > 0 and t_stat >= 2:
        status = "inconclusive"
        decided = "A confirming mean (t >= 2) but the slope on the forecast is at or below 0 (or not computable)."
    else:
        status = "inconclusive"
        decided = "The t over case-days lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_case,
                         "statistic": ({"name": "t of the mean over case-days", "value": t_stat}
                                       if t_stat is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "OLS slope of excess 3-bar return on post_pipeline_value > 0",
                             "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
