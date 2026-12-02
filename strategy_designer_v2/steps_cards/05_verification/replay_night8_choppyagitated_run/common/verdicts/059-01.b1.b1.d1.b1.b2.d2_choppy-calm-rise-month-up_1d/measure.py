import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    import json
    import ast

    H = 7
    COMP = "scaled_week"

    def _get_raw(df):
        """Raw value of the strategy component (last_history_value); NaN where not recorded."""
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].tolist()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    try:
                        d = ast.literal_eval(d)
                    except Exception:
                        d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = []  # per coin/window prepared data
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            raw = _get_raw(df)
            regime = df["regime"].astype(str).to_numpy() if "regime" in df.columns else np.array([""] * n)

            # 7-day rise: raw scaled value > 0; where not recorded, sign of the 7-bar return from prices
            week_up = np.full(n, np.nan)
            for i in range(n):
                if np.isfinite(raw[i]):
                    week_up[i] = 1.0 if raw[i] > 0 else 0.0
                elif i >= 7 and np.isfinite(close[i]) and np.isfinite(close[i - 7]) and close[i - 7] > 0:
                    week_up[i] = 1.0 if close[i] / close[i - 7] - 1 > 0 else 0.0
            # 30-day return above 0: from prices inside the window; before 30 recorded bars, the detector's decision
            month_up = np.full(n, np.nan)
            for i in range(n):
                if i >= 30 and np.isfinite(close[i]) and np.isfinite(close[i - 30]) and close[i - 30] > 0:
                    month_up[i] = 1.0 if close[i] / close[i - 30] - 1 > 0 else 0.0
                else:
                    month_up[i] = 1.0 if regime[i] == "trending" else 0.0

            situation = (week_up == 1.0) & (month_up == 1.0)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            ts = pd.to_datetime(df["timestamp"], utc=True)
            frames.append((coin, w, close, fc, ts))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "forecast-weighted mean excess 7-bar forward return (forecast > 0 cases)"
    thr = "above 0 with t >= 2 to confirm; below 0 with t <= -2 to reject (t with cases of one day taken together)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of active bars are long bars with a 7-day rise and a 30-day return "
                           "above 0, below the 90 % required: the config does not do what the Fidelity says."),
            "reading": "The situation is a positive raw scaled 7-day return (or 7-bar price return where unrecorded) with a positive 30-bar return from prices (the detector's 'trending' decision on the first 30 bars of a window), on the long side.",
        }

    # ---------- 2. criterion ----------
    # coin mean 7-bar return over all windows, on the non-overlapping grid
    grid_rets = {}
    cases = []
    for coin, w, close, fc, ts in frames:
        n = len(close)
        for i in range(0, n, H):
            if i + H >= n:
                break
            c0, c1 = close[i], close[i + H]
            if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                continue
            r = c1 / c0 - 1
            grid_rets.setdefault(coin, []).append(r)
            if np.isfinite(fc[i]) and fc[i] > 0:
                cases.append((coin, ts.iloc[i].floor("D"), float(fc[i]), r))

    coin_mean = {c: float(np.mean(v)) for c, v in grid_rets.items() if len(v) > 0}
    if cases:
        cdf = pd.DataFrame(cases, columns=["coin", "day", "f", "r"])
        cdf["ex"] = cdf["r"] - cdf["coin"].map(coin_mean)
        cdf = cdf.dropna(subset=["ex", "f"])
    else:
        cdf = pd.DataFrame(columns=["coin", "day", "f", "r", "ex"])

    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    m = None
    t = None
    if n_cases > 0:
        f = cdf["f"].to_numpy(float)
        ex = cdf["ex"].to_numpy(float)
        sw = f.sum()
        m = float((f * ex).sum() / sw)
        u = f * (ex - m) / sw
        per_day = pd.Series(u).groupby(cdf["day"].to_numpy()).sum().to_numpy()
        D = len(per_day)
        if D > 1:
            var = (per_day ** 2).sum() * D / (D - 1)
            se = np.sqrt(var)
            t = float(m / se) if se > 0 else None

    # supporting check: top third minus bottom third by forecast
    sup_val = None
    sup_t = None
    sup_pass = None
    if n_cases >= 3:
        s = cdf.sort_values("f", kind="mergesort").reset_index(drop=True)
        k = n_cases // 3
        bottom = s["ex"].iloc[:k].to_numpy(float)
        top = s["ex"].iloc[n_cases - k:].to_numpy(float)
        sup_val = float(top.mean() - bottom.mean())
        if k >= 2:
            tt = stats.ttest_ind(top, bottom, equal_var=False).statistic
            sup_t = float(tt) if np.isfinite(tt) else None
        sup_pass = bool(sup_val > 0)

    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = f"Fewer than 30 cases or 30 distinct days ({n_cases} cases on {n_days} days): the plan's minimum counts are not reached."
    elif m is not None and t is not None and m > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The forecast-weighted mean excess return is above 0 with t >= 2 over at least 30 cases on 30 days, and top-third minus bottom-third is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming main measure with a top-minus-bottom difference at or below 0 is inconclusive."
    elif m is not None and t is not None and m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return is below 0 with t <= -2 over at least 30 cases on 30 distinct days."
    else:
        status = "inconclusive"
        decided = "The t of the forecast-weighted mean excess return lies between -2 and +2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": m,
            "statistic": None if t is None else {"name": "t, cases of one day taken together", "value": t},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean excess return top third minus bottom third by forecast (Welch t "
                    + ("n/a" if sup_t is None else f"{sup_t:.3f}") + ")",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Thirds are floor(n/3) cases at each end after a stable sort by forecast; the coin's mean 7-bar return "
                    "is over all grid bars of all its windows; the day-clustered t uses a D/(D-1) correction; the situation "
                    "is a positive raw scaled week (7-bar price return where unrecorded) and a positive 30-bar price return "
                    "(the detector's 'trending' decision on a window's first 30 bars), long side."),
    }
