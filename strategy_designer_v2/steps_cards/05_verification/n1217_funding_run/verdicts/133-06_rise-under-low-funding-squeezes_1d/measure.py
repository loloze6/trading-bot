import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    GAP_COL = "debug_info.components.funding_gap.last_history_value"

    def prep(df):
        df = df.copy()
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.sort_values("timestamp").reset_index(drop=True)
        df["forecast"] = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
        df["close"] = pd.to_numeric(df["close"], errors="coerce")
        df["open"] = pd.to_numeric(df["open"], errors="coerce")
        return df

    data = {}
    for coin, wins in bars.items():
        data[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            data[coin][w] = prep(df)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in data.items():
        for w, df in wins.items():
            close = df["close"].values
            opn = df["open"].values
            fc = df["forecast"].values
            if GAP_COL in df.columns:
                gap_rec = pd.to_numeric(df[GAP_COL], errors="coerce").values
            else:
                gap_rec = np.full(len(df), np.nan)
            if "funding_rate" in df.columns:
                fr = pd.to_numeric(df["funding_rate"], errors="coerce")
                prior_mean = fr.shift(1).rolling(90, min_periods=1).mean()
                gap_re = (prior_mean - fr).values
            else:
                gap_re = np.full(len(df), np.nan)
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                n_active += 1
                # 1-day return inside the window; first row falls back to close vs open
                if i > 0 and np.isfinite(close[i - 1]) and close[i - 1] != 0:
                    r1 = close[i] / close[i - 1] - 1
                else:
                    r1 = (close[i] / opn[i] - 1) if (np.isfinite(opn[i]) and opn[i] != 0) else np.nan
                g = gap_rec[i] if np.isfinite(gap_rec[i]) else gap_re[i]
                if np.isfinite(r1) and np.isfinite(g) and r1 > 0 and g > 0 and fc[i] > 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "mean unusual 3-bar move of long cases (return from signal close minus coin's normal 3-bar drift), before costs"
    threshold_txt = "confirm: mean > 0 with day-clustered t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    reading = ("Bets are rises of the positive forecast of at least 2 points from its lowest level since the last bet "
               "(from 0 after a flat), the first bet in each 3-bar cell of each window's grid (positions 0,3,6,...) is the case "
               "and needs a close 3 bars later in the same window; the normal drift is the coin's mean 3-bar return on that grid "
               "over all windows; t uses deviations summed per signal day (UTC date) with a G/(G-1) correction; the median split "
               "puts forecasts above the median in the upper half and the rest in the lower half; the minimum counts "
               "(100 cases, 50 days) give 'not observable'; in the situation check the 1-day return of a window's first bar "
               "uses its open, and the gap is the recorded raw value, recomputed from funding_rate only where missing.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} active bars are bars where the coin rose over the day "
                           "and funding sat below its prior 90-day mean with a long forecast (needs 90 %)."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # normal drift per coin
    drift = {}
    for coin, wins in data.items():
        rets = []
        for w, df in wins.items():
            c = df["close"].values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0:
                    rets.append(c[i + H] / c[i] - 1)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, unusual, forecast)
    for coin, wins in data.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            fc = df["forecast"].values
            c = df["close"].values
            ts = df["timestamp"]
            floor = 0.0
            bet = np.zeros(len(df), dtype=bool)
            for i in range(len(df)):
                f = fc[i]
                if not (f > 0):
                    floor = 0.0
                    continue
                if f - floor >= BAND - 1e-12:
                    bet[i] = True
                    floor = f
                else:
                    floor = min(floor, f)
            for start in range(0, len(df), H):
                idx = [j for j in range(start, min(start + H, len(df))) if bet[j]]
                if not idx:
                    continue
                j = idx[0]
                if j + H >= len(df):
                    continue
                if not (np.isfinite(c[j]) and np.isfinite(c[j + H]) and c[j] != 0):
                    continue
                r = c[j + H] / c[j] - 1
                cases.append((ts.iloc[j].strftime("%Y-%m-%d"), r - drift[coin], float(fc[j])))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_u = None
    t_val = None
    if n_cases > 0:
        x = np.array([u for _, u, _ in cases], dtype=float)
        mean_u = float(np.mean(x))
        dev = pd.Series(x - mean_u).groupby([d for d, _, _ in cases]).sum().values
        G = len(dev)
        if G > 1:
            se = np.sqrt(G / (G - 1) * np.sum(dev ** 2)) / n_cases
            t_val = float(mean_u / se) if se > 0 else None

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        fcs = np.array([f for _, _, f in cases])
        us = np.array([u for _, u, _ in cases])
        med = np.median(fcs)
        up = us[fcs > med]
        lo = us[fcs <= med]
        if len(up) > 0 and len(lo) > 0:
            sup_val = float(np.mean(up) - np.mean(lo))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False
    supporting = {"name": "mean unusual move, upper minus lower half by forecast size",
                  "value": sup_val, "passed": sup_pass}

    stat = {"name": "t of the mean, cases of one day taken together", "value": t_val} if t_val is not None else None
    main = {"name": main_name, "value": mean_u, "statistic": stat, "threshold": threshold_txt}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (needs 100) on {n_days} distinct days (needs 50).")
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: the mean unusual move is above 0 with t >= 2 and the upper forecast half beats the lower half."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "Reject rule met: the mean unusual move is below 0 with t <= -2."
    elif mean_u > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: t >= 2 while the supporting check (upper half minus lower half > 0) fails."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
