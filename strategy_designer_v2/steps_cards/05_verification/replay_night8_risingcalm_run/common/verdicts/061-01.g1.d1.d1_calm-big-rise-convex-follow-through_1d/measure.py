import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_CASES = 30
    LHV = "debug_info.components.big_day.last_history_value"

    def fnum(x):
        if x is None:
            return None
        try:
            x = float(x)
        except Exception:
            return None
        return x if np.isfinite(x) else None

    # ---------- 1. Situation check: raw vsr >= 1.0, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            # fallback recomputation of the raw component from prices (inside the window only)
            r = close / close.shift(1) - 1.0
            sd = r.rolling(30, min_periods=30).std()
            vsr_re = r / sd.replace(0, np.nan)
            if LHV in df.columns:
                raw = pd.to_numeric(df[LHV], errors="coerce")
                raw = raw.where(raw.notna(), vsr_re)
            else:
                raw = vsr_re
            active = fc != 0
            n_active += int(active.sum())
            agree = active & (fc > 0) & (raw >= 1.0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": fnum(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars where the day's "
                           "30-day-std-scaled return is at least 1.0, the plan's situation."),
            "reading": "none",
        }

    # ---------- 2. Cases ----------
    case_ret, case_fc, case_coin, case_day = [], [], [], []
    coin_drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            # coin's 5-day returns on the window's grid
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            # long bets: rise of the forecast of at least the band from its lowest level since last bet
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                low = min(low, f)
                if f - low >= BAND:
                    bet[i] = True
                    low = f
            # once per grid cell: the first bet bar of the cell
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                coin_cases.append((close[t + H] / close[t] - 1.0, float(fc[t]),
                                   ts.iloc[t].strftime("%Y-%m-%d")))
        drift = float(np.mean(grid_rets)) if grid_rets else np.nan
        coin_drift[coin] = drift
        for ret, f, d in coin_cases:
            if np.isfinite(drift):
                case_ret.append(ret - drift)
                case_fc.append(f)
                case_coin.append(coin)
                case_day.append(d)

    x = np.array(case_ret, dtype=float)
    f = np.array(case_fc, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(case_day)))

    mean = float(np.mean(x)) if n_cases > 0 else None
    t_stat = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(x - x.mean()).groupby(pd.Series(case_day)).sum().values
        G = len(dev)
        var_mean = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
        if var_mean > 0:
            t_stat = float(x.mean() / np.sqrt(var_mean))

    slope = None
    if n_cases > 1 and np.ptp(f) > 0:
        slope = float(np.polyfit(f, x, 1)[0])
    slope_pass = None if slope is None else bool(slope > 0)

    # ---------- 3. Criterion ----------
    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} cases, fewer than the plan's minimum of 30."
    elif mean is not None and t_stat is not None and mean > 0 and t_stat >= 2 and slope_pass:
        status = "confirmed"
        decided = "Mean excess 5-day return above 0 with t >= 2 over at least 30 cases, and the slope above 0."
    elif mean is not None and t_stat is not None and mean < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Mean excess 5-day return below 0 with t <= -2 over at least 30 cases."
    else:
        status = "inconclusive"
        if t_stat is not None and t_stat >= 2 and mean > 0:
            decided = "A confirming t with a slope at or below 0 (or not computable): inconclusive."
        else:
            decided = "The t lies between -2 and 2 (or is not computable): inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": fnum(agreement), "passed": True},
        "main_measure": {
            "name": "mean excess 5-day return of long cases over the coin's mean 5-day return",
            "value": fnum(mean),
            "statistic": {"name": "t of the mean, cases of one day together", "value": fnum(t_stat)}
            if t_stat is not None else None,
            "threshold": "confirm: mean > 0 with t >= 2 over >= 30 cases (and slope > 0); reject: mean < 0 with t <= -2 over >= 30 cases",
        },
        "supporting_check": {
            "name": "least-squares slope of excess 5-day return on forecast > 0",
            "value": fnum(slope),
            "passed": slope_pass,
        },
        "counts": {"cases": n_cases, "days": n_days},
        "decided_by": decided,
        "reading": ("A case is a long bet (forecast rising at least 2 points from its lowest level since its last bet, "
                    "from 0 after flat), taken once per 5-bar grid cell of its window at the cell's first bet bar, "
                    "its forecast being that bar's forecast, and cases whose 5-bar return leaves the window are dropped; "
                    "the coin's mean 5-day return is over the grid returns of all its windows, and the clustered t uses "
                    "per-UTC-day summed deviations with a G/(G-1) correction."),
    }
