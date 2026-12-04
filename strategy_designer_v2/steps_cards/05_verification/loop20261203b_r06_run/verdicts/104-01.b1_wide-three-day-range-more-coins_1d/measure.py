import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "range3_vs_mean20"
    H = 5
    MIN_CASES = 100

    def to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            med = np.nanmedian(v.values) if len(v) else 0
            unit = "ms" if med > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def raw_from_record(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                val = np.nan
                try:
                    d = v
                    if isinstance(d, str):
                        d = json.loads(d)
                    if isinstance(d, dict) and COMP in d and isinstance(d[COMP], dict):
                        x = d[COMP].get("last_history_value", np.nan)
                        val = float(x) if x is not None else np.nan
                except Exception:
                    val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    def raw_from_prices(df):
        hi = pd.to_numeric(df["high"], errors="coerce")
        lo = pd.to_numeric(df["low"], errors="coerce")
        span = hi.rolling(3, min_periods=3).max() - lo.rolling(3, min_periods=3).min()
        base = (hi - lo).rolling(20, min_periods=20).mean()
        r = span / base
        r[base == 0] = np.nan
        return r

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = raw_from_record(df)
            rawp = raw_from_prices(df)
            raw = raw.where(raw.notna(), rawp)
            active = fc.notna() & (fc != 0)
            situ = raw.notna() & (raw > 0)  # the 3-day/20-day range ratio exists (always positive): long side
            agree = active & situ & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    mm_name = "slope of 5-bar excess return on forecast, in-regime grid cases"
    mm_thr = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 100 independent cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": mm_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars (forecast not 0) are long bars where the 3-day "
                           "range over 20-day mean daily range is defined and positive, as the plan's situation "
                           "on its long side requires." if n_active > 0 else
                           "The forecast is never non-zero, while the plan's situation (a positive range ratio, long) "
                           "should give a positive forecast on its regime's bars."),
            "reading": "The situation is taken as the range ratio (recorded raw value, else recomputed from prices) "
                       "being defined and positive with a positive forecast; the regime is left to code.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = to_time(df["timestamp"])
            tr = df["regime_trend"].astype(str).str.lower().values
            ag = df["regime_agitation"].astype(str).str.lower().values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if tr[i] == "rising" and ag[i] == "agitated" and np.isfinite(fc[i]) and fc[i] > 0:
                    day = ts.iloc[i]
                    day = day.normalize() if pd.notna(day) else None
                    if day is None:
                        continue
                    coin_cases.append((day, float(fc[i]), r))
        if not coin_grid_rets:
            continue
        drift = float(np.mean(coin_grid_rets))
        for day, f, r in coin_cases:
            rows.append((coin, day, f, r - drift))

    n_cases = len(rows)
    cases = pd.DataFrame(rows, columns=["coin", "day", "x", "y"])
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": int(n_cases), "independent cases (days)": int(n_days)}

    slope = None
    tval = None
    if n_cases >= 3 and n_days >= 3 and cases["x"].std() > 0:
        x = cases["x"].values
        y = cases["y"].values
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        b = float(np.sum(xc * (y - y.mean())) / sxx)
        a = y.mean() - b * x.mean()
        e = y - a - b * x
        score = pd.Series(xc * e).groupby(cases["day"].values).sum().values
        G = len(score)
        var = float(np.sum(score ** 2)) / sxx ** 2 * (G / (G - 1.0))
        slope = b
        tval = b / np.sqrt(var) if var > 0 else None

    reading = ("Cases of the same day are summed through a day-clustered standard error of the OLS slope "
               "(per-day sums of x-deviation times residual, with a G/(G-1) correction), and the 100 minimum is "
               "read on the independent cases, i.e. the distinct days the cases fall on.")

    if n_days < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 100 independent in-regime cases (distinct days): %d." % n_days
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed on the cases."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 on at least 100 cases (confirm rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 on at least 100 cases (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": mm_name,
            "value": None if slope is None else float(slope),
            "statistic": None if tval is None else {"name": "slope t, cases of one day summed", "value": float(tval)},
            "threshold": mm_thr,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
