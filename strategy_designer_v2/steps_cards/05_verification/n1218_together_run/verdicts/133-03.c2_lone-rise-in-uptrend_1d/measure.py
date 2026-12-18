import json
import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 10
    BAND = 2.0  # default min_allocation_change (forecast.md 7); the plan states no other band

    # ---------- helpers ----------
    def _parse_components(cell):
        if isinstance(cell, dict):
            return cell
        if isinstance(cell, str) and cell.strip():
            try:
                v = json.loads(cell)
                return v if isinstance(v, dict) else {}
            except Exception:
                try:
                    v = json.loads(cell.replace("'", '"').replace("None", "null")
                                    .replace("nan", "null").replace("True", "true")
                                    .replace("False", "false"))
                    return v if isinstance(v, dict) else {}
                except Exception:
                    return {}
        return {}

    def _comp_raw(df, cid):
        flat = "debug_info.components.%s.last_history_value" % cid
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, cell in enumerate(df["debug_info.components"].values):
                d = _parse_components(cell)
                c = d.get(cid) if isinstance(d, dict) else None
                if isinstance(c, dict):
                    v = c.get("last_history_value")
                    try:
                        out[i] = float(v) if v is not None else np.nan
                    except Exception:
                        out[i] = np.nan
        return pd.Series(out)

    def _recompute_ret3(close):
        return close / close.shift(3) - 1.0

    def _recompute_breadth3(df):
        close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
        net = np.sign(close / close.shift(1) - 1.0).fillna(0.0)
        k = 1
        while ("other_close_%d" % k) in df.columns:
            oc = pd.to_numeric(df["other_close_%d" % k], errors="coerce").reset_index(drop=True)
            net = net + np.sign(oc / oc.shift(1) - 1.0).fillna(0.0)
            k += 1
        net.iloc[0] = np.nan  # first bar of a window has no daily change
        return net.rolling(3, min_periods=3).mean()

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            close = pd.to_numeric(df["close"], errors="coerce")
            ret3 = _comp_raw(df, "rise3")
            br3 = _comp_raw(df, "lone")
            ret3 = ret3.where(ret3.notna(), _recompute_ret3(close))
            br3 = br3.where(br3.notna(), _recompute_breadth3(df))
            active = f != 0
            situ = (ret3 > 0) & (br3 <= 0) & (f > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean unusual 10-bar move after each case"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 30 cases on 30 distinct days"
    sup_name = "least-squares slope of unusual move on forecast at case > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("No active bars: the forecast never speaks." if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars with a positive 3-day return "
                           "and a 3-day net breadth at or below 0, as the Fidelity's situation requires."),
            "reading": "Situation taken as raw rise3 > 0 and raw lone (breadth) <= 0 with forecast > 0, "
                       "recomputed from prices and other coins' closes where the raw values are not recorded; "
                       "the rising regime is left to code.",
        }

    # ---------- 2. criterion ----------
    rows = []  # (day, unusual move, forecast at case)
    for coin, wins in bars.items():
        # coin's normal drift: mean 10-bar return on the non-overlapping grid over all its windows
        drift_samples = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            n = len(close)
            for p in range(0, n - HORIZON, HORIZON):
                r = close[p + HORIZON] / close[p] - 1.0
                if np.isfinite(r):
                    drift_samples.append(r)
            prepared.append(df)
        if not drift_samples:
            continue
        drift = float(np.mean(drift_samples))

        for df in prepared:
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            # bets: rise of the forecast on its side of at least the band, from its lowest level since last bet
            bets = np.zeros(n, dtype=bool)
            side_prev = 0
            ref = 0.0
            for i in range(n):
                v = fc[i]
                side = 1 if v > 0 else (-1 if v < 0 else 0)
                if side == 0:
                    side_prev = 0
                    ref = 0.0
                    continue
                a = abs(v)
                if side != side_prev:
                    ref = 0.0
                ref = min(ref, a)
                if a - ref >= BAND:
                    bets[i] = True
                    ref = a
                side_prev = side
            # one case per grid cell
            for start in range(0, n, HORIZON):
                cell = np.where(bets[start:start + HORIZON])[0]
                if len(cell) == 0:
                    continue
                t = start + int(cell[0])
                if t + HORIZON >= n:
                    continue
                r = close[t + HORIZON] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                direction = 1.0 if fc[t] > 0 else -1.0
                unusual = direction * (r - drift)
                day = ts.iloc[t].strftime("%Y-%m-%d") if pd.notna(ts.iloc[t]) else None
                rows.append((day, unusual, fc[t]))

    n_cases = len(rows)
    days = [r[0] for r in rows]
    n_days = len(set(d for d in days if d is not None))
    counts = {"cases": n_cases, "distinct days": n_days}

    reading = ("Band taken as the workflow default of 2 forecast points; a case is the first bet in each 10-bar grid cell "
               "counted from each window's first row, with its 10-bar return inside the window; the day-clustered t uses "
               "per-day summed deviations with a D/(D-1) correction; too few cases is reported as not observable.")

    if n_cases < 30 or n_days < 30:
        mean_u = float(np.mean([r[1] for r in rows])) if n_cases else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": mean_u, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 30 cases on at least 30 distinct days is not reached.",
            "reading": reading,
        }

    x = np.array([r[1] for r in rows], dtype=float)
    fcs = np.array([r[2] for r in rows], dtype=float)
    m = float(x.mean())
    dev = pd.Series(x - m).groupby(pd.Series(days)).sum().values
    D = len(dev)
    se = np.sqrt(D / (D - 1.0) * np.sum(dev ** 2)) / n_cases if D > 1 else np.nan
    tval = float(m / se) if (se is not None and np.isfinite(se) and se > 0) else 0.0

    if np.var(fcs) > 0:
        slope = float(np.polyfit(fcs, x, 1)[0])
    else:
        slope = None
    slope_pass = bool(slope is not None and slope > 0)

    if m > 0 and tval >= 2 and slope_pass:
        status = "confirmed"
        decided = "Confirm rule met: mean unusual move above 0 with t of 2 or more, and slope above 0."
    elif m < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject rule met: mean unusual move below 0 with t of -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: t of 2 or more but the slope is at or below 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of the mean, cases of one day summed", "value": tval},
                         "threshold": threshold},
        "supporting_check": {"name": sup_name, "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
