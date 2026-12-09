import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 14
    COMP = "smooth_rise"
    PERIOD = 28

    def _parse_comp(cell):
        if cell is None:
            return None
        if isinstance(cell, float) and np.isnan(cell):
            return None
        d = cell
        if isinstance(cell, str):
            try:
                d = json.loads(cell)
            except Exception:
                return None
        if not isinstance(d, dict):
            return None
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v) if v is not None else None
            except Exception:
                return None
        return None

    def _raw_recorded(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            vals = [_parse_comp(x) for x in df["debug_info.components"].tolist()]
            return np.array([np.nan if v is None else v for v in vals], dtype=float)
        return np.full(len(df), np.nan)

    def _raw_recomputed(close):
        n = len(close)
        out = np.full(n, np.nan)
        absd = np.abs(np.diff(close))
        for t in range(PERIOD, n):
            net = close[t] - close[t - PERIOD]
            path = absd[t - PERIOD:t].sum()
            if close[t - PERIOD] > 0 and path > 0:
                out[t] = (close[t] / close[t - PERIOD] - 1.0) * abs(net) / path
            elif close[t - PERIOD] > 0:
                out[t] = 0.0
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_recorded(df)
            rec = _raw_recomputed(close)
            raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            known = active & np.isfinite(raw)
            n_active += int(known.sum())
            n_agree += int((known & (raw > 0) & (fc > 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    threshold_txt = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"
    main_name = "slope of next 14-bar excess return on forecast, rising-regime grid bars"
    reading = ("Situation = raw 28-day efficiency-weighted return > 0 with a long forecast (raw value recomputed from "
               "closes only where unrecorded); the slope is OLS over all rising-regime grid cases with a valid "
               "14-bar return (forecast 0 included), its t uses a day-clustered standard error (per-case score "
               "(x - mean x) x residual summed per day, small-sample factor G/(G-1)); the coin's mean 14-bar return "
               "is taken on the 14-bar grid of all its windows in every regime; distinct days are those of the "
               "cases in the slope; the plan's case minimums are treated as minimum counts (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"grid cases with a positive forecast": None, "distinct days": None},
            "decided_by": ("Only %.1f%% of active bars have a positive 28-day efficiency-weighted return with a long "
                           "forecast, below the 90%% the plan's situation requires." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            trend = df["regime_trend"].astype(str).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if trend[i] == "rising" and np.isfinite(fc[i]):
                    coin_rows.append((coin, ts.iloc[i].normalize(), fc[i], r))
        if coin_rets:
            mu = float(np.mean(coin_rets))
            for (c, day, f, r) in coin_rows:
                rows.append((c, day, f, r - mu))

    n_cases = len(rows)
    n_pos = int(sum(1 for r in rows if r[2] > 0))
    days = sorted(set(r[1] for r in rows))
    n_days = len(days)
    counts = {"grid cases with a positive forecast": n_pos, "distinct days": n_days}

    slope = None
    tval = None
    if n_cases >= 3:
        x = np.array([r[2] for r in rows], dtype=float)
        y = np.array([r[3] for r in rows], dtype=float)
        dkey = np.array([str(r[1]) for r in rows])
        xm = x.mean()
        sxx = float(((x - xm) ** 2).sum())
        if sxx > 0:
            slope = float(((x - xm) * (y - y.mean())).sum() / sxx)
            a = y.mean() - slope * xm
            e = y - a - slope * x
            sc = pd.Series((x - xm) * e).groupby(dkey).sum().to_numpy()
            G = len(sc)
            var = float((sc ** 2).sum()) / sxx ** 2
            if G > 1:
                var *= G / (G - 1)
            if var > 0:
                tval = float(slope / np.sqrt(var))

    stat = {"name": "slope t, day-clustered", "value": tval} if tval is not None else None
    main = {"name": main_name, "value": slope, "statistic": stat, "threshold": threshold_txt}
    sc_out = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n_pos < 100 or n_days < 60:
        missing = []
        if n_pos < 100:
            missing.append("%d grid cases with a positive forecast (< 100)" % n_pos)
        if n_days < 60:
            missing.append("%d distinct days (< 60)" % n_days)
        status = "not observable"
        decided = "The plan's minimum counts are not reached: " + " and ".join(missing) + "."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in the forecast or residuals)."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 (confirm rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": sc_out,
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
