import json
import numpy as np
import pandas as pd
from scipy import stats

H = 5
BAND = 2.0
COMP = "quiet_age"


def _to_dt(s):
    if np.issubdtype(s.dtype, np.number):
        v = s.dropna()
        big = len(v) > 0 and float(v.abs().max()) > 1e11
        return pd.to_datetime(s, unit="ms" if big else "s", utc=True)
    return pd.to_datetime(s, utc=True)


def _comp_value(df, cid, field):
    flat = f"debug_info.components.{cid}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, x in enumerate(df["debug_info.components"].to_numpy()):
        d = x
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(cid)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                try:
                    out[i] = float(c.get(field))
                except Exception:
                    pass
    return out


def _short_bets(fc):
    """Bets on the short side: rise of the short forecast's size by >= BAND
    from its lowest size on that side since the last bet (from 0 after flat / long)."""
    bets = np.zeros(len(fc), dtype=bool)
    ref = 0.0
    for i, f in enumerate(fc):
        if not np.isfinite(f) or f >= 0:
            ref = 0.0
            continue
        s = -f
        if s - ref >= BAND:
            bets[i] = True
            ref = s
        else:
            ref = min(ref, s)
    return bets


def measure(bars):
    reading = ("Bars without 20 prior bars inside their window cannot show the floor break and are left out of the "
               "situation check; a case is the first short bet (forecast rise of >= 2 points on the short side) in "
               "each 5-bar grid cell from each window's first row, its return taken from that bet bar's close over "
               "5 bars inside the window (cases without 5 bars left are dropped), not filtered further by regime; "
               "the t clusters cases by UTC day (deviations summed per day); the plan's 'fewer than 30 cases or "
               "fewer than 20 distinct days' is applied as the minimum counts, giving 'not observable'.")

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    cases = []  # (coin, day, ret, quiet_age)
    for coin, wins in bars.items():
        # normal 5-bar drift of the coin over all its windows
        grid_rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        drift = float(np.mean(grid_rets)) if grid_rets else np.nan

        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce")
            lo = pd.to_numeric(df["low"], errors="coerce")
            prior_min = lo.shift(1).rolling(20, min_periods=20).min()
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            sit_known = prior_min.notna().to_numpy() & c.notna().to_numpy()
            sit = (c < prior_min).to_numpy() & sit_known
            active = (fc != 0)
            sel = active & sit_known
            n_active += int(sel.sum())
            n_agree += int((sel & sit & (fc < 0)).sum())

            # cases
            bets = _short_bets(fc)
            qa = _comp_value(df, COMP, "last_history_value")
            ts = _to_dt(df["timestamp"])
            cv = c.to_numpy(dtype=float)
            n = len(df)
            for start in range(0, n, H):
                idx = [j for j in range(start, min(start + H, n)) if bets[j]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n or not (np.isfinite(cv[t]) and np.isfinite(cv[t + H])) or cv[t] <= 0:
                    continue
                r = cv[t + H] / cv[t] - 1.0
                if not np.isfinite(drift):
                    continue
                u = -(r - drift)
                day = ts.iloc[t].strftime("%Y-%m-%d")
                cases.append((coin, day, u, qa[t]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    thr = "mean unusual move > 0 with t >= 2 confirms (with slope t >= 1); mean < 0 with t <= -2 rejects"
    mm_name = "mean 5-bar unusual move in the short direction (vs normal drift), before costs"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("Fewer than 90% of the active forecast bars are short bars whose close is below the lowest "
                           "low of the 20 prior bars, the plan's situation and side."
                           if n_active > 0 else "No active forecast bar could be checked against the plan's situation."),
            "reading": reading,
        }

    # ---------- main measure ----------
    n_cases = len(cases)
    days = [cs[1] for cs in cases]
    n_days = len(set(days))
    u = np.array([cs[2] for cs in cases], dtype=float)
    mean_u = float(np.mean(u)) if n_cases else None
    t_main = None
    if n_cases >= 2 and n_days >= 2:
        e = u - mean_u
        dsum = pd.Series(e).groupby(pd.Series(days)).sum().to_numpy()
        G = len(dsum)
        var = (G / (G - 1.0)) * float(np.sum(dsum ** 2)) / (n_cases ** 2)
        se = np.sqrt(var)
        t_main = float(mean_u / se) if se > 0 else None

    # ---------- supporting check ----------
    q = np.array([cs[3] for cs in cases], dtype=float)
    ok = np.isfinite(q) & np.isfinite(u) if n_cases else np.array([], dtype=bool)
    slope = None
    t_slope = None
    slope_pass = None
    if ok.sum() >= 3 and np.nanstd(q[ok]) > 0:
        lr = stats.linregress(q[ok], u[ok])
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
        slope_pass = bool(slope > 0 and t_slope is not None and t_slope >= 1)
    elif n_cases:
        slope_pass = False

    counts = {"cases": n_cases, "distinct days": n_days, "cases with quiet_age": int(ok.sum()) if n_cases else 0}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases and 20 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_main is not None and mean_u > 0 and t_main >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 and the slope on quiet_age is positive with t >= 1."
        else:
            status = "inconclusive"
            decided = "The main measure confirms (positive, t >= 2) but the slope check on quiet_age fails."
    elif t_main is not None and mean_u < 0 and t_main <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2: the coin rises against the short beyond its drift."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2 (or cannot be computed), meeting neither confirm nor reject."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": mm_name,
            "value": mean_u,
            "statistic": ({"name": "t of the mean, cases clustered by day", "value": t_main}
                          if t_main is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "OLS slope of unusual move on raw quiet_age (positive, t >= 1)",
            "value": slope,
            "passed": slope_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
