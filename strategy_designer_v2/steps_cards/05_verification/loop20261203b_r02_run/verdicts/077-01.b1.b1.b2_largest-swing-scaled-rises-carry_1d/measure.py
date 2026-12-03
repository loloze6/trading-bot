import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    BAND = 2.0
    RAW = "debug_info.components.swing_scaled_rise.last_history_value"

    # ---------------- 1. Situation check ----------------
    # Fidelity: a 14-day rise (any positive swing-scaled rise, graded convexly), outcome "keeps rising" -> long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce").values
            raw = (pd.to_numeric(d[RAW], errors="coerce").values
                   if RAW in d.columns else np.full(len(d), np.nan))
            for i in range(len(d)):
                if fc[i] == 0:
                    continue
                n_active += 1
                r = raw[i]
                if np.isnan(r):
                    # Component not recorded: recompute the sign of the 14-day return from prices
                    # (the vol scaling is positive, so it does not change the sign).
                    if i >= 14 and close[i - 14] > 0 and not np.isnan(close[i]):
                        r = close[i] / close[i - 14] - 1.0
                    else:
                        r = np.nan
                if not np.isnan(r) and r > 0 and fc[i] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars with a positive "
                           "14-day swing-scaled rise and a long forecast, as the plan's situation requires."),
            "reading": "none",
        }

    # ---------------- 2. Criterion ----------------
    cases = []  # (coin, day, forecast, direction, ret)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            n = len(d)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values

            # normal drift: non-overlapping grid of the window
            for p in range(0, n - H, H):
                c0, c1 = close[p], close[p + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)

            # bets: rise of the forecast on its side of at least the band,
            # from its lowest level on that side since the last bet (0 after flat / side change)
            bet = np.zeros(n, dtype=bool)
            side_prev = 0
            anchor = 0.0
            for i in range(n):
                f = fc[i]
                side = 1 if f > 0 else (-1 if f < 0 else 0)
                if side == 0:
                    side_prev = 0
                    anchor = 0.0
                    continue
                if side != side_prev:
                    anchor = 0.0
                    side_prev = side
                level = abs(f)
                if level - anchor >= BAND:
                    bet[i] = True
                    anchor = level
                else:
                    anchor = min(anchor, level)

            # one case per 7-bar grid cell: the first bet on a choppy calm bar in the cell
            for cell_start in range(0, n, H):
                for i in range(cell_start, min(cell_start + H, n)):
                    if bet[i] and rt[i] == "choppy" and ra[i] == "calm":
                        if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                            ret = close[i + H] / close[i] - 1.0
                            cases.append((coin, ts.iloc[i].strftime("%Y-%m-%d"),
                                          float(fc[i]), 1 if fc[i] > 0 else -1, ret))
                        break
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    rows = [(c, day, f, s, s * (r - drift[c])) for (c, day, f, s, r) in cases if np.isfinite(drift.get(c, np.nan))]
    n_cases = len(rows)
    days = sorted(set(r[1] for r in rows))
    n_days = len(days)

    mean_um = None
    t_val = None
    if n_cases > 0:
        um = np.array([r[4] for r in rows])
        mean_um = float(um.mean())
        dev = um - mean_um
        per_day = pd.Series(dev).groupby(pd.Series([r[1] for r in rows])).sum().values
        G = len(per_day)
        if G > 1:
            var_mean = (G / (G - 1.0)) * np.sum(per_day ** 2) / (n_cases ** 2)
            if var_mean > 0:
                t_val = float(mean_um / np.sqrt(var_mean))

    diff = None
    if n_cases >= 2:
        srt = sorted(rows, key=lambda r: r[2], reverse=True)
        half = n_cases // 2
        top = np.array([r[4] for r in srt[:half]])
        bot = np.array([r[4] for r in srt[-half:]])
        diff = float(top.mean() - bot.mean())
    sup_pass = (diff is not None and diff > 0)

    reading = ("Cases are bets (forecast rise of >= 2 points from its lowest level on its side since the last bet, "
               "0 after a flat) on choppy-calm bars, the first one per 7-bar grid cell of each window, with a full "
               "7-bar return inside the window; drift is the coin's mean 7-bar return on the non-overlapping grid of "
               "all its windows; t is clustered by UTC day with a G/(G-1) correction; top and bottom halves are the "
               "n//2 cases with the largest and smallest forecast (the middle case dropped when n is odd); a minimum "
               "count not reached gives 'not observable' as the workflow requires.")

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided_by = (f"The plan's minimum of at least 30 cases on at least 20 distinct days is not reached "
                      f"({n_cases} cases on {n_days} days).")
    elif mean_um is not None and t_val is not None and mean_um > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided_by = ("Confirm: the mean unusual move is positive with t >= 2 and the top-half minus bottom-half "
                      "difference is above 0.")
    elif mean_um is not None and t_val is not None and mean_um < 0 and t_val <= -2:
        status = "rejected"
        decided_by = "Reject: the mean unusual move is negative with t <= -2."
    else:
        status = "inconclusive"
        if t_val is not None and t_val >= 2 and not sup_pass:
            decided_by = ("Inconclusive: t >= 2 but the top-half minus bottom-half difference is not above 0.")
        else:
            decided_by = "Inconclusive: t is between -2 and 2 (or not computable)."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": "mean unusual 7-bar move of the cases",
            "value": mean_um,
            "statistic": ({"name": "t of the mean, cases of one day taken together", "value": t_val}
                          if t_val is not None else None),
            "threshold": "confirm: mean > 0 with t >= 2 (and top-minus-bottom > 0); reject: mean < 0 with t <= -2",
        },
        "supporting_check": {
            "name": "top-half minus bottom-half mean unusual move (by forecast)",
            "value": diff,
            "passed": (bool(sup_pass) if diff is not None else None),
        },
        "counts": {"cases": int(n_cases), "distinct days": int(n_days)},
        "decided_by": decided_by,
        "reading": reading,
    }
