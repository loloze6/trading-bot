import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "scaled_fall"
    H = 2

    def _parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                return json.loads(x)
            except Exception:
                try:
                    return ast.literal_eval(x)
                except Exception:
                    return None
        return None

    def raw_values(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, x in enumerate(df["debug_info.components"].tolist()):
                d = _parse(x)
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        v = c.get("last_history_value")
                        try:
                            out[i] = float(v)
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
            df = df.sort_values("timestamp").reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = raw_values(df)
            ret1 = np.full(len(df), np.nan)
            if len(df) > 1:
                ret1[1:] = close[1:] / close[:-1] - 1.0
            for i in range(len(df)):
                if f[i] == 0:
                    continue
                n_active += 1
                if np.isfinite(raw[i]):
                    sit = raw[i] > 0
                else:
                    sit = np.isfinite(ret1[i]) and ret1[i] < 0
                if sit and f[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "forecast-weighted mean unusual 2-bar move after the cases"
    threshold = "confirm: > 0 with t >= 2 and Spearman > 0; reject: < 0 with t <= -2"
    reading = ("Cases are bars at positions 0, 2, 4, ... of each window with forecast > 0, regime_trend 'choppy' and "
               "regime_agitation 'agitated' and a close 2 bars later in the same window; the normal drift is the coin's "
               "mean 2-bar return on that grid over all its windows; t is the weighted mean over a day-clustered standard "
               "error (weighted deviations summed per day, small-sample factor D/(D-1)); the minimum is read as at least "
               "50 cases and at least 30 distinct days, either one missing making the result not observable; the situation "
               "is a raw scaled_fall value > 0 (price fall when the raw value is not recorded), on the long side.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are falling days with a long forecast, "
                           "as the Fidelity's situation (a fall in 20-day std units, long) requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # drift per coin: mean of non-overlapping 2-bar returns over all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(df) - H, H):
                r = close[i + H] / close[i] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    fs, ms, days = [], [], []
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df) - H, H):
                if not (np.isfinite(f[i]) and f[i] > 0):
                    continue
                if tr[i] != "choppy" or ag[i] != "agitated":
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                fs.append(float(f[i]))
                ms.append(float(r - drift[coin]))
                days.append(ts.iloc[i].floor("D"))

    n_cases = len(fs)
    n_days = len(set(days))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    sit = {"agreement": agreement, "passed": True}

    if n_cases < 50 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "Spearman(forecast, unusual 2-bar move) > 0", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 50 cases over 30 distinct days is not reached.",
            "reading": reading,
        }

    f = np.array(fs)
    m = np.array(ms)
    sw = f.sum()
    wmean = float((f * m).sum() / sw)
    dev = pd.Series(f * (m - wmean)).groupby(pd.Series(days)).sum().to_numpy()
    D = len(dev)
    var = (dev ** 2).sum() * (D / (D - 1.0)) if D > 1 else np.nan
    se = np.sqrt(var) / sw if np.isfinite(var) else np.nan
    t = float(wmean / se) if (np.isfinite(se) and se > 0) else float("nan")

    rho = stats.spearmanr(f, m).correlation
    rho = float(rho) if rho is not None and np.isfinite(rho) else None
    sup_pass = bool(rho is not None and rho > 0)

    if np.isfinite(t) and wmean > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The forecast-weighted mean unusual move is above 0 with t >= 2 and the Spearman correlation is above 0."
    elif np.isfinite(t) and wmean < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean unusual move is below 0 with t <= -2."
    elif np.isfinite(t) and wmean > 0 and t >= 2:
        status = "inconclusive"
        decided = "The weighted mean is above 0 with t >= 2 but the Spearman correlation is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or is undefined), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {
            "name": main_name,
            "value": wmean,
            "statistic": {"name": "t of the weighted mean, cases of one day summed",
                          "value": t if np.isfinite(t) else None},
            "threshold": threshold,
        },
        "supporting_check": {"name": "Spearman(forecast, unusual 2-bar move) > 0", "value": rho, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
