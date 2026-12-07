import json
import math

import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    PERIOD = 90
    COMP = "margin"
    MIN_CASES = 30
    MIN_DAYS = 30

    def _parse_components(val):
        if val is None:
            return None
        if isinstance(val, float) and math.isnan(val):
            return None
        if isinstance(val, dict):
            return val
        if isinstance(val, str):
            s = val.strip()
            if not s:
                return None
            try:
                return json.loads(s)
            except Exception:
                try:
                    return json.loads(s.replace("'", '"').replace("None", "null")
                                      .replace("nan", "NaN").replace("True", "true")
                                      .replace("False", "false"))
                except Exception:
                    return None
        return None

    def _raw_margin(df):
        """Raw margin (last_history_value) per bar, NaN where not recorded."""
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].tolist()):
                d = _parse_components(v)
                if not isinstance(d, dict):
                    continue
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        x = float(x)
                        if not math.isnan(x):
                            out[i] = x
                    except Exception:
                        pass
        return out

    def _recomputed_margin(close):
        prior_high = close.shift(1).rolling(PERIOD, min_periods=PERIOD).max()
        return (close / prior_high - 1.0).to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _raw_margin(df)
            rec = _recomputed_margin(close)
            margin = np.where(np.isnan(raw), rec, raw)
            active = fc != 0
            situ = (~np.isnan(margin)) & (margin > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())
            prepared[coin][w] = (df, close.to_numpy(dtype=float), fc)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess 10-bar return of the bets over the coin's mean 10-bar return"
    threshold = "confirm t >= 2 (cases of one day together) with upper-minus-lower forecast half > 0; reject t <= -2"
    reading = ("A case is the first bet (a rise of the long forecast of at least 2 points from its lowest level since "
               "the last bet, from 0 after a flat) in each non-overlapping 10-bar grid cell of a window, with its "
               "10-bar return taken inside the window; the coin's mean is over its grid bars 0,10,20,... of all "
               "windows; the day t clusters case deviations summed per UTC day; the median split puts forecasts "
               "above the median in the upper half and the rest in the lower half; the situation is a recorded "
               "(or, if missing, recomputed) margin above 0 with a positive forecast.")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the active bars are bars whose close is above the prior 90-day "
                           "highest close with a long forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, ret, forecast)
    drift = {}
    for coin, wins in prepared.items():
        grid_rets = []
        for w, (df, close, fc) in wins.items():
            n = len(close)
            for p in range(0, n - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

        for w, (df, close, fc) in wins.items():
            n = len(close)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND:
                    bet[i] = True
                    ref = f
                else:
                    ref = min(ref, f)
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                i = start + int(idx[0])
                if i + H >= n:
                    continue
                a, b = close[i], close[i + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0) or not np.isfinite(drift[coin]):
                    continue
                day = ts.iloc[i]
                if pd.isna(day):
                    continue
                cases.append((coin, day.floor("D").strftime("%Y-%m-%d"),
                              (b / a - 1.0) - drift[coin], float(fc[i])))

    n_cases = len(cases)
    days = sorted(set(c[1] for c in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": passed}

    mean_val = None
    t_val = None
    diff = None
    if n_cases > 0:
        x = np.array([c[2] for c in cases], dtype=float)
        mean_val = float(x.mean())
        if n_days >= 2:
            e = x - mean_val
            sums = {}
            for c, ei in zip(cases, e):
                sums[c[1]] = sums.get(c[1], 0.0) + ei
            S = np.array(list(sums.values()))
            var = (n_days / (n_days - 1.0)) * float(np.sum(S ** 2)) / (n_cases ** 2)
            se = math.sqrt(var)
            t_val = float(mean_val / se) if se > 0 else None
        f = np.array([c[3] for c in cases], dtype=float)
        med = float(np.median(f))
        up = x[f > med]
        lo = x[f <= med]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())

    supp = {"name": "upper-half minus lower-half mean excess return (median forecast split)",
            "value": diff, "passed": (bool(diff > 0) if diff is not None else False)}
    main = {"name": main_name,
            "value": mean_val,
            "statistic": ({"name": "t of the mean, cases of one day taken together", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The plan's minimum of 30 cases and 30 distinct days is not reached "
                   "(%d cases, %d days)." % (n_cases, n_days))
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither confirm nor reject is met."
    elif t_val >= 2 and diff is not None and diff > 0:
        status = "confirmed"
        decided = "The mean excess 10-bar return has t >= 2 and the upper-minus-lower forecast half is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The mean excess 10-bar return has t <= -2."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the upper-half minus lower-half difference is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess 10-bar return lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
