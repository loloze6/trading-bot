import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    EPS = 1e-9
    MIN_CASES = 30
    MIN_DAYS = 20

    # ---------- helpers ----------
    def _comp_series(df, cid, field):
        col = f"debug_info.components.{cid}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" not in df.columns:
            return out
        vals = []
        for v in df["debug_info.components"].values:
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            x = np.nan
            if isinstance(d, dict):
                c = d.get(cid)
                if isinstance(c, dict):
                    try:
                        x = float(c.get(field)) if c.get(field) is not None else np.nan
                    except Exception:
                        x = np.nan
            vals.append(x)
        return pd.Series(vals, index=df.index, dtype=float)

    def _short_bets(fc):
        # bet = rise of the short-side forecast magnitude by >= band from its lowest level since last bet
        bets = np.zeros(len(fc), dtype=bool)
        ref = 0.0
        for i, f in enumerate(fc):
            if not np.isfinite(f) or f >= 0:
                ref = 0.0
                continue
            m = -f
            if m - ref >= BAND - EPS:
                bets[i] = True
                ref = m
            else:
                ref = min(ref, m)
        return bets

    # ---------- pass 1: situation check, drift, cases ----------
    n_active = 0
    n_agree = 0
    drift_samples = {}
    raw_cases = []  # (coin, day, ret, size)

    for coin in sorted(bars.keys()):
        drift_samples[coin] = []
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            o = pd.to_numeric(df["open"], errors="coerce")
            h = pd.to_numeric(df["high"], errors="coerce")
            l = pd.to_numeric(df["low"], errors="coerce")
            c = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

            rng = (h - l)
            loc_low = ((c - l) / rng).where(rng > 0, 0.0)
            loc_high = ((h - c) / rng).where(rng > 0, 0.0)

            # fall in usual moves: from the recorded shock component (fall_std * nearness to low)
            shock = _comp_series(df, "shock", "last_history_value")
            fall_from_shock = (shock / loc_high).where(loc_high > 0)
            # and recomputed from prices (in-window only), with and without the current bar in the std
            r = c.pct_change()
            z_incl = r / r.rolling(30, min_periods=30).std()
            z_prior = r / r.shift(1).rolling(30, min_periods=30).std()

            fall_ok = (fall_from_shock >= 2.0 - EPS) | (z_incl <= -2.0 + EPS) | (z_prior <= -2.0 + EPS)
            loc_ok = loc_low <= 0.25 + EPS
            situ = (fall_ok & loc_ok).fillna(False).values

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

            # normal drift samples: non-overlapping grid from the window's first row
            cv = c.values
            n = len(cv)
            for p in range(0, n - H, H):
                if np.isfinite(cv[p]) and np.isfinite(cv[p + H]) and cv[p] > 0:
                    drift_samples[coin].append(cv[p + H] / cv[p] - 1.0)

            # cases: short bets, first per 5-bar grid cell
            bets = _short_bets(fc)
            seen_cells = set()
            for i in np.where(bets)[0]:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                if not (np.isfinite(cv[i]) and np.isfinite(cv[i + H]) and cv[i] > 0):
                    continue
                day = ts.iloc[i]
                day = day.normalize() if pd.notna(day) else None
                raw_cases.append((coin, str(day), cv[i + H] / cv[i] - 1.0, abs(fc[i])))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean short-direction unusual 5-bar move (return minus coin's normal 5-bar drift)"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading = ("Situation bars are bars with a close in the lowest quarter of the range and a fall of at least 2 "
               "30-day standard deviations, read from the recorded shock component divided by (high-close)/(high-low) "
               "or recomputed in-window from closes with or without the current bar; a case is the first short bet "
               "(forecast magnitude rising >= 2 points from its low since the last bet) in each 5-bar grid cell of a "
               "window with a full 5-bar forward return; the slope is OLS of the unusual move on |forecast| at the "
               "signal; the t uses a day-clustered standard error; below the plan's minimum counts the status is "
               "'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": (f"Only {agreement:.1%} of active bars are short bars on a fall of >= 2 usual moves with a "
                           "close in the bar's lowest quarter, below the 90% needed for the plan's situation."),
            "reading": reading,
        }

    drift = {k: (float(np.mean(v)) if len(v) else np.nan) for k, v in drift_samples.items()}

    rows = []
    for coin, day, ret, size in raw_cases:
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        rows.append((day, -(ret - d), size))

    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_u = None
    t = None
    slope = None
    if n_cases > 0:
        u = np.array([r[1] for r in rows], dtype=float)
        s = np.array([r[2] for r in rows], dtype=float)
        dlab = np.array([r[0] for r in rows])
        mean_u = float(u.mean())
        dev = u - mean_u
        if n_days > 1:
            sums = pd.Series(dev).groupby(dlab).sum().values
            var = (n_days / (n_days - 1.0)) * np.sum(sums ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t = float(mean_u / se) if se > 0 else None
        if n_cases > 1 and np.var(s) > 0:
            slope = float(np.sum((s - s.mean()) * (u - mean_u)) / np.sum((s - s.mean()) ** 2))

    slope_pass = None if slope is None else bool(slope > 0)
    main = {
        "name": main_name,
        "value": mean_u,
        "statistic": ({"name": "t of the mean, days clustered", "value": t} if t is not None else None),
        "threshold": threshold,
    }
    support = {"name": "OLS slope of unusual move on forecast size", "value": slope, "passed": slope_pass}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": main,
            "supporting_check": support,
            "counts": counts,
            "decided_by": (f"The plan's minimum of {MIN_CASES} cases on {MIN_DAYS} distinct days is not reached "
                           f"({n_cases} cases on {n_days} days)."),
            "reading": reading,
        }

    if t is not None and mean_u > 0 and t >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean short-direction unusual move is positive with day-clustered t >= 2 and the slope on forecast size is above 0."
    elif t is not None and mean_u < 0 and t <= -2:
        status = "rejected"
        decided = "The mean short-direction unusual move is negative with t <= -2: the shock rebounds."
    elif t is not None and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting slope is at or below 0 (or undefined), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The day-clustered t is between -2 and 2 (or undefined), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
