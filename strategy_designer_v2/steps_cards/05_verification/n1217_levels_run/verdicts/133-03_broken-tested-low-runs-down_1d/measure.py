import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    PERIOD = 90
    SIDE = 2
    BAND_PCT = 2.0
    MIN_TOUCH = 3
    BET_BAND = 2.0
    MIN_DAYS = 30
    RAW = "debug_info.components.break.last_history_value"

    def level_info(low, close, t):
        """Nearest swing low at/above close over bars t-90..t-1 (pivots 2/2 inside that span), and its touch count."""
        start = max(0, t - PERIOD)
        full = (t - PERIOD) >= 0
        levels = []
        for j in range(start + SIDE, t - SIDE):
            w = low[j - SIDE:j + SIDE + 1]
            if np.all(np.isfinite(w)) and low[j] <= np.min(w):
                levels.append(low[j])
        if not levels:
            return np.nan, 0, full
        levels = np.asarray(levels, dtype=float)
        above = levels[levels >= close[t]]
        if above.size == 0:
            return np.nan, 0, full
        L = float(np.min(above))
        cnt = int(np.sum(np.abs(levels / L - 1.0) * 100.0 <= BAND_PCT + 1e-12))
        return L, cnt, full

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    per = {}  # (coin, window) -> dict of arrays
    for coin, wins in bars.items():
        for win, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            low = df["low"].astype(float).values
            fc = df["forecast"].astype(float).fillna(0.0).values
            raw = df[RAW].astype(float).values if RAW in df.columns else np.full(len(df), np.nan)
            n = len(df)
            levels = np.full(n, np.nan)
            counts = np.zeros(n, dtype=int)
            situ = np.zeros(n, dtype=bool)
            for t in range(n):
                L, cnt, full = level_info(low, close, t)
                levels[t] = L
                counts[t] = cnt
                ok = np.isfinite(L) and cnt >= MIN_TOUCH and close[t] <= L
                if not ok and not full:
                    # lookback truncated at window start (warm-up not recorded): fall back on the recorded raw value
                    ok = np.isfinite(raw[t]) and raw[t] > 0
                situ[t] = ok
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())
            per[(coin, win)] = dict(df=df, close=close, fc=fc, raw=raw, levels=levels, counts=counts)

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90
    main_name = "mean short-signed unusual 5-bar move of short bets"
    thr = "confirm: mean > 0 with t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars closing below a swing low "
                           "touched 3+ times within 2 % in the prior 90 bars (agreement %.3f)." % agreement),
            "reading": "Situation recomputed from prices over the 90 prior bars inside each window; where the window start truncates that lookback, a positive recorded raw break value is accepted.",
        }

    # ---------- coin drift: mean 5-bar return on non-overlapping grids of all windows ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for win in wins:
            c = per[(coin, win)]["close"]
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    cases = []
    for (coin, win), d in per.items():
        fc, close, raw = d["fc"], d["close"], d["raw"]
        df = d["df"]
        n = len(fc)
        bet = np.zeros(n, dtype=bool)
        trough = 0.0
        for t in range(n):
            s = -fc[t] if fc[t] < 0 else 0.0
            if s <= 0:
                trough = 0.0
                continue
            if s - trough >= BET_BAND:
                bet[t] = True
                trough = s
            else:
                trough = min(trough, s)
        days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").values
        for g in range(0, n, H):
            idx = np.where(bet[g:g + H])[0]
            if idx.size == 0:
                continue
            t = g + int(idx[0])
            if t + H >= n or not np.isfinite(drift[coin]):
                continue
            if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                continue
            r = close[t + H] / close[t] - 1.0
            u = -(r - drift[coin])
            L = d["levels"][t]
            touch = np.nan
            if np.isfinite(L) and L > 0 and np.isfinite(raw[t]):
                depth = (L - close[t]) / L * 100.0
                if depth > 0:
                    touch = raw[t] / depth
            if not np.isfinite(touch):
                touch = float(d["counts"][t]) if d["counts"][t] > 0 else np.nan
            cases.append((days[t], u, touch))

    n_cases = len(cases)
    n_days = len(set(c[0] for c in cases))
    counts = {"cases": int(n_cases), "cases on distinct days": int(n_days)}

    mean = t_stat = None
    if n_cases > 0:
        x = np.array([c[1] for c in cases], dtype=float)
        mean = float(np.mean(x))
        if n_days >= 2:
            dev = pd.Series(x - mean, index=[c[0] for c in cases]).groupby(level=0).sum().values
            G = len(dev)
            var = (G / (G - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            t_stat = float(mean / np.sqrt(var)) if var > 0 else None

    # supporting check
    sup_val = None
    sup_pass = None
    tc = [(c[1], c[2]) for c in cases if np.isfinite(c[2])]
    if tc:
        tv = np.array([c[1] for c in tc])
        uv = np.array([c[0] for c in tc])
        med = float(np.median(tv))
        hi = uv[tv > med]
        lo = uv[tv <= med]
        if hi.size > 0 and lo.size > 0:
            sup_val = float(np.mean(hi) - np.mean(lo))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False
    else:
        sup_pass = False

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 cases on distinct days (%d), the plan's minimum." % n_days
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and t_stat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean short-signed unusual move positive with t >= 2 and high-minus-low touch-count difference above 0."
        else:
            status = "inconclusive"
            decided = "Main measure meets the confirm rule but the supporting touch-count check failed."
    elif mean < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Mean short-signed unusual move negative with t <= -2: the coin rebounds after breaks of much-tested lows."
    else:
        status = "inconclusive"
        decided = "The t of the mean short-signed unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": ({"name": "t of the mean, cases on the same day pooled", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": thr,
        },
        "supporting_check": {"name": "unusual move, high-touch half minus low-touch half (median split)",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first short bet (rise of -forecast by >= 2 from its trough since the last bet) in each "
                    "window's 5-bar grid cell, returned over 5 bars from that bet's close; the median split puts counts "
                    "above the median in the high half and the rest in the low half; the plan's 'fewer than 30 cases on "
                    "distinct days' is treated as the minimum count (not observable); situation and touch counts use the "
                    "90 prior bars inside each window, with a positive recorded raw value accepted where the window start "
                    "truncates the lookback."),
    }
