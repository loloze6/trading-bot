import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_DAYS = 30
    THRESH = 1.0
    col_up = "debug_info.components.ats_up.last_history_value"
    col_dn = "debug_info.components.ats_down.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            prev = close.shift(1)
            if "open" in df.columns:
                prev = prev.fillna(df["open"].astype(float))
            move = close / prev - 1.0

            raw = pd.Series(np.nan, index=df.index)
            if col_up in df.columns:
                raw = raw.fillna(pd.to_numeric(df[col_up], errors="coerce"))
            if col_dn in df.columns:
                raw = raw.fillna(pd.to_numeric(df[col_dn], errors="coerce"))
            if "trade_count" in df.columns:
                tc = pd.to_numeric(df["trade_count"], errors="coerce").replace(0, np.nan)
                ats = df["volume"].astype(float) / tc
                base = ats.rolling(30, min_periods=30).mean()
                raw = raw.fillna(ats / base - 1.0)

            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            active = f != 0
            n_active += int(active.sum())
            expected_side = np.sign(move)
            ok = active & (raw >= THRESH) & (expected_side != 0) & (np.sign(f) == expected_side)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean directional 5-bar return minus normal drift per bet case"
    main_thr = "confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2"
    sup_name = "OLS slope of directional unusual 5-bar return on |forecast| at signal bar"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"distinct days carrying cases": None},
            "decided_by": "Fewer than 90% of non-zero forecast bars are days with average-trade-size excess >= 1.0 "
                          "with the forecast on the side of that day's move, as the Fidelity's situation and outcome require.",
            "reading": "The raw excess is read from the recorded ats_up/ats_down values (recomputed from volume/trade_count only where absent) and the day's move is close over previous close (the bar's open on a window's first bar).",
        }

    # ---------- 2. criterion ----------
    cases = []  # (date, coin, unusual, absf)
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 5-bar returns over all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).to_numpy()
            for i in range(0, len(c) - H, H):
                if c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).to_numpy()
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            side = 0
            ref = 0.0
            taken_cells = set()
            for i in range(len(df)):
                fi = f[i]
                s = int(np.sign(fi))
                if s == 0:
                    side, ref = 0, 0.0
                    continue
                if s != side:
                    side, ref = s, 0.0
                m = abs(fi)
                if m - ref >= BAND:
                    ref = m
                    cell = i // H
                    if cell in taken_cells:
                        continue
                    taken_cells.add(cell)
                    if i + H < len(df) and c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                        r = c[i + H] / c[i] - 1.0
                        u = s * (r - drift)
                        cases.append((ts.iloc[i].date(), coin, float(u), float(m)))
                else:
                    ref = min(ref, m)

    n_cases = len(cases)
    days = sorted(set(x[0] for x in cases))
    n_days = len(days)
    counts = {"distinct days carrying cases": int(n_days), "cases": int(n_cases)}

    mean_u = None
    t_val = None
    slope = None
    if n_cases > 0:
        u = np.array([x[2] for x in cases])
        a = np.array([x[3] for x in cases])
        mean_u = float(u.mean())
        dev = u - mean_u
        day_sum = pd.Series(dev).groupby([x[0] for x in cases]).sum().to_numpy()
        G = len(day_sum)
        if G > 1:
            se = np.sqrt((G / (G - 1)) * np.sum(day_sum ** 2)) / n_cases
            t_val = float(mean_u / se) if se > 0 else None
        if n_cases >= 3 and np.std(a) > 0:
            slope = float(stats.linregress(a, u).slope)

    sup_pass = None if slope is None else bool(slope > 0)
    main = {"name": main_name, "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed", "value": t_val},
            "threshold": main_thr}
    sup = {"name": sup_name, "value": slope, "passed": sup_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than 30 distinct days carry cases ({n_days}), all coins together."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean unusual return is above 0 with t >= 2 and the slope on |forecast| is above 0."
        else:
            status = "inconclusive"
            decided = "The main measure confirms (mean > 0, t >= 2) but the slope on |forecast| is 0 or below."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual return is below 0 with t <= -2: moves on large trades reverse."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": "A case is the first bet (forecast rise of >= 2 points on its side from its low since the last bet) in each 5-bar cell counted from each window's first row, the drift is the coin's mean non-overlapping 5-bar return over all its windows, and the t uses day-summed deviations with a G/(G-1) correction.",
    }
