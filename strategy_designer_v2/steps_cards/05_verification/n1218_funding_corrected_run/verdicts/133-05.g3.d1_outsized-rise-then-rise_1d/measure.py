import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    RAW = "debug_info.components.scaled_rise.last_history_value"
    MIN_DAYS = 100

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce")
            day_ret = (close / close.shift(1) - 1.0).values  # inside the window only
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").values
            else:
                raw = np.full(len(d), np.nan)
            # the situation: the bar is an up day (raw value > 0; fall back to the price return where not recorded)
            sit = np.where(np.isnan(raw), day_ret > 0, raw > 0)
            sit = np.where(np.isnan(raw) & np.isnan(day_ret), False, sit).astype(bool)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean unusual 5-bar move over the cases", "value": None,
                             "statistic": None, "threshold": "t >= 2 confirms, t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"independent days with cases": 0},
            "decided_by": "The forecast is never active, so there are no cases and fewer than 100 independent days with cases.",
            "reading": "none",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are up days with a long (positive) "
                           "forecast, as the plan's Fidelity requires (long only after a rise)."),
            "reading": "The situation is an up day, read as the component's raw value above 0 (the day's return where it is not recorded), on the long side.",
        }

    # ---------- 2. criterion ----------
    # normal drift per coin: mean of non-overlapping 5-bar returns over all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, unusual move, forecast)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(d["close"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            # bets: rise of the forecast on its side of at least the band, from its lowest level on that side since the last bet
            side = 0
            low = 0.0
            bet = np.zeros(n, dtype=int)
            for i in range(n):
                f = fc[i]
                s = 1 if f > 0 else (-1 if f < 0 else 0)
                if s == 0:
                    side, low = 0, 0.0
                    continue
                if s != side:
                    side, low = s, 0.0
                mag = abs(f)
                if mag - low >= BAND:
                    bet[i] = s
                    low = mag
                else:
                    low = min(low, mag)
            # one case per grid cell of the horizon: the first bet in the cell
            for start in range(0, n, H):
                for i in range(start, min(start + H, n)):
                    if bet[i] != 0:
                        if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0 \
                                and not pd.isna(ts.iloc[i]):
                            r = c[i + H] / c[i] - 1.0
                            u = bet[i] * (r - drift[coin])
                            cases.append((ts.iloc[i].normalize(), float(u), float(fc[i])))
                        break

    n_cases = len(cases)
    days = pd.Series([x[0] for x in cases]) if cases else pd.Series([], dtype=object)
    n_days = int(days.nunique()) if n_cases else 0

    mean_u = None
    t = None
    if n_cases > 0:
        u = np.array([x[1] for x in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby(days.values).sum().values
        G = len(dev)
        if G > 1:
            var = (dev ** 2).sum() / (n_cases ** 2) * G / (G - 1)
            se = np.sqrt(var)
            t = float(mean_u / se) if se > 0 else None

    diff = None
    sup_pass = None
    if n_cases > 0:
        f = np.array([x[2] for x in cases])
        u = np.array([x[1] for x in cases])
        med = np.median(f)
        up = u[f >= med]
        lo = u[f < med]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())
            sup_pass = bool(diff > 0)
        else:
            sup_pass = False

    reading = ("A case is a long bet (a forecast rise of at least 2 points from its lowest level since the last bet, "
               "from 0 after a flat), taken once per 5-bar grid cell of each window (its first bet), with the 5-bar return "
               "inside the window minus the coin's mean non-overlapping 5-bar return over all its windows; the t clusters "
               "cases by UTC day; the median split puts cases at or above the median forecast in the upper half; fewer than "
               "100 days with cases is reported as not observable, as the workflow's minimum-count rule asks.")

    if n_days < MIN_DAYS or t is None:
        status = "not observable"
        decided = f"Only {n_days} independent days with cases, below the plan's minimum of 100."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move has a t of 2 or more and the upper half beats the lower half."
    elif t <= -2:
        status = "rejected"
        decided = "The mean unusual move has a t of -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "The t is 2 or more but the upper half does not beat the lower half."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "mean unusual 5-bar move over the cases",
            "value": mean_u,
            "statistic": ({"name": "t of the mean, cases of one day taken together", "value": t}
                          if t is not None else None),
            "threshold": "t >= 2 (with the supporting check) confirms; t <= -2 rejects; otherwise inconclusive",
        },
        "supporting_check": {
            "name": "mean unusual move, upper minus lower half of forecast",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": {"independent days with cases": n_days, "cases": n_cases},
        "decided_by": decided,
        "reading": reading,
    }
