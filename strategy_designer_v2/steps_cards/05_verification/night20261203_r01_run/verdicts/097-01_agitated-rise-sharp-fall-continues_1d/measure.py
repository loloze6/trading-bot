import json
import numpy as np
import pandas as pd

COMP_ID = "fall3_usual"
H = 10
BAND = 2.0
MIN_CASES = 30
MIN_DAYS = 30


def _to_ts(s):
    if np.issubdtype(s.dtype, np.number):
        mx = np.nanmax(s.values) if len(s) else 0
        unit = "ms" if mx > 1e11 else "s"
        return pd.to_datetime(s, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def _raw_component(df):
    """Raw last_history_value of the component, NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").values.astype(float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, v in enumerate(df["debug_info.components"].values):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(COMP_ID)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    out[i] = float(x) if x is not None else np.nan
                except Exception:
                    pass
    return out


def _recomputed_component(close):
    c = pd.Series(close, dtype=float)
    r3 = c / c.shift(3) - 1.0
    sd = c.pct_change().rolling(20, min_periods=20).std(ddof=1)
    v = r3 / sd
    return v.replace([np.inf, -np.inf], np.nan).values


def _short_bets(fc):
    """Bars where the short forecast deepens by >= BAND from its lowest level since the last bet."""
    bets = np.zeros(len(fc), dtype=bool)
    ref = 0.0
    for i, f in enumerate(fc):
        if not np.isfinite(f) or f >= 0:
            ref = 0.0
            continue
        s = -f
        if s - ref >= BAND - 1e-12:
            bets[i] = True
            ref = s
        else:
            ref = min(ref, s)
    return bets


def measure(bars):
    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            raw = _raw_component(df)
            rec = _recomputed_component(close)
            raw = np.where(np.isfinite(raw), raw, rec)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (fc < 0) & np.isfinite(raw) & (raw < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual 10-bar move per short case (short-signed, before costs)"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and deeper half minus shallower half > 0; reject: mean < 0 with t <= -2"
    reading = ("Cases are the first short bet (forecast deepening by >= 2 points from its lowest short level since the last bet) "
               "in each 10-bar grid cell from each window's first row, dropped when the 10-bar return leaves the window; drift is the coin's "
               "mean non-overlapping 10-bar return over all its windows; t clusters cases by UTC day with a G/(G-1) correction; "
               "the deeper half is |forecast| >= median and the shallower half < median; and below the plan's minimum counts the status is "
               "'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars after a 3-day fall "
                           "(negative volatility-scaled 3-day return), so the config does not do what the Fidelity says."),
            "reading": reading,
        }

    # ---------------- criterion ----------------
    cases = []  # (coin, day, unusual, absf)
    for coin in sorted(bars):
        # normal drift over all windows
        grid_rets = []
        per_window = []
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            n = len(close)
            for p in range(0, n - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
            per_window.append(df)
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for df in per_window:
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = _to_ts(df["timestamp"])
            days = ts.dt.strftime("%Y-%m-%d").values
            bets = _short_bets(fc)
            n = len(df)
            for start in range(0, n, H):
                idx = np.where(bets[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                unusual = -(r - drift)
                cases.append((coin, days[t], float(unusual), float(abs(fc[t]))))

    n_cases = len(cases)
    day_set = sorted(set(c[1] for c in cases))
    n_days = len(day_set)
    counts = {"cases": n_cases, "distinct days": n_days}

    x = np.array([c[2] for c in cases], dtype=float)
    mean = float(np.mean(x)) if n_cases > 0 else None
    tval = None
    if n_cases > 1 and n_days > 1:
        dev = x - mean
        sums = pd.Series(dev).groupby(pd.Series([c[1] for c in cases])).sum().values
        G = len(sums)
        var_mean = (G / (G - 1.0)) * float(np.sum(sums ** 2)) / (n_cases ** 2)
        if var_mean > 0:
            tval = float(mean / np.sqrt(var_mean))

    sup_val = None
    sup_pass = None
    if n_cases > 1:
        af = np.array([c[3] for c in cases], dtype=float)
        med = float(np.median(af))
        deep = x[af >= med]
        shal = x[af < med]
        if len(deep) > 0 and len(shal) > 0:
            sup_val = float(np.mean(deep) - np.mean(shal))
            sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": mean,
            "statistic": ({"name": "t of the mean, cases clustered by day", "value": tval} if tval is not None else None),
            "threshold": thr}
    supporting = {"name": "mean unusual move, deeper half minus shallower half of |forecast|",
                  "value": sup_val, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The plan's minimum of 30 cases on 30 distinct days is not reached (%d cases on %d days)."
                   % (n_cases, n_days))
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tval >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "Confirm: the mean unusual move is positive with t >= 2 and the deeper half falls further than the shallower half."
    elif mean < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject: the mean unusual move is negative with t <= -2 (the coin rebounds against its drift)."
    elif tval >= 2:
        status = "inconclusive"
        decided = "Inconclusive: t >= 2 but the deeper half does not fall further than the shallower half."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
