import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    RAW = "debug_info.components.deep_heavy_break.last_history_value"

    # ---------- 1. Situation check: close above the prior 6-bar high, long side ----------
    active_total = 0
    active_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            high = pd.to_numeric(df["high"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            prior_high = high.shift(1).rolling(6, min_periods=6).max()
            sit_price = close > prior_high
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                # Use the raw value where recorded, otherwise the prices
                sit = np.where(raw.notna(), raw > 0, sit_price)
            else:
                sit = sit_price.values
            sit = np.asarray(sit, dtype=bool)
            act = (fc != 0).values
            active_total += int(act.sum())
            active_agree += int((act & sit & (fc > 0).values).sum())

    agreement = float(active_agree / active_total) if active_total > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean excess 3-bar return of cases (return minus coin's normal 3-bar drift)"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": active_total},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long on bars where the close "
                           "clears the prior 6-bar high (agreement %s)." % (agreement,)),
            "reading": "Situation taken as the component's raw value > 0 where recorded, else close > max of the prior 6 highs in the window; expected side long.",
        }

    # ---------- 2. Criterion ----------
    case_rows = []   # (coin, ret, day)
    ord_rows = []    # (coin, ret)
    grid_rets = {}   # coin -> list of 3-bar returns on the grid

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            n = len(df)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values if RAW in df.columns
                   else np.full(n, np.nan))
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.strftime("%Y-%m-%d").values

            fwd = np.full(n, np.nan)
            if n > H:
                fwd[:n - H] = close[H:] / close[:n - H] - 1.0

            # Grid returns for the normal drift
            for p in range(0, n, H):
                if np.isfinite(fwd[p]):
                    grid_rets.setdefault(coin, []).append(fwd[p])

            # Bets: rise of forecast on the long side of at least BAND from its low since last bet
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND:
                    bet[i] = True
                    low = f
                else:
                    low = min(low, f)

            # Once per grid cell: first bet in the cell
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if idx:
                    i = idx[0]
                    if np.isfinite(fwd[i]):
                        case_rows.append((coin, fwd[i], days[i]))

            # Ordinary breakouts on grid bars
            for p in range(0, n, H):
                if np.isfinite(raw[p]) and raw[p] > 0 and fc[p] < BAND and np.isfinite(fwd[p]):
                    ord_rows.append((coin, fwd[p]))

    drift = {c: float(np.mean(v)) for c, v in grid_rets.items() if len(v) > 0}

    ex = np.array([r - drift.get(c, np.nan) for c, r, d in case_rows], dtype=float)
    dys = np.array([d for c, r, d in case_rows], dtype=object)
    ok = np.isfinite(ex)
    ex, dys = ex[ok], dys[ok]
    n_cases = int(len(ex))
    n_days = int(len(set(dys.tolist()))) if n_cases else 0

    ord_ex = np.array([r - drift.get(c, np.nan) for c, r in ord_rows], dtype=float)
    ord_ex = ord_ex[np.isfinite(ord_ex)]
    n_ord = int(len(ord_ex))

    mean_ex = float(np.mean(ex)) if n_cases else None
    t_val = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(ex - mean_ex).groupby(pd.Series(dys)).sum().values
        G = len(dev)
        se = np.sqrt((G / (G - 1.0)) * np.sum(dev ** 2)) / n_cases
        t_val = float(mean_ex / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases and n_ord:
        sup_val = float(mean_ex - np.mean(ord_ex))
        sup_pass = bool(sup_val > 0)
    elif n_cases:
        sup_pass = False

    counts = {"cases": n_cases, "distinct days": n_days, "ordinary breakouts": n_ord}

    if n_cases < 100 or n_days < 30:
        status = "not observable"
        decided = "The plan's minimum of 100 cases on at least 30 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days)
    elif t_val is not None and mean_ex > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean excess return is positive with t >= 2 and the cases beat ordinary breakouts."
    elif t_val is not None and mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean excess return is negative with t <= -2: deep, heavy breakouts give back over 12 hours."
    elif t_val is not None and mean_ex > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "A confirming t whose supporting check fails (cases do not beat ordinary breakouts)."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases of one day pooled", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "cases' mean excess 3-bar return minus ordinary breakouts' (raw > 0, forecast < 2, grid bars)",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first bar in each 3-bar grid cell (from each window's first row) where the forecast "
                    "rose >= 2 from its long-side low since the last bet (reset to 0 when flat), the normal drift is the "
                    "coin's mean grid 3-bar return over all windows, the day-pooled t uses summed deviations per UTC day "
                    "of the signal bar with a G/(G-1) correction, and the plan's minimum counts lead to 'not observable'."),
    }
