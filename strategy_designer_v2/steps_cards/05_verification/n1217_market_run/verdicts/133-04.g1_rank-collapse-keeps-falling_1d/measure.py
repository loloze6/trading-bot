import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    EPS = 1e-9
    A_COL = "debug_info.components.rank1.last_history_value"
    B_COL = "debug_info.components.rank2.last_history_value"

    # ---------- prepare windows ----------
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            if "timestamp" in d.columns:
                d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
                d = d.sort_values("timestamp", kind="mergesort")
            d = d.reset_index(drop=True)
            prepared[coin][w] = d

    def _rank_fallback(d):
        # Fallback raw values from the record's coin_rank feed, used only where the
        # component columns are missing on an active bar.
        if "coin_rank" not in d.columns:
            return None, None
        r = pd.to_numeric(d["coin_rank"], errors="coerce")
        if r.notna().sum() == 0:
            return None, None
        lo, hi = r.min(), r.max()
        if lo >= -EPS and hi <= 1 + EPS:
            r = r - 0.5
        elif not (lo >= -0.5 - EPS and hi <= 0.5 + EPS):
            return None, None
        a = r
        b = (r + r.shift(1)) / 2.0
        return a, b

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in prepared.items():
        for w, d in wins.items():
            f = pd.to_numeric(d.get("forecast"), errors="coerce").fillna(0.0)
            a = pd.to_numeric(d[A_COL], errors="coerce") if A_COL in d.columns else pd.Series(np.nan, index=d.index)
            b = pd.to_numeric(d[B_COL], errors="coerce") if B_COL in d.columns else pd.Series(np.nan, index=d.index)
            fa, fb = _rank_fallback(d)
            if fa is not None:
                a = a.where(a.notna(), fa)
                b = b.where(b.notna(), fb)
            active = f != 0
            sit = (a <= -0.3 + EPS) & (b >= -EPS) & a.notna() & b.notna()
            agree = active & sit & (f < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean short-side excess 3-bar fall per case"
    threshold_txt = ("confirm: mean > 0 with t >= 2 and supporting check passing; "
                     "reject: mean < 0 with t <= -2; at least 30 cases over at least 30 distinct days")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where today's rank "
                           "is in the bottom fifth (a <= -0.3) and the two-day mean rank is at least the middle (b >= 0)."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    # drift per coin: mean non-overlapping 3-bar return over all its windows
    drift = {}
    for coin, wins in prepared.items():
        rets = []
        for w, d in wins.items():
            c = pd.to_numeric(d["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, excess_fall, abs_forecast)
    for coin, wins in prepared.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, d in wins.items():
            f = pd.to_numeric(d.get("forecast"), errors="coerce").fillna(0.0).values
            c = pd.to_numeric(d["close"], errors="coerce").values
            ts = d["timestamp"] if "timestamp" in d.columns else pd.Series([None] * len(d))
            n = len(d)
            # bets on the short side: rise of |forecast| on the short side by >= band
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                if f[i] >= 0:
                    ref = 0.0
                    continue
                m = -f[i]
                if m - ref >= BAND - EPS:
                    bet[i] = True
                    ref = m
                else:
                    ref = min(ref, m)
            # one case per 3-bar grid cell: the first bet in the cell
            for start in range(0, n, H):
                idx = None
                for i in range(start, min(start + H, n)):
                    if bet[i]:
                        idx = i
                        break
                if idx is None or idx + H >= n:
                    continue
                c0, c1 = c[idx], c[idx + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                x = -(r - drift[coin])
                t0 = ts.iloc[idx]
                day = pd.Timestamp(t0).strftime("%Y-%m-%d") if t0 is not None and not pd.isna(t0) else f"{coin}-{w}-{idx}"
                cases.append((day, float(x), float(abs(f[idx]))))

    n_cases = len(cases)
    days = sorted(set(cd[0] for cd in cases))
    n_days = len(days)

    mean_val = None
    t_val = None
    if n_cases > 0:
        xs = np.array([cd[1] for cd in cases])
        mean_val = float(xs.mean())
        if n_days >= 2:
            dev = pd.Series(xs - mean_val, index=[cd[0] for cd in cases]).groupby(level=0).sum().values
            var = (dev ** 2).sum() / (n_cases ** 2) * (n_days / (n_days - 1))
            se = np.sqrt(var)
            t_val = float(mean_val / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        absf = np.array([cd[2] for cd in cases])
        xs = np.array([cd[1] for cd in cases])
        med = np.median(absf)
        up = xs[absf > med]
        lo = xs[absf <= med]
        if len(up) > 0 and len(lo) > 0:
            sup_val = float(up.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = f"The plan's minimum of 30 cases over 30 distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif mean_val is not None and t_val is not None and mean_val > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: mean short-side excess fall above 0 with t >= 2, and the upper-half-minus-lower-half difference is above 0."
    elif mean_val is not None and t_val is not None and mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "Reject rule met: mean short-side excess fall below 0 with t <= -2 (the coin rebounds beyond its drift)."
    else:
        status = "inconclusive"
        if mean_val is not None and t_val is not None and mean_val > 0 and t_val >= 2:
            decided = "Inconclusive rule: confirming t but the supporting check (upper minus lower half above 0) fails."
        else:
            decided = "Inconclusive rule: t between -2 and 2 (or not computable), meeting neither confirm nor reject."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of the same day summed", "value": t_val},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "upper-half minus lower-half mean excess fall, split at median |forecast|",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"cases": int(n_cases), "distinct days": int(n_days)},
        "decided_by": decided,
        "reading": ("A case is the first bar in each 3-bar grid cell (positions 0,3,6,... of each window) where the "
                    "short forecast rises by at least 2 points from its lowest short level since the last such rise "
                    "(from 0 after flat or long), cases with no 3-bar forward close in the window are dropped, the "
                    "drift is the coin's mean non-overlapping 3-bar return over all its windows, the t uses day-clustered "
                    "deviations with a J/(J-1) correction, and the upper half is |forecast| strictly above the median."),
    }
