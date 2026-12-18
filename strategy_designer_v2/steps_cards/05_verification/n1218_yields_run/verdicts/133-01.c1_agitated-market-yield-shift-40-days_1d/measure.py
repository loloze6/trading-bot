import numpy as np
import pandas as pd


def measure(bars):
    H = 40
    MIN_DATES = 30
    RAW = "debug_info.components.y2_change.last_history_value"

    # ---------- 1. Situation check ----------
    # Fidelity: the situation is the 2y yield's rise or fall over 20 days (raw value != 0).
    # The outcome is a fall after a rise, so a rise (raw > 0) means short and a fall (raw < 0) means long.
    # The expected forecast sign is therefore -sign(raw).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0 or "forecast" not in df.columns:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            ok = active & raw.notna() & (raw != 0) & (np.sign(fc) == -np.sign(raw))
            n_agree += int(ok.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    threshold_txt = ("confirm: mean of daily sums > 0 with t >= 2.0; reject: mean < 0 with t <= -2.0; "
                     "at least 30 distinct case dates")
    mm_name = "mean over dates of the daily sum of (forecast/10) x (40-bar return minus coin's mean 40-bar return)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"distinct case dates": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have a non-zero 20-bar 2y yield "
                           "change with the forecast's sign opposite to that change"
                           + (" (no active bars)." if agreement is None else
                              f" (agreement {agreement:.3f}).")),
            "reading": "The situation is a non-zero raw 20-bar 2y yield change, the expected side the opposite of its sign; regime not checked here.",
        }

    # ---------- 2. Criterion ----------
    # Per window: grid positions 0, 40, 80, ... with the bar 40 later in the same window.
    coin_grid = {}
    for coin, wins in bars.items():
        rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                j = i + H
                if j >= n:
                    break
                c0, c1 = close[i], close[j]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append((ts.iloc[i].floor("D"), c1 / c0 - 1.0, fc[i]))
        coin_grid[coin] = rows

    contribs = {}
    n_cases = 0
    for coin, rows in coin_grid.items():
        if not rows:
            continue
        rets = np.array([r[1] for r in rows], dtype=float)
        mean_ret = float(np.mean(rets))  # coin's mean 40-bar return over all its windows (grid samples)
        for date, r, f in rows:
            if f is None or not np.isfinite(f) or f == 0:
                continue
            v = (f / 10.0) * (r - mean_ret)
            contribs[date] = contribs.get(date, 0.0) + v
            n_cases += 1

    daily = np.array(list(contribs.values()), dtype=float)
    n_dates = int(len(daily))
    mean_val = float(np.mean(daily)) if n_dates > 0 else None
    t_val = None
    if n_dates >= 2:
        sd = float(np.std(daily, ddof=1))
        if sd > 0:
            t_val = float(mean_val / (sd / np.sqrt(n_dates)))

    counts = {"distinct case dates": n_dates, "cases": int(n_cases)}

    if n_dates < MIN_DATES:
        status = "not observable"
        decided = f"Only {n_dates} distinct case dates, fewer than the plan's minimum of 30."
    elif t_val is not None and mean_val > 0 and t_val >= 2.0:
        status = "confirmed"
        decided = "The mean of the daily sums is above 0 with t >= 2.0 over at least 30 distinct case dates."
    elif t_val is not None and mean_val < 0 and t_val <= -2.0:
        status = "rejected"
        decided = "The mean of the daily sums is below 0 with t <= -2.0 over at least 30 distinct case dates."
    else:
        status = "inconclusive"
        decided = "The t of the mean of the daily sums is between -2.0 and +2.0 (or undefined), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": mm_name,
            "value": mean_val,
            "statistic": ({"name": "t of the mean over dates", "value": t_val} if t_val is not None else None),
            "threshold": threshold_txt,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": ("The coin's mean 40-bar return is the mean over all its windows' non-overlapping 40-bar grid returns "
                    "(every grid bar, whatever its forecast), dates are the case bars' UTC days, and fewer than 30 dates "
                    "is reported as 'not observable' per the workflow's minimum-count rule."),
    }
