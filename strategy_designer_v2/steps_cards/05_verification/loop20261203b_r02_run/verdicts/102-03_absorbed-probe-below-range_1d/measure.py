import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    PERIOD = 20
    MIN_CASES = 30
    EPS = 1e-12

    # ---------- 1. Situation check ----------
    n_active_checked = 0
    n_agree = 0
    n_active_unverifiable = 0

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            low = df["low"].astype(float)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            prior_min = low.shift(1).rolling(PERIOD, min_periods=PERIOD).min()
            situation = (low < prior_min - EPS) & (close >= prior_min - EPS)
            active = fc != 0
            verifiable = prior_min.notna()
            n_active_unverifiable += int((active & ~verifiable).sum())
            act_v = active & verifiable
            n_active_checked += int(act_v.sum())
            n_agree += int((act_v & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active_checked) if n_active_checked > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading_check = ("situation computed from prices as low below the min low of the 20 prior bars of the same window "
                     "with close at or above it, long side = forecast > 0; active bars in a window's first 20 rows "
                     "(no 20 prior bars) are left out of the agreement share")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {
                "name": "mean unusual 3-bar move per signal case",
                "value": None,
                "statistic": None,
                "threshold": "confirm: mean > 0 with t >= 2 (day-clustered); reject: mean < 0 with t <= -2",
            },
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active_checked),
                       "active bars agreeing": int(n_agree)},
            "decided_by": ("Only {:.1%} of the active bars are pierce-and-reclaim days (low under the prior 20-day "
                           "lowest low, close back at or above it) with a long forecast, below the 90 % needed: "
                           "the config's forecast does not follow the plan's situation.").format(agreement),
            "reading": reading_check,
        }

    # ---------- 2. Criterion ----------
    case_moves = []
    case_fc = []
    case_days = []

    for coin, wins in bars.items():
        # coin's mean 3-bar return over all its windows, non-overlapping grid
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).to_numpy()
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)

            # bets: rise of the forecast on the long side of at least the band,
            # from its lowest level on that side since the last bet (0 after a flat)
            ref = 0.0
            signals = []
            for i in range(len(fc)):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND - 1e-9:
                    signals.append(i)
                    ref = f
                else:
                    ref = min(ref, f)

            used_cells = set()
            for i in signals:
                cell = i // H
                if cell in used_cells:
                    continue
                used_cells.add(cell)
                if i + H >= len(c):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                move = c[i + H] / c[i] - 1.0 - drift
                case_moves.append(move)
                case_fc.append(float(fc[i]))
                case_days.append(ts.iloc[i].strftime("%Y-%m-%d"))

    n_cases = len(case_moves)
    n_days = len(set(case_days))
    counts = {"cases (signal days)": int(n_cases), "distinct days of the cases": int(n_days)}

    reading = (reading_check + "; a case is a bet bar (forecast rise >= 2 from its low since the last bet) kept once "
               "per 3-bar grid cell of its window, the t clusters cases by UTC date (deviations summed per day), "
               "the 30-case minimum is applied to the number of cases, and the median split puts forecasts above "
               "the median in the upper half and the rest in the lower half.")

    main = {
        "name": "mean unusual 3-bar move per signal case",
        "value": None,
        "statistic": None,
        "threshold": "confirm: mean > 0 with t >= 2 (day-clustered) and supporting check passes; "
                     "reject: mean < 0 with t <= -2",
    }

    moves = np.array(case_moves, dtype=float)
    fcs = np.array(case_fc, dtype=float)
    t_val = None
    mean_move = None
    if n_cases > 0:
        mean_move = float(moves.mean())
        main["value"] = mean_move
        dev = pd.Series(moves - mean_move).groupby(pd.Series(case_days)).sum().to_numpy()
        G = len(dev)
        if G > 1:
            var = (dev ** 2).sum() * G / (G - 1) / (n_cases ** 2)
            se = float(np.sqrt(var))
            if se > 0:
                t_val = float(mean_move / se)
        main["statistic"] = {"name": "t of the mean, cases of one day summed",
                             "value": t_val}

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = float(np.median(fcs))
        up = moves[fcs > med]
        lo = moves[fcs <= med]
        if len(up) > 0 and len(lo) > 0:
            sup_val = float(up.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False
    supporting = {"name": "upper-half minus lower-half mean unusual move (median forecast split)",
                  "value": sup_val, "passed": sup_pass}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 30 cases (signal days): {} cases, below the plan's minimum.".format(n_cases)
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed (too few distinct days or zero spread)."
    elif mean_move > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: mean unusual move above 0 with t >= 2, and the upper half beats the lower half."
    elif mean_move < 0 and t_val <= -2:
        status = "rejected"
        decided = "Reject rule met: mean unusual move below 0 with t <= -2."
    elif mean_move > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: a confirming t with a failed supporting check."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
