import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    SLIP_ID = "slip"

    def _raw_slip(df):
        n = len(df)
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        flat_col = "debug_info.components.%s.last_history_value" % SLIP_ID
        if flat_col in df.columns:
            raw = pd.to_numeric(df[flat_col], errors="coerce").astype(float)
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                x = np.nan
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(SLIP_ID)
                    if isinstance(c, str):
                        try:
                            c = json.loads(c)
                        except Exception:
                            c = None
                    if isinstance(c, dict):
                        lv = c.get("last_history_value")
                        try:
                            x = float(lv) if lv is not None else np.nan
                        except Exception:
                            x = np.nan
                vals.append(x)
            raw = pd.Series(vals, index=df.index, dtype=float)
        # recompute from prices where not recorded
        close = pd.to_numeric(df["close"], errors="coerce").astype(float)
        hi = close.rolling(20, min_periods=20).max()
        vol = close.pct_change().rolling(30, min_periods=30).std(ddof=1)
        rec = (close - hi) / hi / vol
        rec = rec.replace([np.inf, -np.inf], np.nan)
        raw = raw.where(raw.notna(), rec)
        return raw

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    case_rows = []
    for coin, wins in bars.items():
        coin_grid_returns = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _raw_slip(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            trend = df["regime_trend"].astype(str).str.lower().values
            agit = df["regime_agitation"].astype(str).str.lower().values
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_returns.append(r)
                f = fc.iloc[p]
                if trend[p] == "rising" and agit[p] == "calm" and np.isfinite(f) and f < 0:
                    coin_cases.append((r, abs(float(f)), ts.iloc[p].normalize()))
        if coin_grid_returns:
            drift = float(np.mean(coin_grid_returns))
            for r, a, d in coin_cases:
                case_rows.append((r - drift, a, d))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "slope of drift-removed 10-bar return on |forecast| (rising calm cases, 10-bar grid)"
    threshold = "confirm: slope < 0 with t <= -2; reject: slope > 0 with t >= +2; otherwise inconclusive"
    reading = ("The situation is the raw slip below 0 (close under its 20-day high) with a negative forecast; "
               "the slope's t is the OLS slope over a standard error clustered by day (each day's score contributions "
               "summed, G/(G-1) correction); the deepest third is the cases with |forecast| at or above its 2/3 quantile "
               "(ties included); the coin's drift is the mean of its 10-bar grid returns over all its windows; "
               "below the plan's minimum counts the status is 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation on the short side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the close is below its "
                           "20-day high with a short forecast, as the plan's situation and side require."),
            "reading": reading,
        }

    n_cases = len(case_rows)
    days = sorted(set(d for _, _, d in case_rows))
    n_days = len(days)
    counts = {"grid cases": int(n_cases), "distinct days": int(n_days)}
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < 30 or n_days < 20:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "deepest third mean short-side drift-removed 10-bar return",
                                 "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 30 grid cases on at least 20 distinct days is not reached (%d cases on %d days)." % (n_cases, n_days),
            "reading": reading,
        }

    y = np.array([c[0] for c in case_rows], dtype=float)
    x = np.array([c[1] for c in case_rows], dtype=float)
    dkeys = [c[2] for c in case_rows]
    xm, ym = x.mean(), y.mean()
    sxx = float(np.sum((x - xm) ** 2))
    slope = None
    tstat = None
    if sxx > 0:
        slope = float(np.sum((x - xm) * (y - ym)) / sxx)
        intercept = ym - slope * xm
        e = y - intercept - slope * x
        u = (x - xm) * e
        g = pd.Series(u).groupby(pd.Series(dkeys)).sum().values
        G = len(g)
        var = float(np.sum(g ** 2)) / sxx ** 2
        if G > 1:
            var *= G / (G - 1.0)
        se = np.sqrt(var)
        tstat = float(slope / se) if se > 0 else None

    q = np.quantile(x, 2.0 / 3.0)
    deep = x >= q
    deep_mean_short = float(-np.mean(y[deep])) if deep.any() else None
    check_pass = None if deep_mean_short is None else bool(deep_mean_short > 0)
    counts["deepest third cases"] = int(deep.sum())

    if slope is not None and tstat is not None and slope < 0 and tstat <= -2:
        if check_pass:
            status = "confirmed"
            decided = "The slope is negative with t <= -2 and the deepest third's mean short-side unusual move is above 0: confirm rule met."
        else:
            status = "inconclusive"
            decided = "The slope is negative with t <= -2 but the deepest third's mean short-side unusual move is not above 0: a confirming slope with a failed check is inconclusive."
    elif slope is not None and tstat is not None and slope > 0 and tstat >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: deeper slips are followed by better 10-day returns, reject rule met."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2 (or cannot be computed): inconclusive rule."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "slope t, clustered by day", "value": tstat} if tstat is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "deepest third mean short-side drift-removed 10-bar return",
                             "value": deep_mean_short, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
