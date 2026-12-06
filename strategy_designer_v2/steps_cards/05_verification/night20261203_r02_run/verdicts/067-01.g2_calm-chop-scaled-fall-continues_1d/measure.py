import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    RAW = "debug_info.components.scaled_fall.last_history_value"

    def raw_from_prices(close, i, period=30, vol_period=30):
        # 30-day return / (std of last 30 daily returns * sqrt(30)), inside the window only
        if i < max(period, vol_period):
            return np.nan
        c = close
        ret = c[i] / c[i - period] - 1.0
        dr = c[i - vol_period + 1:i + 1] / c[i - vol_period:i] - 1.0
        sd = np.std(dr, ddof=1)
        if not np.isfinite(sd) or sd == 0:
            return np.nan
        return ret / (sd * np.sqrt(vol_period))

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(df), np.nan)
            for i in range(len(df)):
                if not np.isfinite(f[i]) or f[i] == 0:
                    continue
                n_active += 1
                r = raw[i]
                if not np.isfinite(r):
                    r = raw_from_prices(close, i)
                # situation: the 30-day swing-scaled move is a fall; expected side: short
                if np.isfinite(r) and r < 0 and f[i] < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean short-signed excess 7-bar forward return on short-forecast grid bars"
    threshold = "confirm: mean > 0 with t >= 2 and larger-|forecast| half beats smaller half; reject: mean < 0 with t <= -2"
    reading_base = ("Grid = positions 0,7,14,... of each window; coin mean 7-bar return = mean of all its grid forward "
                    "returns over all windows; value = mean over cases, t = ordinary t of the per-day sums of the "
                    "short-signed excess returns; supporting split: larger half = |forecast| > median, smaller half = "
                    "|forecast| <= median (check fails if a half is empty); too few cases gives 'not observable' per "
                    "the workflow rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the 30-day swing-scaled "
                           "return is a fall with a short forecast" if n_active > 0 else
                           "No bar has a non-zero forecast, so the config never takes the plan's short position on falls"),
            "reading": reading_base,
        }

    # ---------- 2. criterion ----------
    coin_grid = {}  # coin -> list of (fwd_ret, forecast, day)
    for coin, wins in bars.items():
        rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.strftime("%Y-%m-%d").to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append((c1 / c0 - 1.0, f[i], days[i]))
        coin_grid[coin] = rows

    cases = []  # (excess_short, |forecast|, day)
    for coin, rows in coin_grid.items():
        if not rows:
            continue
        mean_r = float(np.mean([r[0] for r in rows]))
        for r, fc, d in rows:
            if np.isfinite(fc) and fc < 0:
                cases.append((-(r - mean_r), abs(fc), d))

    n_cases = len(cases)
    day_sums = {}
    for x, a, d in cases:
        day_sums[d] = day_sums.get(d, 0.0) + x
    n_days = len(day_sums)
    counts = {"grid cases with a short forecast": int(n_cases), "distinct days": int(n_days)}

    value = float(np.mean([c[0] for c in cases])) if n_cases > 0 else None
    t = None
    if n_days >= 2:
        s = np.array(list(day_sums.values()), dtype=float)
        sd = np.std(s, ddof=1)
        if sd > 0:
            t = float(np.mean(s) / (sd / np.sqrt(n_days)))

    sup = None
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        absf = np.array([c[1] for c in cases])
        ex = np.array([c[0] for c in cases])
        med = float(np.median(absf))
        big = ex[absf > med]
        small = ex[absf <= med]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(np.mean(big) - np.mean(small))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False
    sup = {"name": "larger-|forecast| half mean minus smaller half mean", "value": sup_val, "passed": sup_pass}

    stat = {"name": "t of mean (cases summed per day)", "value": t} if t is not None else None
    main = {"name": main_name, "value": value, "statistic": stat, "threshold": threshold}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = "The plan's minimum of 30 grid cases with a short forecast on at least 30 distinct days is not reached."
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean short-signed excess 7-bar return is positive with t >= 2 and the larger-forecast half earns more."
    elif value < 0 and t <= -2:
        status = "rejected"
        decided = "Mean short-signed excess 7-bar return is negative with t <= -2: the coin rose more than usual after its falls."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the larger-forecast half does not earn more than the smaller half, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
