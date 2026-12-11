import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    BAND = 2.0
    LOC_MIN = 0.9
    VR_MAX = 1.0
    MIN_DAYS = 30
    EPS = 1e-9

    def _parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                v = json.loads(x)
                return v if isinstance(v, dict) else None
            except Exception:
                return None
        return None

    def comp_series(df, cid, key="last_history_value"):
        col = "debug_info.components.%s.%s" % (cid, key)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        out = pd.Series(np.nan, index=range(len(df)), dtype=float)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, x in enumerate(vals):
                d = _parse(x)
                if not d:
                    continue
                c = d.get(cid)
                if isinstance(c, str):
                    c = _parse(c)
                if isinstance(c, dict) and key in c:
                    try:
                        out.iloc[i] = float(c[key])
                    except Exception:
                        pass
        return out

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            h = pd.to_numeric(df["high"], errors="coerce")
            l = pd.to_numeric(df["low"], errors="coerce")
            c = pd.to_numeric(df["close"], errors="coerce")
            v = pd.to_numeric(df["volume"], errors="coerce")
            rng = h - l
            loc_px = ((c - l) / rng.where(rng > 0)).astype(float)
            vr_px = v / v.shift(1).rolling(20, min_periods=20).mean()
            loc_rec = comp_series(df, "close_top")
            lv_rec = comp_series(df, "light_vol")
            loc = loc_rec.where(loc_rec.notna(), loc_px)
            vr = np.exp(lv_rec).where(lv_rec.notna(), vr_px)
            active = f.notna() & (f != 0)
            situ = (loc >= LOC_MIN - EPS) & (vr < VR_MAX)
            ok = active & situ & (f < 0)
            n_active += int(active.sum())
            n_agree += int(ok.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean short-direction unusual 2-bar move over the cases, t by day"
    thr = "confirm: mean > 0 with t >= 2 and supporting check passing; reject: mean < 0 with t <= -2; at least 30 days carrying cases"
    reading = ("Situation checked from recorded close_top and light_vol raw values (prices where missing) without the regime; "
               "a case is the first short bet (rise of -forecast by >= 2 from its lowest short level since the last bet, reset on flat/long) "
               "in each 2-bar grid cell from the window's first row; stronger half is |forecast| strictly above the median, weaker half the rest; "
               "fewer than 30 case days gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"days carrying cases": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are short bars with close location >= 0.9 "
                           "and volume under its prior 20-day mean (agreement %s)." % (
                               "n/a" if agreement is None else "%.3f" % agreement)),
            "reading": reading,
        }

    # ---------- cases ----------
    cases = []  # (coin, day, unusual_short, absf)
    for coin, wins in bars.items():
        # normal drift: mean non-overlapping 2-bar return over all windows
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        if len(rets) == 0:
            continue
        drift = float(np.mean(rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            days = ts.dt.floor("D")
            n = len(df)
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                if f[i] >= 0:
                    ref = 0.0
                    continue
                s = -f[i]
                if s - ref >= BAND - EPS:
                    bet[i] = True
                    ref = s
                else:
                    ref = min(ref, s)
            for start in range(0, n, H):
                idx = [j for j in range(start, min(start + H, n)) if bet[j]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                cases.append((coin, days.iloc[t], -(r - drift), abs(f[t])))

    n_cases = len(cases)
    if n_cases:
        cdf = pd.DataFrame(cases, columns=["coin", "day", "x", "absf"])
        n_days = int(cdf["day"].nunique())
    else:
        cdf = None
        n_days = 0

    counts = {"days carrying cases": n_days, "cases": n_cases}

    mean_x = None
    t_val = None
    sup = {"name": "stronger half (|forecast| > median) mean unusual move minus weaker half's", "value": None, "passed": None}
    if n_cases:
        m = float(cdf["x"].mean())
        mean_x = m
        d = cdf["x"] - m
        D = d.groupby(cdf["day"]).sum().to_numpy()
        k = len(D)
        if k > 1:
            var = float(np.sum(D ** 2)) * k / (k - 1)
            se = np.sqrt(var) / n_cases
            if se > 0:
                t_val = float(m / se)
        med = float(cdf["absf"].median())
        strong = cdf.loc[cdf["absf"] > med, "x"]
        weak = cdf.loc[cdf["absf"] <= med, "x"]
        if len(strong) and len(weak):
            diff = float(strong.mean() - weak.mean())
            sup["value"] = diff
            sup["passed"] = bool(diff >= 0)

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 days carry cases (%d), the plan's minimum." % n_days
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed, so the mean meets neither the confirm nor the reject rule."
    elif mean_x > 0 and t_val >= 2:
        if sup["passed"] is True:
            status = "confirmed"
            decided = "The mean short-direction unusual move is above 0 with t >= 2 and the stronger half is at or above the weaker half."
        else:
            status = "inconclusive"
            decided = "The main measure confirms (mean > 0, t >= 2) but the stronger half falls short of the weaker half."
    elif mean_x < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean short-direction unusual move is below 0 with t <= -2: prices rise more than their normal drift after these closes."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_x,
            "statistic": None if t_val is None else {"name": "t of the mean, cases clustered by day", "value": t_val},
            "threshold": thr,
        },
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
