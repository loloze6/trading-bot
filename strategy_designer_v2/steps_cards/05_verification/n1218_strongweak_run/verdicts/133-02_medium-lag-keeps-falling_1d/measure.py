import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 14
    BAND = 2.0
    RAW_COL = "debug_info.components.lag.last_history_value"

    def _raw_from_prices(df):
        # The component recomputed from prices: the coin's 14-bar log move minus the mean 14-bar log move of
        # the run's coins (the coin included). Computed inside one window only.
        c = pd.to_numeric(df["close"], errors="coerce")
        moves = [np.log(c / c.shift(H))]
        k = 1
        while f"other_close_{k}" in df.columns:
            oc = pd.to_numeric(df[f"other_close_{k}"], errors="coerce")
            moves.append(np.log(oc / oc.shift(H)))
            k += 1
        own = moves[0]
        mkt = pd.concat(moves, axis=1).mean(axis=1, skipna=True)
        return own - mkt

    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW_COL in df.columns:
                raw = pd.to_numeric(df[RAW_COL], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            raw = raw.where(raw.notna(), _raw_from_prices(df))
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            # Situation: the coin lags its market (raw < 0); expected side: short (forecast < 0).
            agree = active & (raw < 0) & (f < 0)
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in the situation on the short side": n_agree},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars where the coin's "
                           "14-day log move is below the market's (the plan's situation); "
                           + ("no bar has a non-zero forecast." if n_active == 0
                              else f"agreement {agreement:.3f}.")),
            "reading": "The situation is the raw component (coin's 14-day log move minus the market's) below 0, "
                       "recomputed from prices where unrecorded, and the expected side is short.",
        }

    # ---------------- 2. Normal drift per coin (grid 0, 14, 28, ... of each window) ----------------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(c)
            for p in range(0, n, H):
                if p + H < n and np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------------- 3. Cases (short bets) and supporting-check rows ----------------
    case_vals = []
    case_days = []
    reg_x = []
    reg_y = []
    for coin, wins in bars.items():
        d = drift.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)

            # Short bets: a fall of the forecast on the short side of at least BAND points, measured from its
            # highest (least negative) level on that side since its last bet (from 0 after flat / long).
            signal = np.zeros(n, dtype=bool)
            ref = 0.0
            prev_short = False
            for i in range(n):
                fi = f[i]
                if not np.isfinite(fi) or fi >= 0:
                    ref = 0.0
                    prev_short = False
                    continue
                if not prev_short:
                    ref = 0.0
                prev_short = True
                if ref - fi >= BAND:
                    signal[i] = True
                    ref = fi
                else:
                    ref = max(ref, fi)

            # One case per 14-bar grid cell: the first signal in the cell.
            for start in range(0, n, H):
                idx = np.where(signal[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n or not np.isfinite(d):
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                case_vals.append(-(r - d))  # short side: a fall counts positive
                case_days.append(ts.iloc[t].floor("D"))

            # Supporting check rows: grid bars with forecast < 0.
            for p in range(0, n, H):
                if p + H >= n or not np.isfinite(d):
                    continue
                if not (np.isfinite(f[p]) and f[p] < 0):
                    continue
                if not (np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0):
                    continue
                reg_x.append(float(f[p]))
                reg_y.append(c[p + H] / c[p] - 1.0 - d)

    n_cases = len(case_vals)
    n_days = len(set(case_days))

    mean_val = float(np.mean(case_vals)) if n_cases > 0 else None
    t_val = None
    if n_cases > 0 and n_days >= 2:
        s = pd.Series(np.asarray(case_vals) - mean_val, index=pd.Index(case_days))
        day_sums = s.groupby(level=0).sum().to_numpy()
        D = len(day_sums)
        se = np.sqrt(D / (D - 1) * np.sum(day_sums ** 2)) / n_cases
        if se > 0:
            t_val = float(mean_val / se)

    slope = None
    if len(reg_x) >= 3 and np.std(reg_x) > 0:
        slope = float(stats.linregress(np.asarray(reg_x), np.asarray(reg_y)).slope)
    check_passed = None if slope is None else bool(slope > 0)

    main = {
        "name": "mean unusual move per short case over 14 bars (short side)",
        "value": mean_val,
        "statistic": {"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2",
    }
    support = {
        "name": "slope of 14-bar return minus drift on forecast, grid bars with forecast < 0",
        "value": slope,
        "passed": check_passed,
    }
    counts = {"distinct days with cases": n_days, "cases": n_cases, "grid bars in the regression": len(reg_x)}
    reading = ("A short bet is a fall of the forecast of at least 2 points from its highest negative level since "
               "the last bet (from 0 after a flat), the first per 14-bar grid cell, cases whose 14 bars run past "
               "the window's end are dropped, the drift is each coin's mean 14-bar grid return over all its windows, "
               "the day-clustered t uses a D/(D-1) correction, and the plan's 30-day minimum maps to 'not observable'.")

    if n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main,
            "supporting_check": support,
            "counts": counts,
            "decided_by": f"Only {n_days} distinct days with cases, below the plan's minimum of 30.",
            "reading": reading,
        }

    if t_val is not None and mean_val > 0 and t_val >= 2 and check_passed is True:
        status = "confirmed"
        decided = "The mean unusual move is above 0 with t >= 2 and the slope is positive (confirm rule)."
    elif t_val is not None and mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2: lagging coins rose more than their drift (reject rule)."
    elif t_val is not None and t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the slope is not positive (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
