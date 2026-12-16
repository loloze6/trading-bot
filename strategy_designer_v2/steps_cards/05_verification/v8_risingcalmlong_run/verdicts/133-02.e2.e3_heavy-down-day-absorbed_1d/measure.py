import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    FC = "forecast"

    # ---------- 1. Situation check: active bars must be down days (close < prior close), long ----------
    n_active_checked = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            f = pd.to_numeric(d[FC], errors="coerce").fillna(0.0)
            prev = close.shift(1)  # inside the window only
            active = (f != 0) & prev.notna() & close.notna()
            down = close < prev
            n_active_checked += int(active.sum())
            n_agree += int((active & down & (f > 0)).sum())

    agreement = (n_agree / n_active_checked) if n_active_checked > 0 else None
    passed = agreement is not None and agreement >= 0.90

    reading = (
        "The down day is close below the prior close inside the same window, and active bars on a window's first row "
        "(no prior close in the record) are left out of the check; a case is a forecast rise of at least 2 points on "
        "the long side from its lowest level since the last bet (from 0 after a flat) on a rising-calm bar, the first "
        "such bet per cell of a 3-bar grid counted from each window's first row; the coin's mean 3-bar return is taken "
        "on the non-overlapping grid of all its windows; the t sums the deviations per UTC day "
        "(cluster-robust, with a G/(G-1) correction); the slope is OLS of the unusual move on the entry forecast."
    )

    main_name = "mean unusual 3-bar move of long bets in rising calm (return minus coin's mean 3-bar return)"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 100 cases and 60 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": (
                "Fewer than 90 % of the active bars are down days (close below the prior close) with a long forecast, "
                "so the config does not trade the plan's situation on its side."
            ),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    case_rows = []  # (coin, day, ret, forecast)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)
        drift[coin] = float(np.mean(grid_rets)) if len(grid_rets) > 0 else np.nan

    for coin, wins in bars.items():
        mu = drift.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            f = pd.to_numeric(d[FC], errors="coerce").fillna(0.0).values
            trend = d["regime_trend"].astype(str).values
            agit = d["regime_agitation"].astype(str).values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)

            low = 0.0
            prev_f = 0.0
            used_cells = set()
            for i in range(n):
                fi = f[i]
                bet = False
                if fi > 0:
                    if prev_f <= 0:
                        low = 0.0
                    if fi - low >= BAND:
                        bet = True
                        low = fi
                    else:
                        low = min(low, fi)
                else:
                    low = 0.0
                prev_f = fi

                if not bet:
                    continue
                if not (trend[i] == "rising" and agit[i] == "calm"):
                    continue
                cell = i // H
                if cell in used_cells:
                    continue
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                if pd.isna(ts.iloc[i]):
                    continue
                used_cells.add(cell)
                ret = c1 / c0 - 1.0
                case_rows.append((coin, ts.iloc[i].normalize(), ret - mu, float(fi)))

    n_cases = len(case_rows)
    days = pd.Series([r[1] for r in case_rows]) if n_cases else pd.Series([], dtype="datetime64[ns, UTC]")
    n_days = int(days.nunique()) if n_cases else 0
    counts = {"cases": int(n_cases), "distinct days": n_days}

    mean_u = None
    t_val = None
    slope = None
    if n_cases > 0:
        u = np.array([r[2] for r in case_rows], dtype=float)
        fx = np.array([r[3] for r in case_rows], dtype=float)
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby(days.values).sum()
        G = len(dev)
        if G > 1:
            var = float((dev.values ** 2).sum()) / (n_cases ** 2) * G / (G - 1)
            se = np.sqrt(var)
            t_val = float(mean_u / se) if se > 0 else None
        if n_cases > 1 and np.std(fx) > 0:
            slope = float(stats.linregress(fx, u).slope)

    sup = {
        "name": "OLS slope of unusual 3-bar move on entry forecast",
        "value": slope,
        "passed": None if slope is None else bool(slope > 0),
    }
    main = {
        "name": main_name,
        "value": mean_u,
        "statistic": None if t_val is None else {"name": "t of the mean, cases of one day taken together", "value": t_val},
        "threshold": threshold,
    }

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = f"The plan's minimum counts are not reached: {n_cases} cases (minimum 100) and {n_days} distinct days (minimum 60)."
    elif t_val is None or mean_u is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2:
        if slope is not None and slope > 0:
            status = "confirmed"
            decided = "The mean unusual 3-bar move is above 0 with t >= 2 and the slope on the forecast is above 0."
        else:
            status = "inconclusive"
            decided = "The mean unusual 3-bar move is above 0 with t >= 2 but the slope on the forecast is at or below 0."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual 3-bar move is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual 3-bar move is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
