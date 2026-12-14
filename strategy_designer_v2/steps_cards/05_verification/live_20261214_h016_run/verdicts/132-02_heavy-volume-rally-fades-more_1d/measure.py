import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 3          # horizon in bars (the plan)
    BAND = 2.0     # the holding period's bet band (forecast points)
    MIN_CASES = 30
    COMP = "heavy_volume"

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _last_history(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").values
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].values):
            d = _parse(v)
            if not isinstance(d, dict):
                continue
            c = d.get(COMP)
            if isinstance(c, dict) and c.get("last_history_value") is not None:
                try:
                    out[i] = float(c["last_history_value"])
                except Exception:
                    pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_eval = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).reset_index(drop=True)
            r = close.pct_change()
            sd_incl = r.rolling(20).std()
            sd_prev = sd_incl.shift(1)
            ratio_incl = r / sd_incl
            ratio_prev = r / sd_prev
            situation = (ratio_incl >= 2.0) | (ratio_prev >= 2.0)
            evaluable = sd_incl.notna()
            active = fc != 0
            n_active += int(active.sum())
            ev = active & evaluable
            n_eval += int(ev.sum())
            n_agree += int((ev & situation & (fc < 0)).sum())

    agreement = (n_agree / n_eval) if n_eval > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual 3-day short-side move after short bets (return minus coin drift, short direction), before costs"
    thr = "confirm: t >= 2 over >= 30 cases with heavy-minus-light > 0; reject: t <= -2 over >= 30 cases"
    sup_name = "heavy-half minus light-half mean unusual short-side move (split at median volume ratio)"
    reading_base = ("The rally's 20-day standard deviation window is not stated, so a bar counts as a large rise if its "
                    "return is at least 2 standard deviations of the 20 returns ending either that day or the day before, "
                    "active bars without 20 in-window returns are left out of the check; a case is the first short bet "
                    "(forecast rise of 2 points on the short side) in each 3-bar grid cell of a window, measured from that "
                    "bar's close to 3 bars later within the window, and the median split puts cases above the median in the "
                    "heavy half and the rest in the light half.")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars checked": n_eval},
            "decided_by": ("Fewer than 90% of the active bars are short bars on a day with a rise of at least 2 "
                           "20-day standard deviations, which the plan's situation requires."),
            "reading": reading_base,
        }

    # ---------- 2. criterion ----------
    # coin drift over 3 bars: non-overlapping grid of all its windows
    drift = {}
    for coin in sorted(bars):
        rets = []
        for w in sorted(bars[coin]):
            df = bars[coin][w]
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, unusual_short_move, volume_ratio)
    for coin in sorted(bars):
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w in sorted(bars[coin]):
            df = bars[coin][w]
            n = len(df)
            if n == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            vr = _last_history(df)
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").values
            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            base = 0.0
            prev_side = 0
            for i in range(n):
                f = fc[i]
                side = -1 if f < 0 else (1 if f > 0 else 0)
                if side != prev_side:
                    base = 0.0
                if side == -1:
                    m = -f
                    if m - base >= BAND:
                        bet[i] = True
                        base = m
                    else:
                        base = min(base, m)
                else:
                    base = 0.0
                prev_side = side
            for k in range(0, n, H):
                cell = np.where(bet[k:k + H])[0]
                if len(cell) == 0:
                    continue
                t = k + int(cell[0])
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H])) or c[t] == 0:
                    continue
                ret = c[t + H] / c[t] - 1.0
                unusual = -(ret - drift[coin])
                cases.append((ts[t], unusual, vr[t]))

    n_cases = len(cases)
    days = sorted(set(cd[0] for cd in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "days with cases": n_days}

    mean_u = None
    t_stat = None
    if n_cases > 0:
        x = np.array([cd[1] for cd in cases], dtype=float)
        mean_u = float(np.mean(x))
        dev = pd.Series(x - mean_u, index=pd.Index([cd[0] for cd in cases]))
        dsum = dev.groupby(level=0).sum().values
        G = len(dsum)
        if G > 1:
            var = (G / (G - 1.0)) * float(np.sum(dsum ** 2)) / (n_cases ** 2)
            if var > 0:
                t_stat = float(mean_u / np.sqrt(var))

    diff = None
    sup_pass = None
    vals = [(cd[1], cd[2]) for cd in cases if np.isfinite(cd[2])]
    if len(vals) >= 2:
        u = np.array([v[0] for v in vals])
        r = np.array([v[1] for v in vals])
        med = np.median(r)
        heavy = u[r > med]
        light = u[r <= med]
        if len(heavy) > 0 and len(light) > 0:
            diff = float(np.mean(heavy) - np.mean(light))
            sup_pass = bool(diff > 0)

    main = {"name": main_name, "value": mean_u,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": thr}
    sup = {"name": sup_name, "value": diff, "passed": sup_pass}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 30 cases (%d), the plan's minimum, so the data could not show the idea." % n_cases
    elif t_stat is not None and t_stat >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The main t is 2 or more over at least 30 cases and the heavy-minus-light difference is above 0."
    elif t_stat is not None and t_stat <= -2:
        status = "rejected"
        decided = "The main t is -2 or less over at least 30 cases: sharp rallies are followed by rises beyond drift."
    elif t_stat is not None and t_stat >= 2:
        status = "inconclusive"
        decided = "The main t is 2 or more but the heavy-minus-light difference is 0 or below (or not measurable)."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2 (or could not be computed) over at least 30 cases."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": bool(passed or n_active == 0)},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
