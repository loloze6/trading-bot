import json
import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "low_close_width"
FLAT_COL = "debug_info.components.%s.last_history_value" % COMP_ID


def _raw_component(df):
    """Raw value of the config's component, from the record (NaN where not recorded)."""
    if FLAT_COL in df.columns:
        return pd.to_numeric(df[FLAT_COL], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, v in enumerate(df["debug_info.components"].to_numpy()):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(COMP_ID)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                lv = c.get("last_history_value")
                try:
                    out[i] = float(lv)
                except (TypeError, ValueError):
                    pass
    return out


def measure(bars):
    # ---------------- gather per-window data ----------------
    frames = []   # (coin, window, df)
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            frames.append((coin, w, df))

    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, w, df in frames:
        f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
        hi = pd.to_numeric(df["high"], errors="coerce").to_numpy(dtype=float)
        lo = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
        cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        raw = _raw_component(df)
        price_below = cl < (hi + lo) / 2.0
        below = np.where(np.isfinite(raw), raw < 0, price_below)
        active = np.isfinite(f) & (f != 0)
        n_active += int(active.sum())
        n_agree += int((active & below & (f > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "forecast-weighted mean next-day excess return over cases (forecast rise >= 2 on long side)"
    thr = "confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2; min 200 cases on 100 distinct days"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars closing below the "
                           "middle of their range (the plan's situation); %d of %d active bars agree."
                           % (n_agree, n_active)),
            "reading": "none",
        }

    # ---------------- coin mean daily return over all windows ----------------
    coin_rets = {}
    for coin, w, df in frames:
        cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        r = cl[1:] / cl[:-1] - 1.0
        coin_rets.setdefault(coin, []).append(r[np.isfinite(r)])
    coin_mean = {c: (float(np.mean(np.concatenate(v))) if sum(len(x) for x in v) > 0 else np.nan)
                 for c, v in coin_rets.items()}

    # ---------------- cases and forecast>0 bars ----------------
    case_f, case_x, case_day = [], [], []
    pos_f, pos_x = [], []
    for coin, w, df in frames:
        f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
        cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        ts = pd.to_datetime(df["timestamp"], utc=True)
        days = ts.dt.floor("D").astype("int64").to_numpy()
        n = len(df)
        nxt = np.full(n, np.nan)
        if n > 1:
            nxt[:-1] = cl[1:] / cl[:-1] - 1.0
        excess = nxt - coin_mean[coin]

        low = 0.0
        for i in range(n):
            fi = f[i]
            if not np.isfinite(fi) or fi <= 0:
                low = 0.0
                continue
            is_case = (fi - low) >= 2.0
            if is_case:
                low = fi
            else:
                low = min(low, fi)
            if np.isfinite(excess[i]):
                pos_f.append(fi)
                pos_x.append(excess[i])
                if is_case:
                    case_f.append(fi)
                    case_x.append(excess[i])
                    case_day.append(days[i])

    case_f = np.asarray(case_f, dtype=float)
    case_x = np.asarray(case_x, dtype=float)
    case_day = np.asarray(case_day)
    n_cases = int(len(case_f))
    n_days = int(len(np.unique(case_day))) if n_cases else 0

    # main measure: forecast-weighted mean, t with day-clustered SE
    mean_w, t_val = None, None
    if n_cases > 0 and case_f.sum() > 0:
        W = case_f.sum()
        mean_w = float(np.sum(case_f * case_x) / W)
        if n_days > 1:
            contrib = case_f * (case_x - mean_w) / W
            s = pd.Series(contrib).groupby(case_day).sum().to_numpy()
            D = len(s)
            se = float(np.sqrt(np.sum(s ** 2) * D / (D - 1)))
            if se > 0:
                t_val = float(mean_w / se)

    # supporting check: OLS slope over forecast>0 bars
    slope = None
    pos_f = np.asarray(pos_f, dtype=float)
    pos_x = np.asarray(pos_x, dtype=float)
    if len(pos_f) >= 2 and np.ptp(pos_f) > 0:
        slope = float(stats.linregress(pos_f, pos_x).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"cases": n_cases, "distinct days": n_days}
    reading = ("Cases are forecast rises of >= 2 points from the lowest positive forecast since the last bet "
               "(reset to 0 when flat), every bar being a 1-bar grid cell; the coin mean is the mean of all its "
               "1-bar returns across windows; the weighted mean's t uses weighted deviations summed per UTC day "
               "(cluster SE with D/(D-1)); the slope uses all bars with forecast > 0 and a next-day return.")

    # ---------------- decision ----------------
    if n_cases < 200 or n_days < 100:
        status = "not observable"
        decided_by = ("Minimum counts not reached: %d cases (need 200) on %d distinct days (need 100)."
                      % (n_cases, n_days))
    elif mean_w is None or t_val is None:
        status = "inconclusive"
        decided_by = "The t of the main mean could not be computed, so neither confirm nor reject is met."
    elif mean_w > 0 and t_val >= 2 and slope_pass:
        status = "confirmed"
        decided_by = "The main mean is above 0 with t >= 2 and the supporting slope is positive."
    elif mean_w < 0 and t_val <= -2:
        status = "rejected"
        decided_by = "The main mean is below 0 with t <= -2."
    elif t_val >= 2:
        status = "inconclusive"
        decided_by = "t >= 2 but the supporting slope is at or below 0 (or not computable): inconclusive."
    else:
        status = "inconclusive"
        decided_by = "The t lies between -2 and 2 (or its sign disagrees with the mean): inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_w,
            "statistic": None if t_val is None else {"name": "t of weighted mean, cases summed per day", "value": t_val},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "OLS slope of next-day excess return on forecast, forecast > 0",
            "value": slope,
            "passed": slope_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
