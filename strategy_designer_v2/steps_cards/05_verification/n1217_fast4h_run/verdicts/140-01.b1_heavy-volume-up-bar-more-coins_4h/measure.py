import numpy as np
import pandas as pd


def measure(bars):
    H = 6
    BAND = 2.0
    MIN_DAYS = 100
    LHV = "debug_info.components.heavy_volume.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    n_undetermined = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            vol = pd.to_numeric(df["volume"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            # 1-bar return, inside the window only
            ret1 = close / close.shift(1) - 1.0
            # volume over the mean of the 30 prior bars, inside the window
            prior_mean = vol.shift(1).rolling(30, min_periods=30).mean()
            ratio_px = vol / prior_mean
            # raw component value (log volume ratio) where recorded
            if LHV in df.columns:
                lhv = pd.to_numeric(df[LHV], errors="coerce")
                ratio_rec = np.exp(lhv)
            else:
                ratio_rec = pd.Series(np.nan, index=df.index)
            ratio = ratio_rec.where(ratio_rec.notna(), ratio_px)
            active = fc != 0
            for i in np.where(active.values)[0]:
                r1 = ret1.iloc[i]
                vr = ratio.iloc[i]
                if pd.isna(r1) or pd.isna(vr):
                    n_undetermined += 1
                    continue
                n_active += 1
                sit = (r1 > 0) and (vr >= 2.0 * (1 - 1e-9))
                if sit and fc.iloc[i] > 0:
                    n_agree += 1

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean excess 6-bar return per case (bet), net of the coin's normal 6-bar drift, before costs"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and slope on forecast > 0 with t >= 2; reject: mean t <= -2 or slope t <= -2"
    reading_base = (
        "Situation = close above the prior close in the same window and volume / mean of the 30 prior bars >= 2 "
        "(ratio taken as exp of the recorded log component where present, else recomputed from volumes), long side = "
        "forecast > 0, active bars whose situation cannot be computed (window start) left out of the agreement; "
        "a case is the first bet (forecast rise >= 2 from its lowest long level since the last bet, from 0 after flat) "
        "in each 6-bar grid cell of its window, its return taken from the signal bar's close over 6 bars inside the window, "
        "minus the coin's mean 6-bar return on the non-overlapping grid of all its windows; t's cluster by UTC day of the "
        "signal bar with a G/(G-1) correction; fewer than 100 days is reported as 'not observable' per the workflow."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are rising bars with volume at least 2x "
                           "its prior 30-bar mean and a positive (long) forecast, as the Fidelity's situation requires."
                           if n_active > 0 else "No active bar could be checked against the plan's situation."),
            "reading": reading_base,
        }

    # ---------- 2. Criterion ----------
    rows = []  # (excess, forecast, day)
    for coin, wins in bars.items():
        # coin's normal drift: mean 6-bar return on non-overlapping grid, all windows together
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            n = len(close)
            for p in range(0, n - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
            prepared.append((df, close))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))

        for df, close in prepared:
            n = len(close)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            ref = 0.0
            seen_cells = set()
            for i in range(n):
                f = fc[i]
                bet = False
                if f <= 0:
                    ref = 0.0
                else:
                    if f - ref >= BAND - 1e-12:
                        bet = True
                        ref = f
                    else:
                        ref = min(ref, f)
                if not bet:
                    continue
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                a, b = close[i], close[i + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                excess = (b / a - 1.0) - drift
                rows.append((excess, f, ts.iloc[i].strftime("%Y-%m-%d")))

    n_cases = len(rows)
    days = sorted(set(r[2] for r in rows))
    n_days = len(days)
    counts = {"distinct days with cases": int(n_days), "cases": int(n_cases)}

    mean_val = None
    t_mean = None
    slope = None
    t_slope = None
    if n_cases >= 3 and n_days >= 2:
        y = np.array([r[0] for r in rows], dtype=float)
        x = np.array([r[1] for r in rows], dtype=float)
        d = np.array([r[2] for r in rows])
        G = n_days
        corr = G / (G - 1.0)
        mean_val = float(y.mean())
        dev = y - mean_val
        s = pd.Series(dev).groupby(d).sum().values
        var_mean = corr * np.sum(s ** 2) / (n_cases ** 2)
        t_mean = float(mean_val / np.sqrt(var_mean)) if var_mean > 0 else None

        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            bread = np.linalg.inv(XtX)
            beta = bread @ X.T @ y
            u = y - X @ beta
            sc = pd.DataFrame(X * u[:, None]).groupby(d).sum().values
            meat = sc.T @ sc
            V = corr * bread @ meat @ bread
            slope = float(beta[1])
            se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
            t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None

    sup_passed = None
    if slope is not None and t_slope is not None:
        sup_passed = bool(slope > 0 and t_slope >= 2)

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, fewer than the 100 the plan requires."
    elif t_mean is None:
        status = "inconclusive"
        decided = "The mean's t could not be computed, so neither the confirm nor the reject rule is met."
    elif (t_mean <= -2) or (t_slope is not None and t_slope <= -2):
        status = "rejected"
        decided = "Reject rule: the mean excess return has t <= -2 or the slope on forecast size has t <= -2."
    elif mean_val > 0 and t_mean >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "Confirm rule: positive mean excess return with t >= 2 and positive slope on forecast size with t >= 2."
        else:
            status = "inconclusive"
            decided = "The mean excess return meets the confirm rule but the slope on forecast size does not reach t >= 2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the mean excess return is neither positive with t >= 2 nor has t <= -2, and the slope t is above -2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": t_mean} if t_mean is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "OLS slope of excess return on forecast, t clustered by day",
            "value": slope,
            "passed": sup_passed,
            "t": t_slope,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
