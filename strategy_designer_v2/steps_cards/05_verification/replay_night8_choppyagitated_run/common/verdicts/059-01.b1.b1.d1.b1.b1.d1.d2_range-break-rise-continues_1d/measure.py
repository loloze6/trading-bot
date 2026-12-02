import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 14
    COMP = "scaled_rise_near_high"
    RET_PERIOD = 7

    def to_ts(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            unit = "ms" if np.nanmax(np.abs(v.values)) > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def parse_comp(x):
        if x is None:
            return None
        if isinstance(x, float) and np.isnan(x):
            return None
        if isinstance(x, str):
            try:
                x = json.loads(x)
            except Exception:
                return None
        return x if isinstance(x, dict) else None

    def raw_values(df):
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").values
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, x in enumerate(df["debug_info.components"].values):
                d = parse_comp(x)
                if not d:
                    continue
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    v = c.get("last_history_value")
                    try:
                        out[i] = float(v) if v is not None else np.nan
                    except Exception:
                        pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            raw = raw_values(df)
            ret7 = np.full(len(df), np.nan)
            if len(df) > RET_PERIOD:
                ret7[RET_PERIOD:] = close[RET_PERIOD:] / close[:-RET_PERIOD] - 1.0
            for i in range(len(df)):
                if f[i] == 0:
                    continue
                n_active += 1
                if not np.isnan(raw[i]):
                    sit = raw[i] > 0
                elif not np.isnan(ret7[i]):
                    sit = ret7[i] > 0
                else:
                    sit = False
                if sit and f[i] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    reading = ("The situation is a bar whose raw component value (7-day return over the 30-day mean absolute 7-day "
               "return, times the always-positive proximity weight 1/(1+D)) is above 0, so 'near the high' is the "
               "continuous weight rather than a cut-off, falling back to a positive 7-day return from closes when the "
               "raw value is not recorded, and the side is long; the criterion sample is the grid bars with forecast > 0 "
               "and a 14-bar return inside the window (no extra regime filter, as the plan states none), the drift is "
               "the coin's mean non-overlapping 14-bar grid return over all its windows, and the t pools cases by UTC "
               "day (per-day sums of weighted deviations, with a G/(G-1) correction).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars after a positive scaled "
                           "7-day rise near the 30-day high, as the plan's Fidelity situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    drift = {}
    cases = []  # (coin, day, forecast, ret)
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = to_ts(df["timestamp"])
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                r = close[p + H] / close[p] - 1.0
                if not np.isfinite(r):
                    continue
                all_rets.append(r)
                if np.isfinite(f[p]) and f[p] > 0:
                    day = ts.iloc[p]
                    day = day.strftime("%Y-%m-%d") if pd.notna(day) else f"{coin}-{w}-{p}"
                    coin_cases.append((coin, day, float(f[p]), float(r)))
        if all_rets:
            drift[coin] = float(np.mean(all_rets))
            cases.extend(coin_cases)

    n_cases = len(cases)
    days = sorted(set(c[1] for c in cases))
    n_days = len(days)

    wmean = None
    tval = None
    slope = None
    if n_cases > 0:
        fw = np.array([c[2] for c in cases])
        ex = np.array([c[3] - drift[c[0]] for c in cases])
        dayarr = np.array([c[1] for c in cases])
        sw = fw.sum()
        wmean = float((fw * ex).sum() / sw)
        if n_days >= 2:
            dev = fw * (ex - wmean)
            per_day = pd.Series(dev).groupby(dayarr).sum().values
            var = (per_day ** 2).sum() / sw ** 2 * n_days / (n_days - 1)
            se = np.sqrt(var)
            if se > 0:
                tval = float(wmean / se)
        if n_cases >= 3 and np.unique(fw).size >= 2:
            slope = float(stats.linregress(fw, ex).slope)

    slope_ok = (slope is not None) and (slope > 0)
    counts = {"grid bars with forecast > 0": int(n_cases), "distinct days": int(n_days)}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided_by = (f"The plan's minimum is not reached: {n_cases} grid bars with forecast > 0 (minimum 30) on "
                      f"{n_days} distinct days (minimum 20).")
    elif wmean is not None and tval is not None and wmean > 0 and tval >= 2 and slope_ok:
        status = "confirmed"
        decided_by = ("Confirm rule met: the forecast-weighted mean excess 14-bar return is above 0 with t >= 2, "
                      "and the slope of excess return on forecast is above 0.")
    elif wmean is not None and tval is not None and wmean < 0 and tval <= -2:
        status = "rejected"
        decided_by = "Reject rule met: the forecast-weighted mean excess 14-bar return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        if wmean is not None and tval is not None and wmean > 0 and tval >= 2 and not slope_ok:
            decided_by = ("Inconclusive rule: the mean meets the confirm rule but the slope of excess return on "
                          "forecast is not above 0.")
        else:
            decided_by = "Inconclusive rule: the t of the forecast-weighted mean excess return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": "forecast-weighted mean excess 14-bar return on grid bars with forecast > 0",
            "value": wmean,
            "statistic": None if tval is None else {"name": "t of the weighted mean, cases pooled by day",
                                                    "value": tval},
            "threshold": "confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2",
        },
        "supporting_check": {
            "name": "OLS slope of excess 14-bar return on forecast > 0",
            "value": slope,
            "passed": None if slope is None else bool(slope > 0),
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
