import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    COMP = "fall_sharpness"

    def _get_raw(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, v in enumerate(vals):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            out[i] = float(x)
                        except Exception:
                            pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_unverifiable = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _get_raw(df)
            n = len(df)
            for t in range(n):
                if fc[t] == 0:
                    continue
                # fall day: bar t-2's return < 0 (component raw value, else prices)
                fall = None
                if np.isfinite(raw[t]):
                    fall = raw[t] < 0
                elif t >= 3 and close[t - 3] > 0:
                    fall = (close[t - 2] / close[t - 3] - 1.0) < 0
                # failed rebound: 2-bar return < 0
                slide = None
                if t >= 2 and close[t - 2] > 0:
                    slide = (close[t] / close[t - 2] - 1.0) < 0
                if fall is None or slide is None:
                    n_unverifiable += 1
                    continue
                n_active += 1
                if fall and slide and fc[t] < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Situation check ignores the regime and leaves out active bars whose 2-bar return cannot be "
               "computed inside the window; a short bet is a rise of the forecast's short size of at least 2 "
               "points from its lowest short size since the last bet (0 after flat or long); a grid cell's case "
               "is its first bet bar with a full 10-bar return in the window; the coin's mean 10-bar return is "
               "taken on the non-overlapping grid of all its windows; the slope is pooled OLS of the "
               "drift-adjusted short return on |forecast| with its t from residual-score sums per day "
               "(day-clustered, factor G/(G-1)); the plan's minimum of 30 cases on 20 days gives "
               "'not observable' when unmet.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where bar t-2 "
                           "fell and today's close is below bar t-2's close, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin in sorted(bars):
        # coin's mean 10-bar return over all windows (non-overlapping grid)
        grid_rets = []
        prepared = []
        for w in sorted(bars[coin]):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(df) - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
            prepared.append(df)
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))

        for df in prepared:
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for t in range(n):
                f = fc[t]
                if f >= 0:
                    ref = 0.0
                    continue
                m = -f
                if m - ref >= BAND - 1e-12:
                    bet[t] = True
                    ref = m
                else:
                    ref = min(ref, m)
            for start in range(0, n, H):
                for t in range(start, min(start + H, n)):
                    if bet[t]:
                        if t + H < n and np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0:
                            r = close[t + H] / close[t] - 1.0
                            ys.append(-(r - mu))
                            xs.append(abs(fc[t]))
                            days.append(ts.iloc[t].normalize())
                        break

    n_cases = len(ys)
    n_days = len(set(days))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    slope = None
    tval = None
    mean_y = float(np.mean(ys)) if n_cases > 0 else None
    if n_cases >= 3:
        x = np.asarray(xs, dtype=float)
        y = np.asarray(ys, dtype=float)
        xb, yb = x.mean(), y.mean()
        sxx = float(np.sum((x - xb) ** 2))
        if sxx > 0:
            slope = float(np.sum((x - xb) * (y - yb)) / sxx)
            e = y - (yb + slope * (x - xb))
            sc = pd.Series((x - xb) * e).groupby(pd.Index(days)).sum().to_numpy()
            G = len(sc)
            if G > 1:
                var = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / sxx ** 2
                if var > 0:
                    tval = float(slope / np.sqrt(var))

    sup_pass = None if mean_y is None else bool(mean_y > 0)
    main = {
        "name": "slope of drift-adjusted 10-bar short return on |forecast|",
        "value": slope,
        "statistic": {"name": "t of the slope (cases of a day summed)", "value": tval} if tval is not None else None,
        "threshold": "confirm: slope > 0 with t >= 2 and mean > 0; reject: slope < 0 with t <= -2",
    }
    supporting = {"name": "mean drift-adjusted short return > 0", "value": mean_y, "passed": sup_pass}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = "The plan's minimum of 30 cases on at least 20 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days)
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in |forecast|), so neither rule is met."
    elif slope > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the slope is positive with t >= 2 and the cases' mean drift-adjusted short return is above 0."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject: the slope is negative with t <= -2."
    elif slope > 0 and tval >= 2 and not sup_pass:
        status = "inconclusive"
        decided = "Inconclusive: a positive slope with t >= 2 but the cases' mean drift-adjusted short return is not above 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
