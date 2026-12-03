import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30
    EPS = 1e-9

    def to_dt(s):
        if np.issubdtype(s.dtype, np.number):
            mx = np.nanmax(s.values.astype(float)) if len(s) else 0
            unit = "ms" if mx > 1e12 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def comp_value(df, cid, field="last_history_value"):
        flat = "debug_info.components.%s.%s" % (cid, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").values.astype(float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        col = df["debug_info.components"].values
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(cid)
                if isinstance(c, dict):
                    x = c.get(field)
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        out[i] = np.nan
        return out

    active_total = 0
    active_agree = 0
    case_rows = []  # (day, unusual_short, fall_size)

    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 20-bar returns over all windows of the coin
        grid_rets = []
        prepared = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            n = len(df)
            for p in range(0, n - H, H):
                if close[p] > 0 and np.isfinite(close[p]) and np.isfinite(close[p + H]):
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            prepared.append(df)
        drift = float(np.mean(grid_rets)) if len(grid_rets) else np.nan

        for df in prepared:
            n = len(df)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            high = pd.to_numeric(df["high"], errors="coerce").values.astype(float)
            low = pd.to_numeric(df["low"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            days = to_dt(df["timestamp"]).dt.floor("D").astype(str).values

            shock = comp_value(df, "shock")
            # fallback recomputation where the component is not recorded
            r1 = pd.Series(close).pct_change()
            sd = r1.rolling(30, min_periods=30).std(ddof=1)
            fall_px = (r1 / sd).values
            fall = np.where(np.isfinite(shock), shock, fall_px)

            rng = high - low
            with np.errstate(divide="ignore", invalid="ignore"):
                loc = np.where(rng > 0, (close - low) / rng, np.nan)

            situ = (fall <= -2.0 + EPS) & (loc >= 0.5 - EPS)
            act = fc != 0
            active_total += int(act.sum())
            active_agree += int((act & situ & (fc < 0)).sum())

            # bets on the short side (holding-period rule)
            ref = 0.0
            used_cells = set()
            for t in range(n):
                m = max(-fc[t], 0.0)
                if m == 0.0:
                    ref = 0.0
                    continue
                if m - ref >= BAND - EPS:
                    ref = m
                    cell = t // H
                    if cell in used_cells:
                        continue
                    used_cells.add(cell)
                    if t + H >= n:
                        continue
                    if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                        continue
                    if not np.isfinite(drift):
                        continue
                    ret = close[t + H] / close[t] - 1.0
                    unusual = -(ret - drift)
                    size = -shock[t] if np.isfinite(shock[t]) else np.nan
                    case_rows.append((days[t], unusual, size))
                else:
                    ref = min(ref, m)

    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean short-direction unusual 20-bar move per case (return minus coin drift)"
    main_thr = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2"
    sup_name = "slope of short-direction unusual move on fall size (-shock), t"
    reading = ("Situation checked as fall component (recorded shock value, else recomputed) <= -2 and close location "
               "(close-low)/(high-low) >= 0.5 on short forecasts; a case is the first short bet (forecast rise of >= 2 "
               "points on the short side from its lowest level since the last bet) in each 20-bar grid cell of a window, "
               "and t-statistics cluster cases by UTC day with a G/(G-1) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": len(case_rows), "distinct days": len(set(r[0] for r in case_rows))},
            "decided_by": ("Fewer than 90% of active (non-zero forecast) bars are short bars with a fall of at least "
                           "2 usual moves and a close in the upper half of the day's range."),
            "reading": reading,
        }

    cdf = pd.DataFrame(case_rows, columns=["day", "y", "x"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    def clustered_mean_t(y, g):
        nn = len(y)
        G = len(np.unique(g))
        if nn < 2 or G < 2:
            return float(np.mean(y)) if nn else None, None
        mu = float(np.mean(y))
        dev = pd.Series(y - mu).groupby(g).sum().values
        var = (G / (G - 1.0)) * np.sum(dev ** 2) / nn ** 2
        se = np.sqrt(var)
        return mu, (float(mu / se) if se > 0 else None)

    def clustered_slope_t(x, y, g):
        nn = len(y)
        G = len(np.unique(g))
        if nn < 3 or G < 2:
            return None, None
        xm, ym = x.mean(), y.mean()
        sxx = np.sum((x - xm) ** 2)
        if sxx <= 0:
            return None, None
        b = float(np.sum((x - xm) * (y - ym)) / sxx)
        a = ym - b * xm
        e = y - a - b * x
        sc = pd.Series((x - xm) * e).groupby(g).sum().values
        var = (G / (G - 1.0)) * np.sum(sc ** 2) / sxx ** 2
        se = np.sqrt(var)
        return b, (float(b / se) if se > 0 else None)

    mu, mt = (None, None)
    b, bt = (None, None)
    if n_cases:
        mu, mt = clustered_mean_t(cdf["y"].values.astype(float), cdf["day"].values)
        s = cdf.dropna(subset=["x", "y"])
        if len(s):
            b, bt = clustered_slope_t(s["x"].values.astype(float), s["y"].values.astype(float), s["day"].values)

    sup_pass = None
    if b is not None and bt is not None:
        sup_pass = bool(b > 0 and bt >= 2)
    supporting = {"name": sup_name, "value": (None if bt is None else float(bt)), "passed": sup_pass}
    main = {"name": main_name, "value": mu,
            "statistic": ({"name": "t of the mean, cases clustered by day", "value": mt} if mt is not None else None),
            "threshold": main_thr}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main,
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": "Fewer than 30 cases or fewer than 30 distinct days (the plan's minimum counts).",
            "reading": reading,
        }

    main_reject = mu is not None and mt is not None and mu < 0 and mt <= -2
    slope_reject = b is not None and bt is not None and b < 0 and bt <= -2
    main_confirm = mu is not None and mt is not None and mu > 0 and mt >= 2

    if main_reject or slope_reject:
        status = "rejected"
        if main_reject:
            decided = "Reject rule: the mean unusual move is negative with t <= -2."
        else:
            decided = "Reject rule: the slope on the fall size is negative with t <= -2."
    elif main_confirm and sup_pass:
        status = "confirmed"
        decided = "Confirm rule: mean unusual move positive with t >= 2 and slope positive with t >= 2."
    else:
        status = "inconclusive"
        if main_confirm and not sup_pass:
            decided = ("Inconclusive rule: the mean meets the confirm rule but the slope check fails "
                       "(not positive with t >= 2).")
        else:
            decided = "Inconclusive rule: a t between -2 and 2 on the main measure or the slope, meeting neither rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
