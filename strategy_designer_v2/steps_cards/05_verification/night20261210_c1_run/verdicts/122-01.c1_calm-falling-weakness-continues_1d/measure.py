import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    COMP = "drop20"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_components(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # where not recorded, recompute the 20-bar return from prices (inside the window)
        close = pd.to_numeric(df["close"], errors="coerce")
        recomputed = (close / close.shift(H) - 1.0) * 100.0
        return raw.where(raw.notna(), recomputed)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "weighted mean excess short gain over 20 bars (|forecast|-weighted, minus normal drift)"
    threshold = "confirm: mean > 0 with t >= 2 and every leave-one-window-out mean > 0; reject: mean < 0 with t <= -2; at least 30 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars after a 20-bar drop (raw 20-bar return below 0), as the plan's situation requires.",
            "reading": "The situation checked is a negative raw 20-bar return with a negative forecast; the regime is left to the record's regime columns.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (window, day, x, weight)
    for coin, wins in bars.items():
        grid_rets = []
        coin_cand = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                    coin_cand.append((str(w), day, r, abs(float(f))))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for (w, day, r, wt) in coin_cand:
            cases.append((w, day, -(r - drift), wt))

    def _wmean(cs):
        if not cs:
            return None
        x = np.array([c[2] for c in cs], float)
        wt = np.array([c[3] for c in cs], float)
        if wt.sum() <= 0:
            return None
        return float(np.sum(wt * x) / np.sum(wt))

    n_cases = len(cases)
    days = sorted(set(str(c[1]) for c in cases))
    n_days = len(days)
    m = _wmean(cases)

    t = None
    if m is not None and n_days >= 2:
        sw = sum(c[3] for c in cases)
        per_day = {}
        for (w, day, x, wt) in cases:
            per_day[str(day)] = per_day.get(str(day), 0.0) + wt * (x - m)
        d = np.array(list(per_day.values()), float)
        G = len(d)
        var = (G / (G - 1.0)) * np.sum(d ** 2) / (sw ** 2)
        se = float(np.sqrt(var))
        if se > 0:
            t = float(m / se)

    # leave-one-window-out
    win_labels = sorted(set(c[0] for c in cases), key=lambda s: (len(s), s))
    loo = []
    for wl in win_labels:
        mm = _wmean([c for c in cases if c[0] != wl])
        loo.append(mm)
    if loo:
        loo_ok = all(v is not None and v > 0 for v in loo)
        loo_min = None if any(v is None for v in loo) else float(min(loo))
    else:
        loo_ok = None
        loo_min = None

    counts = {"cases": n_cases, "days": n_days}
    reading = ("Cases are the grid start bars (positions 0, 20, 40, ... of each window, with a full 20-bar forward return) whose forecast is below 0; "
               "each coin's normal drift is its mean 20-bar return on that grid over all its windows; the t uses a day-clustered standard error of the weighted mean "
               "(weighted deviations summed per day); leave-one-window-out drops one window label across all coins with the drift kept fixed; "
               "the plan's under-30-cases rule is reported as not observable.")

    supporting = {"name": "every leave-one-window-out weighted mean > 0", "value": loo_min, "passed": loo_ok}
    stat = {"name": "t of the weighted mean (days clustered)", "value": t} if t is not None else None
    main = {"name": main_name, "value": m, "statistic": stat, "threshold": threshold}

    if n_cases < 30:
        status = "not observable"
        decided = "The plan's minimum of 30 cases is not reached (%d cases)." % n_cases
    elif m is None or t is None:
        status = "inconclusive"
        decided = "The t of the weighted mean cannot be computed, so neither the confirm nor the reject rule is met."
    elif m > 0 and t >= 2:
        if loo_ok:
            status = "confirmed"
            decided = "The weighted mean excess short gain is above 0 with t >= 2 and every leave-one-window-out mean stays above 0."
        else:
            status = "inconclusive"
            decided = "A confirming t whose leave-one-window-out check fails is inconclusive."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean excess short gain is below 0 with t <= -2: weak coins rebound more than their usual drift."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
