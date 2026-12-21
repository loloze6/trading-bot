import json
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "crowd_fall"
HORIZON = 2
BAND = 2.0
MIN_DAYS = 30


def _to_time(s):
    if pd.api.types.is_numeric_dtype(s):
        v = pd.to_numeric(s, errors="coerce")
        med = np.nanmedian(v.values) if len(v) else 0
        unit = "ms" if med > 1e11 else "s"
        return pd.to_datetime(v, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True, errors="coerce")


def _parse_comp(x):
    if isinstance(x, dict):
        return x
    if isinstance(x, str) and x.strip():
        try:
            return json.loads(x)
        except Exception:
            try:
                return json.loads(x.replace("'", '"').replace("None", "null")
                                  .replace("nan", "NaN"))
            except Exception:
                return None
    return None


def _raw_component(df):
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    if "debug_info.components" in df.columns:
        vals = []
        for x in df["debug_info.components"].values:
            d = _parse_comp(x)
            v = np.nan
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, dict) and c.get("last_history_value") is not None:
                    try:
                        v = float(c.get("last_history_value"))
                    except Exception:
                        v = np.nan
            vals.append(v)
        return pd.Series(vals, index=df.index, dtype=float)
    return pd.Series(np.nan, index=df.index, dtype=float)


def _recomputed_situation(df):
    close = pd.to_numeric(df["close"], errors="coerce")
    ret = close / close.shift(1) - 1
    count = pd.to_numeric(df["trade_count"], errors="coerce") if "trade_count" in df.columns \
        else pd.Series(np.nan, index=df.index)
    vol = pd.to_numeric(df["volume"], errors="coerce")
    size = vol / count.replace(0, np.nan)
    count_norm = count.shift(1).rolling(30, min_periods=30).mean()
    size_norm = size.shift(1).rolling(30, min_periods=30).mean()
    sit = (ret < 0) & (count > count_norm) & (size < size_norm)
    return sit.fillna(False)


def _bets(fc):
    """Long bets: rise of the forecast of >= BAND from its lowest level on the long side since the last bet."""
    out = np.zeros(len(fc), dtype=bool)
    low = 0.0
    for i, f in enumerate(fc):
        if not np.isfinite(f) or f <= 0:
            low = 0.0
            continue
        if f - low >= BAND:
            out[i] = True
            low = f
        else:
            low = min(low, f)
    return out


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_component(df)
            rec = _recomputed_situation(df)
            sit = np.where(raw.notna().values, (raw > 0).values, rec.values)
            active = fc.values != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc.values > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean unusual 2-bar move over long bets on agitated bars (before costs)"
    threshold = "confirm: mean > 0 with day-pooled t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading = ("A case is the first long bet (forecast rise >= 2 points from its lowest long level since the "
               "last bet, from 0 after flat) in each 2-bar grid cell (positions 0,2,4,... of each window) on a bar "
               "whose regime_agitation is 'agitated', its return taken from that bar's close over 2 bars within the "
               "window; the drift is the coin's mean 2-bar return on the same grid over all its windows; the "
               "'forecast size' of the slope is the forecast at the signal bar; the day-pooled t uses the clustered "
               "standard error with a G/(G-1) correction (the ordinary t when each day has one case).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "distinct case days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of the plan's "
                           "situation (a one-day fall with trade count above and average trade size below their "
                           "30-day norms)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_u, case_f, case_day = [], [], []
    for coin, wins in bars.items():
        # coin's normal 2-bar drift over all its windows (non-overlapping grid)
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(close)
            for p in range(0, n - HORIZON, HORIZON):
                r = close[p + HORIZON] / close[p] - 1
                if np.isfinite(r):
                    grid_rets.append(r)
            prepared.append(df)
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))

        for df in prepared:
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ag = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns \
                else np.array([""] * len(df))
            ts = _to_time(df["timestamp"])
            bets = _bets(fc)
            n = len(df)
            for start in range(0, n, HORIZON):
                for i in range(start, min(start + HORIZON, n)):
                    if bets[i] and ag[i] == "agitated":
                        if i + HORIZON < n:
                            r = close[i + HORIZON] / close[i] - 1
                            if np.isfinite(r) and np.isfinite(fc[i]):
                                case_u.append(r - drift)  # long side: sign +1
                                case_f.append(float(fc[i]))
                                t = ts.iloc[i]
                                case_day.append(str(t.date()) if pd.notna(t) else f"nat_{coin}_{i}")
                        break  # one case per grid cell

    u = np.array(case_u, dtype=float)
    f = np.array(case_f, dtype=float)
    n_cases = int(len(u))
    n_days = int(len(set(case_day)))
    counts = {"distinct case days": n_days, "cases": n_cases, "active bars": n_active}

    mean_u = float(np.mean(u)) if n_cases > 0 else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        e = u - u.mean()
        sums = pd.Series(e).groupby(pd.Series(case_day)).sum().values
        G = len(sums)
        var = (G / (G - 1)) * float(np.sum(sums ** 2)) / (n_cases ** 2)
        if var > 0:
            t_val = float(u.mean() / np.sqrt(var))

    slope = None
    if n_cases >= 2 and np.unique(f).size >= 2:
        slope = float(stats.linregress(f, u).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    main = {"name": main_name, "value": mean_u,
            "statistic": {"name": "t of the mean, cases of one day pooled", "value": t_val} if t_val is not None else None,
            "threshold": threshold}
    support = {"name": "OLS slope of unusual move on forecast size", "value": slope, "passed": slope_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than {MIN_DAYS} distinct case days over all coins and windows ({n_days})."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move cannot be computed, so it meets neither the confirm nor the reject rule."
    elif mean_u > 0 and t_val >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The mean unusual move is above 0 with t >= 2 and the supporting slope is above 0."
        else:
            status = "inconclusive"
            decided = "A t of 2 or more whose slope on the forecast size is not positive is inconclusive."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
