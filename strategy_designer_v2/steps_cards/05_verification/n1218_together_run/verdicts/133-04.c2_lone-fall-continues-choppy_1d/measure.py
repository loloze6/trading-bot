import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    TOL = 1e-12

    def col(df, name):
        if name in df.columns:
            return pd.to_numeric(df[name], errors="coerce")
        return pd.Series(np.nan, index=df.index)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = col(df, "close")
            fc = col(df, "forecast").fillna(0.0)

            # coin's 3-day return: recorded raw value, else recomputed inside the window
            fall_rec = col(df, "debug_info.components.coin_fall.last_history_value")
            fall_calc = close / close.shift(H) - 1.0
            fall3 = fall_rec.where(fall_rec.notna(), fall_calc)

            # other coins' 3-day down share: recorded (centred = share - 0.5), else recomputed
            lone_rec = col(df, "debug_info.components.lone_fall.last_history_value")
            down = pd.Series(0.0, index=df.index)
            valid = pd.Series(0.0, index=df.index)
            for k in range(1, 50):
                name = "other_close_%d" % k
                if name not in df.columns:
                    continue
                oc = col(df, name)
                r = oc / oc.shift(H) - 1.0
                ok = r.notna()
                valid += ok.astype(float)
                down += (ok & (r < 0)).astype(float)
            share_calc = (down / valid.replace(0.0, np.nan)) - 0.5
            centred = lone_rec.where(lone_rec.notna(), share_calc)

            situation = (fall3 < 0) & (centred <= 0 + TOL)
            situation = situation.fillna(False).astype(bool)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual 3-bar move of short cases (signed short)"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2"
    reading = ("Cases are short bets (forecast rising in size by at least 2 points from its low on the short side since the last bet), "
               "the first per 3-bar grid cell of each window, kept only on bars whose recorded regime_trend is 'choppy'; "
               "the day-clustered t sums the cases' deviations from the mean per UTC day; the supporting check splits at the median "
               "absolute forecast with the larger half strictly above it; the plan's 30 independent case-days minimum is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent case-days": None},
            "decided_by": ("Fewer than 90% of active bars are bars where the coin's 3-day return is below 0 and the other coins' "
                           "3-day down share is at most 0.5 with a short forecast (agreement %s)." %
                           ("n/a" if agreement is None else "%.3f" % agreement)),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    cases = []  # (coin, day, unusual, abs_forecast)
    for coin, wins in bars.items():
        # coin's normal 3-bar drift: non-overlapping grid returns over all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = col(df.reset_index(drop=True), "close").values
            for g in range(0, len(close) - H, H):
                a, b = close[g], close[g + H]
                if np.isfinite(a) and np.isfinite(b) and a != 0:
                    grid_rets.append(b / a - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = col(df, "close").values
            fc = col(df, "forecast").fillna(0.0).values
            trend = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array(["unknown"] * len(df))
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)

            # bets on the short side
            trough = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f < 0:
                    mag = -f
                    if mag - trough >= BAND - TOL:
                        bet[i] = True
                        trough = mag
                    else:
                        trough = min(trough, mag)
                else:
                    trough = 0.0

            seen_cells = set()
            for i in range(n):
                if not bet[i]:
                    continue
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if trend[i] != "choppy":
                    continue
                if i + H >= n:
                    continue
                a, b = close[i], close[i + H]
                if not (np.isfinite(a) and np.isfinite(b)) or a == 0:
                    continue
                ret = b / a - 1.0
                unusual = -(ret - drift)
                cases.append((coin, ts.iloc[i].normalize(), unusual, abs(fc[i])))

    n_cases = len(cases)
    days = sorted(set(c[1] for c in cases))
    n_days = len(days)

    mean_u = None
    t_val = None
    if n_cases > 0:
        u = np.array([c[2] for c in cases], dtype=float)
        mean_u = float(u.mean())
        dev = u - mean_u
        day_sum = {}
        for c, d in zip(cases, dev):
            day_sum[c[1]] = day_sum.get(c[1], 0.0) + d
        S = np.array(list(day_sum.values()), dtype=float)
        G = len(S)
        if G > 1:
            var = (S ** 2).sum() / (n_cases ** 2) * (G / (G - 1.0))
            if var > 0:
                t_val = float(mean_u / np.sqrt(var))

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        af = np.array([c[3] for c in cases], dtype=float)
        u = np.array([c[2] for c in cases], dtype=float)
        med = np.median(af)
        big = u[af > med]
        small = u[af <= med]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"independent case-days": int(n_days), "cases": int(n_cases)}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than the plan's 30 independent case-days (%d)." % n_days
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither confirm nor reject rule is met."
    elif mean_u > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 and the graded-size check is above 0."
        else:
            status = "inconclusive"
            decided = "The mean unusual move is positive with t >= 2 but the graded-size check is not above 0."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": ({"name": "t of the mean, cases of one day taken together", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean unusual move, larger half minus smaller half by |forecast|",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
