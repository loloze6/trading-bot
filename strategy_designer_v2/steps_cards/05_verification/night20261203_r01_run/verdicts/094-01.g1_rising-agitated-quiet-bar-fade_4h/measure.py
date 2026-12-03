import json
import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 6
    BAND = 2.0
    MIN_CASES = 50
    MIN_DAYS = 30
    COMP = "quiet_bar"

    def _parse_cell(x):
        if isinstance(x, str):
            try:
                return json.loads(x)
            except Exception:
                return None
        return x

    def _comp_value(df, key):
        flat = f"debug_info.components.{COMP}.{key}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = pd.Series(np.nan, index=range(len(df)), dtype=float)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, cell in enumerate(vals):
                d = _parse_cell(cell)
                if not isinstance(d, dict):
                    continue
                v = None
                if COMP in d and isinstance(d[COMP], dict):
                    v = d[COMP].get(key)
                elif f"{COMP}.{key}" in d:
                    v = d[f"{COMP}.{key}"]
                try:
                    out.iloc[i] = float(v) if v is not None else np.nan
                except Exception:
                    pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- 2. cases ----------
    cases = []  # (coin, ts, ret, absf)
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df0 in wins.items():
            df = df0.reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(float)
            high = pd.to_numeric(df["high"], errors="coerce")
            low = pd.to_numeric(df["low"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)

            # raw component value: recorded, else recomputed from prices
            raw = _comp_value(df, "last_history_value").to_numpy(float)
            rng = (high - low)
            mean_rng = rng.rolling(84, min_periods=84).mean()
            raw_re = (1.0 - rng / mean_rng.replace(0, np.nan)).to_numpy(float)
            raw = np.where(np.isfinite(raw), raw, raw_re)

            active = fc != 0
            n_active += int(active.sum())
            agree = active & np.isfinite(raw) & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

            # coin's normal drift: non-overlapping grid returns
            for p in range(0, n - HORIZON, HORIZON):
                c0, c1 = close[p], close[p + HORIZON]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)

            # bets on the short side (holding-period rule)
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f < 0:
                    mag = -f
                    if mag - ref >= BAND - 1e-12:
                        bet[i] = True
                        ref = mag
                    else:
                        ref = min(ref, mag)
                else:
                    ref = 0.0
            # once per non-overlapping grid cell
            for start in range(0, n, HORIZON):
                idx = np.where(bet[start:start + HORIZON])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + HORIZON >= n:
                    continue
                c0, c1 = close[t], close[t + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                coin_cases.append((ts.iloc[t], c1 / c0 - 1.0, abs(fc[t])))
        drift = float(np.mean(grid_rets)) if grid_rets else np.nan
        for (t0, r, a) in coin_cases:
            if np.isfinite(drift):
                cases.append((t0, -(r - drift), a))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    threshold_txt = "confirm: t >= 2 with slope on |forecast| > 0; reject: t <= -2"
    reading = ("Cases are the holding-period bets (|forecast| on the short side rising >= 2 points from its lowest level "
               "since the last bet, from 0 after flat), the first in each 6-bar grid cell from each window's first row, "
               "with the drift as the mean of the coin's non-overlapping 6-bar grid returns over all its windows and the "
               "situation taken as raw compression > 0 with a negative forecast.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean unusual 6-bar move, short direction", "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of active bars are short bars on a bar narrower than its 14-day mean range: "
                           "the forecast's sign or activity disagrees with the plan's situation."),
            "reading": reading,
        }

    n_cases = len(cases)
    if n_cases > 0:
        days = np.array([pd.Timestamp(c[0]).strftime("%Y-%m-%d") for c in cases])
        u = np.array([c[1] for c in cases], float)
        a = np.array([c[2] for c in cases], float)
    else:
        days = np.array([]); u = np.array([]); a = np.array([])
    n_days = int(len(np.unique(days))) if n_cases else 0

    mean_u = float(np.mean(u)) if n_cases else None
    t_stat = None
    if n_cases > 1 and n_days > 1:
        dev = u - mean_u
        sums = pd.Series(dev).groupby(days).sum().to_numpy(float)
        G = len(sums)
        var = (np.sum(sums ** 2) / n_cases ** 2) * (G / (G - 1))
        if var > 0:
            t_stat = float(mean_u / np.sqrt(var))
    slope = None
    if n_cases > 1 and np.var(a) > 0:
        slope = float(np.cov(a, u, ddof=1)[0, 1] / np.var(a, ddof=1))

    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    main = {"name": "mean unusual 6-bar move, short direction (day-pooled t)",
            "value": mean_u,
            "statistic": ({"name": "t of the mean, cases of one day pooled", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": threshold_txt}
    sup = {"name": "OLS slope of unusual move on |forecast|", "value": slope,
           "passed": (bool(slope > 0) if slope is not None else None)}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (need 50) on {n_days} distinct days (need 30).")
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif t_stat >= 2 and slope is not None and slope > 0:
        status = "confirmed"
        decided = "The mean unusual move in the short direction has t >= 2 and the slope on |forecast| is positive."
    elif t_stat <= -2:
        status = "rejected"
        decided = "The mean unusual move in the short direction has t <= -2: quiet bars are followed by days above the coin's drift."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "The t is >= 2 but the slope on |forecast| is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
