import json
import numpy as np
import pandas as pd

HORIZON = 10
DONCH = 20
COMP_ID = "range_pos"
MIN_CASES = 100
MIN_DAYS = 50
T_CONF = 2.0


def _parse_comp(cell):
    if cell is None:
        return np.nan
    if isinstance(cell, float) and np.isnan(cell):
        return np.nan
    d = cell
    if isinstance(cell, str):
        try:
            d = json.loads(cell)
        except Exception:
            return np.nan
    if not isinstance(d, dict):
        return np.nan
    c = d.get(COMP_ID)
    if not isinstance(c, dict):
        return np.nan
    v = c.get("last_history_value")
    try:
        return float(v)
    except Exception:
        return np.nan


def _raw_position(df):
    """Raw range position from the record; if missing, rebuilt from prices inside the window."""
    col = "debug_info.components.%s.last_history_value" % COMP_ID
    if col in df.columns:
        raw = pd.to_numeric(df[col], errors="coerce")
    elif "debug_info.components" in df.columns:
        raw = df["debug_info.components"].apply(_parse_comp).astype(float)
    else:
        raw = pd.Series(np.nan, index=df.index)
    high = pd.to_numeric(df["high"], errors="coerce")
    low = pd.to_numeric(df["low"], errors="coerce")
    close = pd.to_numeric(df["close"], errors="coerce")
    hh = high.rolling(DONCH, min_periods=DONCH).max()
    ll = low.rolling(DONCH, min_periods=DONCH).min()
    rng = (hh - ll).replace(0, np.nan)
    rebuilt = 2.0 * (close - ll) / rng - 1.0
    return raw.where(raw.notna(), rebuilt)


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            pos = _raw_position(df)
            active = fc != 0
            n_active += int(active.sum())
            expected = np.sign(pos)
            agree = active & pos.notna() & (expected != 0) & (np.sign(fc) == expected)
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90

    main_name = "mean of forecast/10 x (10-bar return - coin's mean 10-bar return), day-summed, on the 10-bar grid"
    threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; else inconclusive; minimum 100 grid cases on 50 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast have the forecast's sign equal to the side "
                           "of the close in its 20-day high-low range (long above mid-range, short below), as the plan's situation requires."
                           if n_active > 0 else "The record has no bar with a nonzero forecast, so the plan's situation is never traded."),
            "reading": "The situation's side is the sign of the raw 20-day range position (recorded last_history_value, or rebuilt from the window's highs, lows and close when not recorded); the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, HORIZON):
                j = i + HORIZON
                if j >= n:
                    break
                c0, c1 = close[i], close[j]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid.append((r, fc[i], ts.iloc[i]))
        if not coin_grid:
            continue
        mean_r = float(np.mean([g[0] for g in coin_grid]))
        for r, f, t in coin_grid:
            if np.isfinite(f) and f != 0:
                rows.append({"day": t.floor("D"), "val": (f / 10.0) * (r - mean_r)})

    n_cases = len(rows)
    if n_cases > 0:
        daily = pd.DataFrame(rows).groupby("day")["val"].sum()
    else:
        daily = pd.Series(dtype=float)
    n_days = int(len(daily))
    counts = {"grid cases": n_cases, "distinct days": n_days}

    mean = float(daily.mean()) if n_days > 0 else None
    tval = None
    if n_days > 1:
        sd = float(daily.std(ddof=1))
        if sd > 0:
            tval = float(mean / (sd / np.sqrt(n_days)))

    reading = ("Cases are grid bars (positions 0, 10, 20, ... of each window, with the 10-bar return inside the window) with a nonzero forecast; "
               "the coin's mean 10-bar return is the mean over that same grid across all its windows; the mean and its ordinary t are taken over the day-summed values; "
               "a count below the plan's minimum is reported as 'not observable' per the workflow.")

    mm = {"name": main_name, "value": mean,
          "statistic": ({"name": "t of the mean (day-summed)", "value": tval} if tval is not None else None),
          "threshold": threshold}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = "The plan's minimum of 100 grid cases on at least 50 distinct days is not reached (%d cases on %d days)." % (n_cases, n_days)
    elif tval is not None and mean > 0 and tval >= T_CONF:
        status = "confirmed"
        decided = "The mean is positive with t >= 2: excess 10-day returns follow the side and size of the range position."
    elif tval is not None and mean < 0 and tval <= -T_CONF:
        status = "rejected"
        decided = "The mean is negative with t <= -2: closes near the high are followed by smaller 10-day moves than closes near the low."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or cannot be computed), which the plan rules inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": mm,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
