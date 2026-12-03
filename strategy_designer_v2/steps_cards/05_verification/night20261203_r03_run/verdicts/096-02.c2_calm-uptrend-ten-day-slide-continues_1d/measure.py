import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 15
    BAND = 2.0
    RAW_COL = "debug_info.components.scaled_fall.last_history_value"

    def recompute_raw(close):
        # Fallback only: 10-day return / mean |overlapping 10-day return| over the last 90 values (bar t included)
        r10 = close / close.shift(10) - 1.0
        base = r10.abs().rolling(90, min_periods=90).mean()
        out = r10 / base
        out[base == 0] = np.nan
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce")
            if RAW_COL in d.columns:
                raw = pd.to_numeric(d[RAW_COL], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            if raw[fc != 0].isna().any():
                raw = raw.fillna(recompute_raw(close))
            raw = raw.values
            active = fc != 0
            n_active += int(active.sum())
            situ = (raw <= -1.0) & (fc < 0)  # a fall of at least one usual 10-day move, short side
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean unusual 15-bar move per short case, short direction"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2"
    reading = ("A case is the first short bet (forecast magnitude rising >= 2 points from its lowest level since the last "
               "bet, reset to 0 after a flat or side change) in each 15-bar grid cell counted from each window's first row, "
               "with a full 15-bar forward return inside the window; normal drift is the coin's mean non-overlapping 15-bar "
               "return over all its windows; the t is the day-clustered t with a G/(G-1) correction; forecast size is |forecast| "
               "at the signal bar; the situation check counts an active bar as agreeing when the raw scaled 10-day return is <= -1 "
               "and the forecast is negative.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the scaled 10-day "
                           "return is at or below -1, so the config does not trade the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        # normal drift of the coin over all windows (non-overlapping 15-bar grid)
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            for p in range(0, len(d) - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            prepared.append(d)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for d in prepared:
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            side_prev = 0
            ref = 0.0
            seen_cells = set()
            for t in range(n):
                f = fc[t]
                side = int(np.sign(f))
                if side == 0:
                    side_prev = 0
                    ref = 0.0
                    continue
                if side != side_prev:
                    ref = 0.0
                    side_prev = side
                mag = abs(f)
                is_bet = False
                if mag - ref >= BAND:
                    is_bet = True
                    ref = mag
                else:
                    ref = min(ref, mag)
                if not is_bet or side != -1:
                    continue
                cell = t // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                ret = c1 / c0 - 1.0
                unusual = -(ret - drift)
                day = ts.iloc[t].floor("D") if pd.notna(ts.iloc[t]) else None
                case_rows.append({"coin": coin, "day": str(day), "unusual": unusual, "size": mag})

    n_cases = len(case_rows)
    n_days = len(set(r["day"] for r in case_rows)) if n_cases else 0
    counts = {"cases": int(n_cases), "separate days": int(n_days)}

    mean_u = None
    t_val = None
    rho = None
    if n_cases > 0:
        cdf = pd.DataFrame(case_rows)
        x = cdf["unusual"].values.astype(float)
        mean_u = float(np.mean(x))
        dev = cdf.assign(dev=x - mean_u).groupby("day")["dev"].sum().values
        G = len(dev)
        if G > 1:
            var = (G / (G - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = float(np.sqrt(var))
            t_val = float(mean_u / se) if se > 0 else None
        if n_cases > 2 and np.ptp(cdf["size"].values) > 0 and np.ptp(x) > 0:
            r, _ = stats.spearmanr(cdf["size"].values, x)
            rho = float(r) if np.isfinite(r) else None

    sc_passed = None if rho is None else bool(rho > 0)
    result = {
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day taken together", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "Spearman(|forecast| at signal, unusual move) > 0",
                             "value": rho, "passed": sc_passed},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < 30 or n_days < 30:
        result["status"] = "not observable"
        result["decided_by"] = (f"The plan needs at least 30 cases on at least 30 separate days; the record has "
                                f"{n_cases} cases on {n_days} days.")
        return result

    if t_val is not None and mean_u > 0 and t_val >= 2 and sc_passed is True:
        result["status"] = "confirmed"
        result["decided_by"] = "The mean unusual move is positive with t >= 2 and the Spearman correlation is above 0."
    elif t_val is not None and mean_u < 0 and t_val <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "The mean unusual move is negative with t <= -2: these falls rebound against the coin's normal drift."
    elif t_val is not None and t_val >= 2:
        result["status"] = "inconclusive"
        result["decided_by"] = "The t is 2 or more but the Spearman correlation is 0 or below (or undefined), which the plan calls inconclusive."
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."
    return result
