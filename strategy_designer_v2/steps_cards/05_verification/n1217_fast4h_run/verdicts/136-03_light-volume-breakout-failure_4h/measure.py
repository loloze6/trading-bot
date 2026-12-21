import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    LHV = "debug_info.components.light_vol.last_history_value"

    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    n_active_unverifiable = 0

    # per-coin data for the criterion
    coin_frames = {}

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True).copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            close = d["close"].astype(float)
            high = d["high"].astype(float)
            vol = d["volume"].astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)

            # breakout: close above highest high of the 6 prior bars (inside window)
            prior_high = high.rolling(6, min_periods=6).max().shift(1)
            brk = close > prior_high
            brk_known = prior_high.notna()

            # light volume: volume / mean of 30 prior bars < 1
            prior_vol = vol.rolling(30, min_periods=30).mean().shift(1)
            vrat_px = vol / prior_vol
            if LHV in d.columns:
                lhv = pd.to_numeric(d[LHV], errors="coerce")
                vrat = (lhv + 1.0).where(lhv.notna(), vrat_px)
            else:
                vrat = vrat_px
            light = vrat < 1.0
            light_known = vrat.notna()

            situation = brk & light
            known = brk_known & light_known

            active = fc != 0
            n_active += int(active.sum())
            n_active_unverifiable += int((active & ~known).sum())
            ok = active & known & situation & (fc < 0)
            n_agree += int(ok.sum())

            coin_frames.setdefault(coin, []).append((w, d, close, fc))

    denom = n_active - n_active_unverifiable
    agreement = (n_agree / denom) if denom > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean 3-bar short-direction move net of coin drift, per bet case"
    thr = "confirm: mean > 0 with day-pooled t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading = ("Situation recomputed per window from prices (close > max high of 6 prior bars) and from "
               "light_vol's last_history_value (+1 < 1, prices where missing), active bars whose prior history "
               "is not in the window are left out of the agreement; cases are short-side bets (forecast rise of "
               ">= 2 points from its lowest level on that side since its last bet), the first one in each 3-bar grid "
               "cell of its window; days for pooling are the UTC dates of the signal bar's timestamp, with a "
               "D/(D-1) clustered standard error; size is |forecast|; fewer than 100 cases is 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": 0, "active_bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are light-volume closes above the "
                           "prior 6-bar high with a short forecast, so the config does not do what the Fidelity says."),
            "reading": reading,
        }

    # ---------------- criterion ----------------
    moves, sizes, days = [], [], []
    for coin, items in coin_frames.items():
        # coin's normal 3-bar drift over all windows, non-overlapping grid
        grid_rets = []
        for w, d, close, fc in items:
            c = close.values
            for p in range(0, len(c) - H, H):
                if c[p] > 0 and np.isfinite(c[p]) and np.isfinite(c[p + H]):
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, d, close, fc in items:
            f = fc.values
            c = close.values
            ts = d["timestamp"]
            side = 0
            ref = 0.0
            bet_bars = []
            for i in range(len(f)):
                s = int(np.sign(f[i]))
                if s == 0:
                    side, ref = 0, 0.0
                    continue
                if s != side:
                    side, ref = s, 0.0
                a = abs(f[i])
                if a - ref >= BAND:
                    if s < 0:
                        bet_bars.append(i)
                    ref = a
                else:
                    ref = min(ref, a)
            seen_cells = set()
            for i in bet_bars:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= len(c):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                moves.append(-(r - drift))
                sizes.append(abs(f[i]))
                days.append(ts.iloc[i].strftime("%Y-%m-%d"))

    n = len(moves)
    n_days = len(set(days))
    counts = {"cases": n, "days": n_days}

    if n < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": float(np.mean(moves)) if n else None,
                             "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The plan needs at least 100 cases across coins and windows; only {n} were found.",
            "reading": reading,
        }

    x = np.asarray(moves, dtype=float)
    sz = np.asarray(sizes, dtype=float)
    mean = float(x.mean())
    dev = pd.Series(x - mean).groupby(pd.Series(days)).sum().values
    D = len(dev)
    if D > 1:
        var_mean = (D / (D - 1)) * float(np.sum(dev ** 2)) / (n ** 2)
        se = np.sqrt(var_mean)
        t = float(mean / se) if se > 0 else 0.0
    else:
        t = 0.0

    if np.var(sz) > 0:
        slope = float(np.polyfit(sz, x, 1)[0])
    else:
        slope = None
    slope_ok = bool(slope is not None and slope > 0)

    if mean > 0 and t >= 2 and slope_ok:
        status = "confirmed"
        decided = "The mean short-direction move is above 0 with t >= 2 and the slope on forecast size is positive."
    elif mean < 0 and t <= -2:
        status = "rejected"
        decided = "The mean short-direction move is below 0 with t <= -2: light-volume breakouts keep rising beyond drift."
    elif mean > 0 and t >= 2 and not slope_ok:
        status = "inconclusive"
        decided = "The mean meets the confirm rule but the slope on forecast size is not positive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": {"name": "t of the mean, cases of one day pooled", "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "slope of short-direction move on |forecast|", "value": slope,
                             "passed": slope_ok},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
