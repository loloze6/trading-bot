import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    FC = "forecast"
    RATE_RAW = "debug_info.components.rate_low.last_history_value"
    RATE_POST = "debug_info.components.rate_low.post_pipeline_value"
    FALL_RAW = "debug_info.components.fall_depth.last_history_value"
    LEND = "bitfinex_usd_lending"

    def _col(df, name):
        if name in df.columns:
            return pd.to_numeric(df[name], errors="coerce").to_numpy(dtype=float)
        return np.full(len(df), np.nan)

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = np.nan_to_num(_col(df, FC), nan=0.0)
            close = _col(df, "close")

            # rate condition: rate below the mean of its past 90 values (bar t left out)
            post = _col(df, RATE_POST)
            raw_rate = _col(df, RATE_RAW)
            lend = _col(df, LEND)
            rate_series = np.where(np.isfinite(raw_rate), raw_rate, lend)
            past_mean = (pd.Series(np.abs(lend)).shift(1)
                         .rolling(90, min_periods=30).mean().to_numpy())
            rate_ok = np.full(len(df), False)
            for i in range(len(df)):
                if np.isfinite(post[i]):
                    # post = -10 * rate / mean90 (capped at -20): rate < mean  <=>  post > -10
                    rate_ok[i] = post[i] > -10.0
                elif np.isfinite(rate_series[i]) and np.isfinite(past_mean[i]) and past_mean[i] > 0:
                    rate_ok[i] = rate_series[i] < past_mean[i]

            # fall condition: 3-bar return below 0
            fall_raw = _col(df, FALL_RAW)
            ret3 = np.full(len(df), np.nan)
            ret3[3:] = close[3:] / close[:-3] - 1.0
            fall_val = np.where(np.isfinite(fall_raw), fall_raw, ret3)
            fall_ok = np.isfinite(fall_val) & (fall_val < 0)

            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & rate_ok & fall_ok & (f > 0)).sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": None},
            "main_measure": {"name": "mean excess 5-bar return of the bets",
                             "value": None, "statistic": None,
                             "threshold": "positive with t >= 2 over at least 30 cases (confirm); negative with t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"cases": 0, "days": 0},
            "decided_by": "No bar has a non-zero forecast, so fewer than the 30 cases the plan requires.",
            "reading": "none",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active_bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars where the Bitfinex rate "
                           "is below its past-90-day mean and the 3-day return is negative."),
            "reading": "none",
        }

    # ---------------- 2. criterion ----------------
    # coin's mean 5-bar return over all windows (non-overlapping grid 0, 5, 10, ...)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = _col(df.reset_index(drop=True), "close")
            for p in range(0, len(close) - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, excess, forecast)
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = np.nan_to_num(_col(df, FC), nan=0.0)
            close = _col(df, "close")
            ts = pd.to_datetime(df["timestamp"], utc=True)
            side, low = 0, 0.0
            taken_cells = set()
            for i in range(len(df)):
                s = int(np.sign(f[i]))
                if s == 0:
                    side, low = 0, 0.0
                    continue
                if s != side:
                    side, low = s, 0.0
                mag = abs(f[i])
                if mag - low >= BAND - 1e-12:
                    low = mag
                    cell = i // H
                    if cell in taken_cells:
                        continue
                    taken_cells.add(cell)
                    if i + H >= len(df):
                        continue
                    r = close[i + H] / close[i] - 1.0
                    m = coin_mean.get(coin, np.nan)
                    if not (np.isfinite(r) and np.isfinite(m)):
                        continue
                    excess = s * (r - m)
                    cases.append((ts.iloc[i].floor("D"), float(excess), float(f[i])))
                else:
                    low = min(low, mag)

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)

    mean_ex = None
    t_val = None
    if n_cases > 0:
        ex = np.array([c[1] for c in cases])
        mean_ex = float(ex.mean())
        if n_days >= 2:
            dser = pd.DataFrame({"d": [c[0] for c in cases], "e": ex})
            g = dser.groupby("d")["e"]
            dev_sum = (g.sum() - g.count() * mean_ex).to_numpy()
            var = (n_days / (n_days - 1)) * np.sum(dev_sum ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_val = float(mean_ex / se) if se > 0 else None

    # supporting check: upper half minus lower half of the forecast
    sup_val, sup_pass = None, None
    if n_cases >= 2:
        order = sorted(range(n_cases), key=lambda k: (cases[k][2], k))
        half = n_cases // 2
        lower = [cases[k][1] for k in order[:half]]
        upper = [cases[k][1] for k in order[n_cases - half:]]
        if lower and upper:
            sup_val = float(np.mean(upper) - np.mean(lower))
            sup_pass = bool(sup_val > 0)

    if n_cases < 30:
        status = "not observable"
        decided = f"Only {n_cases} cases, below the plan's minimum of 30 cases."
    elif mean_ex is not None and t_val is not None and mean_ex > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean excess 5-bar return positive with t >= 2 over at least 30 cases, and upper-half forecast cases beat lower-half ones."
        else:
            status = "inconclusive"
            decided = "A confirming t (>= 2) whose supporting check (upper half above lower half) fails."
    elif mean_ex is not None and t_val is not None and mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean excess 5-bar return negative with t <= -2 over at least 30 cases."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess 5-bar return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "mean excess 5-bar return of the bets (minus the coin's mean 5-bar return)",
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases of one day taken together", "value": t_val}
                          if t_val is not None else None),
            "threshold": "confirm: positive with t >= 2 over at least 30 cases and supporting check passes; reject: negative with t <= -2 over at least 30 cases",
        },
        "supporting_check": {
            "name": "mean excess return, upper half of forecast minus lower half",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"cases": int(n_cases), "days": int(n_days)},
        "decided_by": decided,
        "reading": ("A case is the first bet (forecast rise of at least 2 points on its side from its lowest level since "
                    "the last bet, reset at flat or side change) in each 5-bar grid cell counted from each window's first "
                    "row, its excess return taken in the bet's direction and dropped if the 5 bars run past the window's "
                    "end; the coin's mean uses non-overlapping 5-bar returns from positions 0, 5, 10... of all its "
                    "windows; the t clusters cases by UTC day (deviations summed per day); the halves are the lower and "
                    "upper floor(n/2) cases by forecast, the middle case left out when n is odd; the situation's rate "
                    "condition is read as rate_low post_pipeline_value > -10 (rate below its 90-bar mean)."),
    }
