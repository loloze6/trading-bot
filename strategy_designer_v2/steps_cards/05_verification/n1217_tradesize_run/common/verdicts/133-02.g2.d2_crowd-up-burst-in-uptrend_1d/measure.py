import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30

    def _parse_comp(cell):
        if isinstance(cell, dict):
            return cell
        if isinstance(cell, str) and cell.strip():
            try:
                v = json.loads(cell)
                return v if isinstance(v, dict) else None
            except Exception:
                return None
        return None

    def raw_series(df, cid):
        flat = "debug_info.components.%s.last_history_value" % cid
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = [np.nan] * len(df)
        if "debug_info.components" in df.columns:
            for i, cell in enumerate(df["debug_info.components"].tolist()):
                d = _parse_comp(cell)
                if d is None:
                    continue
                c = d.get(cid)
                if isinstance(c, dict):
                    v = c.get("last_history_value")
                    try:
                        out[i] = float(v) if v is not None else np.nan
                    except Exception:
                        out[i] = np.nan
        return pd.Series(out, dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            rise3 = close / close.shift(3) - 1.0  # inside the window only
            tc = raw_series(df, "count_excess")
            ats = raw_series(df, "size_shortfall")
            for i in range(len(df)):
                f = fc.iloc[i]
                if f == 0:
                    continue
                r = rise3.iloc[i]
                if pd.isna(r):
                    continue  # first 3 bars of a window: 3-day return not computable from the record
                n_active += 1
                t_ = tc.iloc[i]
                a_ = ats.iloc[i]
                ok = (r > 0) and (not pd.isna(t_)) and (t_ > 0) and (not pd.isna(a_)) and (a_ < 0) and (f > 0)
                if ok:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean 10-bar excess return of long bets over the coin's holding drift"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading_base = ("Active bars are those with forecast != 0 whose 3-day close-to-close return is computable inside the window "
                    "(the first 3 bars of each window are left out), a bar with a missing raw component counts as not agreeing; "
                    "a case is the first bet (forecast rise >= 2 points from its lowest long level since the last bet, reset to 0 when flat or short) "
                    "in each 10-bar grid cell from each window's first row, its excess return uses the coin's mean 10-bar return on that grid over all its windows, "
                    "the t sums deviations per UTC day with a D/(D-1) correction, and the plan's 'fewer than 30 cases or days' is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are long bars where the 3-day return is above 0, the 30-day trade-count "
                           "ratio is above 0 and the 3-vs-30-day average trade size is below 0 (agreement %s)."
                           % ("n/a" if agreement is None else "%.3f" % agreement)),
            "reading": reading_base,
        }

    # ---------- 2. criterion ----------
    cases = []  # (excess, forecast, day)
    for coin, wins in bars.items():
        # holding drift: mean 10-bar return on the non-overlapping grid over all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(close) - H, H):
                c0, c1 = close[p], close[p + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND:
                    bet[i] = True
                    low = f
                else:
                    low = min(low, f)
            for start in range(0, n, H):
                idx = np.where(bet[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                ex = (c1 / c0 - 1.0) - drift
                cases.append((ex, float(fc[t]), ts.iloc[t].strftime("%Y-%m-%d")))

    n_cases = len(cases)
    days = sorted(set(c[2] for c in cases))
    n_days = len(days)

    mean_ex = None
    t_stat = None
    slope = None
    if n_cases > 0:
        x = np.array([c[0] for c in cases], dtype=float)
        fcs = np.array([c[1] for c in cases], dtype=float)
        mean_ex = float(np.mean(x))
        dev = pd.Series(x - mean_ex).groupby([c[2] for c in cases]).sum().to_numpy()
        D = len(dev)
        if D > 1:
            se = np.sqrt(D / (D - 1.0) * np.sum(dev ** 2)) / n_cases
            t_stat = float(mean_ex / se) if se > 0 else None
        if n_cases > 1 and np.ptp(fcs) > 0:
            slope = float(np.polyfit(fcs, x, 1)[0])

    slope_pass = (slope is not None and slope > 0) if n_cases > 1 else None

    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The plan's minimum of 30 cases on 30 distinct days is not reached (%d cases on %d days)."
                   % (n_cases, n_days))
    elif t_stat is not None and mean_ex > 0 and t_stat >= 2 and slope_pass:
        status = "confirmed"
        decided = "Confirm rule met: mean excess return above 0 with t >= 2 and a positive slope on the forecast."
    elif t_stat is not None and mean_ex < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Reject rule met: mean excess return below 0 with t <= -2."
    elif t_stat is not None and mean_ex > 0 and t_stat >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: t >= 2 but the slope of excess return on forecast is 0 or below."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t between -2 and 2 (neither confirm nor reject met)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, same-day cases summed", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "least-squares slope of 10-bar excess return on case forecast > 0",
            "value": slope,
            "passed": slope_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
