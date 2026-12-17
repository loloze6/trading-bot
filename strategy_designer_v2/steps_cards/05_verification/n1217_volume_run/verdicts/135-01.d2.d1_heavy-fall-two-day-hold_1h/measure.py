import numpy as np
import pandas as pd


def measure(bars):
    H = 48
    BAND = 2.0
    RAW = "debug_info.components.heavy_fall.last_history_value"

    def _num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        return np.full(len(df), np.nan)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = _num(df, "forecast")
            raw = _num(df, RAW)
            close = _num(df, "close")
            # fallback: 24-bar return from closes inside the window
            r24 = np.full(len(df), np.nan)
            if len(df) > 24:
                r24[24:] = close[24:] / close[:-24] - 1.0
            fall = np.where(np.isfinite(raw), raw < 0,
                            np.where(np.isfinite(r24), r24 < 0, False))
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & fall & (f > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed_check = True if n_active == 0 else (agreement >= 0.90)

    main_name = "mean unusual 48-bar move of long bets (return minus normal 48-bar drift)"
    threshold = "confirm: mean > 0 with t >= 2 over >= 30 case-days and supporting check passes; reject: mean < 0 with t <= -2 over >= 30 case-days"
    reading = ("Situation = raw component below 0 (last 24h down; 24-bar close return when the raw value is missing) on the long side; "
               "cases are the bets of the recorded forecast (rise >= 2 from its lowest positive level since the last bet, from 0 after a flat), "
               "first bet per 48-bar grid cell of each window, without any extra regime filter; normal drift = mean of non-overlapping 48-bar returns "
               "(positions 0, 48, ...) of all the coin's windows; day-clustered t with D/(D-1) correction; supporting check compares cases strictly above "
               "vs strictly below the median signal-bar forecast.")

    if not passed_check:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"case-days": None},
            "decided_by": ("Only %.1f%% of the bars with a non-zero forecast are long bars where the last 24 hours are down, "
                           "below the 90%% the plan's situation requires." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_ret, case_coin, case_day, case_fc = [], [], [], []
    drift_samples = {}
    for coin, wins in bars.items():
        drift_samples.setdefault(coin, [])
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            n = len(df)
            close = _num(df, "close")
            f = _num(df, "forecast")
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            # normal drift samples
            for p in range(0, n - H, H):
                c0, c1 = close[p], close[p + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    drift_samples[coin].append(c1 / c0 - 1.0)
            # bets
            base = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                fi = f[i]
                if not np.isfinite(fi) or fi <= 0:
                    base = 0.0
                    continue
                if fi - base >= BAND:
                    bet[i] = True
                    base = fi
                else:
                    base = min(base, fi)
            seen = set()
            for i in np.flatnonzero(bet):
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                if pd.isna(ts.iloc[i]):
                    continue
                case_ret.append(c1 / c0 - 1.0)
                case_coin.append(coin)
                case_day.append(ts.iloc[i].strftime("%Y-%m-%d"))
                case_fc.append(float(f[i]))

    drift = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in drift_samples.items()}
    x = np.array([r - drift.get(c, np.nan) for r, c in zip(case_ret, case_coin)], dtype=float)
    fc = np.array(case_fc, dtype=float)
    days = np.array(case_day, dtype=object)
    ok = np.isfinite(x)
    x, fc, days = x[ok], fc[ok], days[ok]

    n_cases = int(len(x))
    uniq_days = sorted(set(days.tolist()))
    D = len(uniq_days)

    mean = float(np.mean(x)) if n_cases else None
    t = None
    if n_cases and D >= 2:
        dev = x - mean
        s = pd.Series(dev).groupby(days).sum().to_numpy()
        var = (D / (D - 1.0)) * np.sum(s ** 2) / (n_cases ** 2)
        if var > 0:
            t = float(mean / np.sqrt(var))

    sup_val, sup_pass = None, None
    if n_cases:
        med = float(np.median(fc))
        up, lo = x[fc > med], x[fc < med]
        if len(up) and len(lo):
            sup_val = float(np.mean(up) - np.mean(lo))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"case-days": int(D), "cases": n_cases}

    if D < 30:
        status = "not observable"
        decided = "Fewer than 30 case-days (%d), the plan's minimum, so the data could not show the idea." % D
    elif t is not None and mean > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean unusual move positive with t >= 2 over at least 30 case-days and the upper-minus-lower forecast check above 0."
        else:
            status = "inconclusive"
            decided = "A confirming t (>= 2) whose supporting check fails is inconclusive."
    elif t is not None and mean < 0 and t <= -2:
        status = "rejected"
        decided = "Mean unusual move negative with t <= -2 over at least 30 case-days: the falls keep falling against drift."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": ({"name": "t of the mean, cases of one day together", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean unusual move, forecast above median minus below median",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
