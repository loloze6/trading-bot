import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    BAND = 2.0
    SHARP = -2.0

    def to_dt(s):
        if np.issubdtype(s.dtype, np.number):
            mx = float(np.nanmax(s.values)) if len(s) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def comp_value(df, cid, field="last_history_value"):
        col = "debug_info.components.%s.%s" % (cid, field)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").values
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].values):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(cid)
                    if isinstance(c, dict):
                        x = c.get(field)
                        try:
                            out[i] = float(x)
                        except (TypeError, ValueError):
                            pass
        return out

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    n_active_unverifiable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            rec = comp_value(df, "fall_size")
            ret = pd.Series(close).pct_change()
            vol = ret.rolling(20).std()
            recomputed = (ret / vol).shift(2).values
            sharp = np.where(np.isfinite(rec), rec, recomputed)
            for t in range(len(df)):
                if fc[t] == 0:
                    continue
                if t < 2 or not np.isfinite(sharp[t]) or not np.all(np.isfinite(close[t - 2:t + 1])):
                    n_active_unverifiable += 1
                    continue
                n_active += 1
                sit = (sharp[t] <= SHARP + 1e-9) and (close[t - 1] <= close[t - 2]) and (close[t] <= close[t - 2])
                if sit and fc[t] < 0:
                    n_agree += 1

    reading = ("Cases are bets (a rise of the short forecast of at least 2 points from its lowest level since the last bet), "
               "the first per 20-bar grid cell of each window, with a full 20-bar return inside the window; the normal drift is the "
               "coin's mean non-overlapping 20-bar return over all its windows; the t sums deviations per UTC day with a G/(G-1) "
               "correction; the 30-case minimum counts distinct days and, below it, the status is 'not observable'; "
               "active bars whose situation cannot be computed inside the window (first two bars) are left out of the agreement.")

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean unusual 20-bar move in the short's direction", "value": None,
                             "statistic": None, "threshold": "t >= 2 (confirm), t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"cases on distinct days": 0},
            "decided_by": "No active bars, so no case: the minimum of 30 cases on distinct days is not reached.",
            "reading": reading,
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean unusual 20-bar move in the short's direction", "value": None,
                             "statistic": None, "threshold": "t >= 2 (confirm), t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of active bars are short bars where the fall two bars back is at least 2 usual daily moves "
                           "with no later close above the fall day's close." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- criterion ----------
    cases = []  # (coin, date, forward return, |forecast|, direction)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(df) - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            dates = to_dt(df["timestamp"]).dt.floor("D").values
            side = 0
            ref = 0.0
            taken_cells = set()
            for t in range(len(df)):
                f = fc[t]
                s = int(np.sign(f))
                if s == 0:
                    side, ref = 0, 0.0
                    continue
                if s != side:
                    side, ref = s, 0.0
                m = abs(f)
                if m - ref >= BAND - 1e-12:
                    ref = m
                    cell = t // H
                    if cell in taken_cells:
                        continue
                    taken_cells.add(cell)
                    if t + H < len(df) and np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0:
                        cases.append((coin, dates[t], close[t + H] / close[t] - 1.0, m, s))
                else:
                    ref = min(ref, m)
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    rows = [(c, d, s * (r - drift[c]), m) for (c, d, r, m, s) in cases if np.isfinite(drift.get(c, np.nan))]
    n_cases = len(rows)
    n_days = len(set(r[1] for r in rows))
    counts = {"cases": int(n_cases), "cases on distinct days": int(n_days)}

    name = "mean unusual 20-bar move in the short's direction (return minus normal drift), before costs"
    thr = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"

    mean = None
    tval = None
    slope = None
    if n_cases > 0:
        x = np.array([r[2] for r in rows])
        mean = float(np.mean(x))
        dev = pd.Series(x - mean).groupby(pd.Series([r[1] for r in rows])).sum().values
        G = len(dev)
        if G > 1:
            se = np.sqrt(np.sum(dev ** 2)) / n_cases * np.sqrt(G / (G - 1.0))
            tval = float(mean / se) if se > 0 else None
        a = np.array([r[3] for r in rows])
        if len(np.unique(a)) > 1:
            slope = float(np.polyfit(a, x, 1)[0])

    slope_pass = (slope is not None and slope > 0)
    sup = {"name": "OLS slope of unusual move on |forecast|", "value": slope,
           "passed": bool(slope_pass) if slope is not None else (False if n_cases > 0 else None)}
    stat = {"name": "t of the mean, same-day cases grouped", "value": tval} if tval is not None else None

    if n_days < 30:
        status = "not observable"
        decided = "Only %d cases on distinct days, below the plan's minimum of 30." % n_days
    elif tval is not None and mean > 0 and tval >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean unusual move in the short's direction is positive with t >= 2 and the slope is above 0."
    elif tval is not None and mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean unusual move in the short's direction is negative with t <= -2: the coin beats its drift after these signals."
    elif tval is not None and tval >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting slope is at or below 0 (or undefined)."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2 (or cannot be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": name, "value": mean, "statistic": stat, "threshold": thr},
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
