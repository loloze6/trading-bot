import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.vol_shrink.last_history_value"

    def _ts(df):
        return pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

    # ---------------- 1. Situation check (side of the forecast vs the raw volume log ratio) ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # recompute the raw value from volumes where not recorded (inside the window only)
            vol = pd.to_numeric(df["volume"], errors="coerce")
            m_last = vol.rolling(30, min_periods=30).mean()
            m_prev = m_last.shift(30)
            with np.errstate(divide="ignore", invalid="ignore"):
                recomputed = np.log(m_last / m_prev)
            recomputed = recomputed.replace([np.inf, -np.inf], np.nan)
            raw = raw.where(raw.notna(), recomputed)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            expected_sign = -np.sign(raw)  # long when volume shrank (log ratio < 0), short when it grew
            agree = active & raw.notna() & (raw != 0) & (np.sign(fc) == expected_sign)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean of (forecast/10) x (5-day return minus the coin's normal 5-day drift), in-regime grid cases"
    threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"in-regime grid cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90 % of the active bars are long when the 30-day volume shrank against the "
                           "prior 30 days and short when it grew, as the Fidelity's situation and side require"
                           if n_active > 0 else
                           "The record has no active bar (forecast never non-zero), so the config never takes the plan's situation"),
            "reading": "The situation check compares the forecast's sign with minus the sign of the recorded raw log volume ratio (recomputed from the window's volumes where not recorded), regime excluded.",
        }

    # ---------------- 2. Criterion ----------------
    # normal drift: coin's mean 5-bar return over all windows' non-overlapping grids
    drift = {}
    grid_rows = []
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = _ts(df)
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if tr[i] == "rising" and ag[i] == "agitated" and np.isfinite(fc[i]):
                    day = ts.iloc[i]
                    day = day.normalize() if pd.notna(day) else None
                    grid_rows.append((coin, day, fc[i], r))
        drift[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    vals, days = [], []
    for coin, day, f, r in grid_rows:
        d = drift.get(coin, np.nan)
        if not np.isfinite(d) or day is None:
            continue
        vals.append((f / 10.0) * (r - d))
        days.append(day)

    n_cases = len(vals)
    n_days = len(set(days))
    counts = {"in-regime grid cases": int(n_cases), "distinct days": int(n_days)}
    reading = ("Every in-regime bar of each window's 5-bar grid (positions 0,5,10,... with a close 5 bars later in the same window) "
               "is a case, flat forecasts included; the normal drift is the coin's mean 5-bar grid return over all its windows; "
               "t is the mean over a day-clustered standard error (deviations summed per UTC day, G/(G-1) correction); "
               "the minimums are read as at least 100 cases and at least 50 distinct days, either one short making it not observable.")

    if n_cases < 100 or n_days < 50:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name,
                             "value": float(np.mean(vals)) if n_cases else None,
                             "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The plan's minimum of 100 in-regime grid cases on 50 distinct days is not reached ({n_cases} cases on {n_days} days).",
            "reading": reading,
        }

    x = np.asarray(vals, dtype=float)
    mean = float(x.mean())
    dev = pd.Series(x - mean, index=pd.Index(days)).groupby(level=0).sum().values
    G = len(dev)
    t = None
    if G > 1:
        se = np.sqrt((G / (G - 1.0)) * np.sum(dev ** 2)) / n_cases
        if se > 0:
            t = float(mean / se)

    if t is not None and mean > 0 and t >= 2:
        status = "confirmed"
        decided = "Confirm rule met: the mean is positive with t >= 2 (no supporting check in the plan)."
    elif t is not None and mean < 0 and t <= -2:
        status = "rejected"
        decided = "Reject rule met: the mean is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t lies between -2 and 2 (or cannot be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": ({"name": "t of the mean, cases of one day summed", "value": t} if t is not None else None),
                         "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
