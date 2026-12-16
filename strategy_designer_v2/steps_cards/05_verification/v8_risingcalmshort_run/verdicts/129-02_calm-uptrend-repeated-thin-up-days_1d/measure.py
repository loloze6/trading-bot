import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "thin_up_count"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _extract_lhv(df):
        """Raw count from the record (last_history_value), NaN where not recorded."""
        if FLAT_COL in df.columns:
            return pd.to_numeric(df[FLAT_COL], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].tolist()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x)
                    except (TypeError, ValueError):
                        pass
        return out

    def _recount(df):
        """Fallback: count of the last 5 bars (today included) up on volume below prior-30 mean."""
        close = pd.to_numeric(df["close"], errors="coerce")
        vol = pd.to_numeric(df["volume"], errors="coerce")
        up = close > close.shift(1)
        base = vol.shift(1).rolling(30, min_periods=30).mean()
        thin = vol < base
        ev = (up & thin).astype(float)
        ev[base.isna() | close.shift(1).isna()] = np.nan
        return ev.rolling(5, min_periods=5).sum().to_numpy(dtype=float)

    # ---------- prepare ----------
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            if "timestamp" in d.columns:
                d = d.sort_values("timestamp").reset_index(drop=True)
            lhv = _extract_lhv(d)
            rc = _recount(d)
            cnt = np.where(np.isnan(lhv), rc, lhv)
            d["_count"] = cnt
            d["_fc"] = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            d["_close"] = pd.to_numeric(d["close"], errors="coerce")
            prepared[(coin, w)] = d

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for d in prepared.values():
        fc = d["_fc"].to_numpy()
        cnt = d["_count"].to_numpy()
        act = fc != 0
        n_active += int(act.sum())
        ok = act & (fc < 0) & (np.nan_to_num(cnt, nan=0.0) >= 1)
        n_agree += int(ok.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean short-side excess 5-bar return weighted by |forecast|"
    threshold = "confirm: > 0 with t >= 2 and supporting check < 0; reject: < 0 with t <= -2"
    sup_name = "mean excess 5-bar return (count >= 2) minus (count == 1)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("no active bars, so the short position on bars with at least one thin-volume up day "
                           "cannot be shown" if agreement is None else
                           "fewer than 90% of active bars are short bars with a raw thin-volume up-day count of 1 or more "
                           "(agreement %.3f), so the config does not do what the Fidelity states" % agreement),
            "reading": "The situation is a raw count of at least 1 thin-volume up day in the last 5 bars, on the short side; "
                       "the regime is left to code.",
        }

    # ---------- grid returns ----------
    grid_rows = []
    for (coin, w), d in prepared.items():
        c = d["_close"].to_numpy()
        fc = d["_fc"].to_numpy()
        cnt = d["_count"].to_numpy()
        ts = pd.to_datetime(d["timestamp"], utc=True) if "timestamp" in d.columns else pd.Series([pd.NaT] * len(d))
        n = len(d)
        for i in range(0, n, H):
            if i + H >= n:
                break
            if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                continue
            r = c[i + H] / c[i] - 1.0
            day = ts.iloc[i].normalize() if pd.notna(ts.iloc[i]) else (coin, w, i)
            grid_rows.append((coin, w, i, r, fc[i], cnt[i], day))
    g = pd.DataFrame(grid_rows, columns=["coin", "w", "i", "r", "fc", "cnt", "day"])

    if len(g):
        coin_mean = g.groupby("coin")["r"].mean()
        g["excess"] = g["r"] - g["coin"].map(coin_mean)
    else:
        g["excess"] = []
    cases = g[g["fc"] < 0].copy()
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    # main measure
    value, tval = None, None
    if n_cases > 0:
        x = -cases["excess"].to_numpy(dtype=float)
        wts = np.abs(cases["fc"].to_numpy(dtype=float))
        sw = wts.sum()
        if sw > 0:
            m = float((wts * x).sum() / sw)
            value = m
            dev = pd.Series(wts * (x - m)).groupby(cases["day"].to_numpy()).sum().to_numpy()
            k = len(dev)
            if k > 1:
                se = np.sqrt((dev ** 2).sum() * k / (k - 1)) / sw
                tval = float(m / se) if se > 0 else None

    # supporting check
    sup_val, sup_pass = None, None
    if n_cases > 0:
        hi = cases.loc[cases["cnt"] >= 2, "excess"]
        lo = cases.loc[cases["cnt"] == 1, "excess"]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val < 0)

    # decision
    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = "The plan's minimum of 30 cases on 30 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days)
    elif value is None or tval is None:
        status = "inconclusive"
        decided = "The t of the weighted excess return could not be computed, so neither rule is met."
    elif value > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The weighted short-side excess return is positive with t >= 2 and the supporting check is below 0."
        else:
            status = "inconclusive"
            decided = "A confirming t whose supporting check is not below 0 (or not measurable) is inconclusive."
    elif value < 0 and tval <= -2:
        status = "rejected"
        decided = "The weighted short-side excess return is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": value,
                         "statistic": None if tval is None else {"name": "t, cases of one day summed", "value": tval},
                         "threshold": threshold},
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are grid bars at positions 0,5,10,... of each window with forecast < 0 and a close 5 bars later in the window, "
                    "the coin mean is the mean 5-bar grid return over all its windows, and the t sums the weighted deviations per UTC day "
                    "(with a k/(k-1) correction). The supporting check uses the unflipped, unweighted excess return, so below 0 means a larger fall. "
                    "Its count is the recorded last_history_value, or the count rebuilt from prices where it is missing. "
                    "The plan's 'too few cases' rule is reported as not observable."),
    }
