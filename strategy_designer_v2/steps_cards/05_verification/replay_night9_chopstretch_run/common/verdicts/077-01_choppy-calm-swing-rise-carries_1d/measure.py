import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    BAND = 2.0
    EPS = 1e-9
    MIN_CASE_DAYS = 30

    def _parse_components(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str) and v.strip():
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _recorded_raw(df, comp_id="carry"):
        flat_col = "debug_info.components.%s.last_history_value" % comp_id
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if flat_col in df.columns:
            out = pd.to_numeric(df[flat_col], errors="coerce").astype(float)
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse_components(v)
                x = np.nan
                if isinstance(d, dict):
                    c = d.get(comp_id)
                    if isinstance(c, dict):
                        lv = c.get("last_history_value")
                        try:
                            x = float(lv) if lv is not None else np.nan
                        except Exception:
                            x = np.nan
                vals.append(x)
            parsed = pd.Series(vals, index=df.index, dtype=float)
            out = out.where(out.notna(), parsed)
        return out

    def _vsr_from_prices(close):
        ret14 = close / close.shift(14) - 1.0
        dret = close / close.shift(1) - 1.0
        sd = dret.rolling(30, min_periods=30).std()
        val = ret14 / (sd * np.sqrt(14.0))
        return val.replace([np.inf, -np.inf], np.nan)

    # ---------- prepare windows ----------
    prepared = []  # (coin, window, df)
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
            df = df.sort_values("timestamp").reset_index(drop=True)
            df["close"] = pd.to_numeric(df["close"], errors="coerce").astype(float)
            df["forecast"] = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            rec = _recorded_raw(df, "carry")
            rec2 = _vsr_from_prices(df["close"])
            df["_vsr"] = rec.where(rec.notna(), rec2)
            prepared.append((coin, win, df))

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, win, df in prepared:
        f = df["forecast"]
        active = f.notna() & (f != 0)
        n_active += int(active.sum())
        situ = df["_vsr"].notna() & (df["_vsr"] >= 1.0 - EPS)
        n_agree += int((active & situ & (f > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean unusual 7-bar move after forecast rises of >= 2 points (one per 7-bar grid cell)"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passing; reject: mean < 0 with t <= -2; at least 30 case-days"
    reading = ("A case is a rise of the long forecast of at least 2 points from its lowest level since its last bet (from 0 at "
               "each window's start and after a flat bar), the first such bar in each 7-bar grid cell counted from each "
               "window's first row; cases without 7 bars ahead in their window are dropped; the drift is the coin's mean of "
               "non-overlapping 7-bar returns over all its windows; t is the mean over a day-clustered standard error "
               "(deviations summed per UTC day, G/(G-1) correction); the supporting check splits cases strictly above and "
               "below the median signal-bar forecast; the plan's 'fewer than 30 case-days' is reported as not observable; "
               "the raw vsr is the recorded carry last_history_value, recomputed from closes where not recorded.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"case-days": None, "active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the 14-day "
                           "swing-scaled return is at least 1.0 (agreement %s)." %
                           ("n/a" if agreement is None else "%.3f" % agreement)),
            "reading": reading,
        }

    # ---------- coin drift: mean non-overlapping 7-bar return over all windows ----------
    drift_samples = {}
    for coin, win, df in prepared:
        c = df["close"].values
        n = len(c)
        for i in range(0, n - H, H):
            if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                drift_samples.setdefault(coin, []).append(c[i + H] / c[i] - 1.0)
    drift = {k: float(np.mean(v)) for k, v in drift_samples.items() if len(v) > 0}

    # ---------- cases ----------
    cases = []  # (day, unusual, forecast)
    for coin, win, df in prepared:
        if coin not in drift:
            continue
        f = df["forecast"].fillna(0.0).values
        c = df["close"].values
        ts = df["timestamp"]
        n = len(df)
        low = 0.0
        bet = np.zeros(n, dtype=bool)
        for i in range(n):
            fi = f[i]
            if fi <= 0:
                low = 0.0
                continue
            if fi - low >= BAND - EPS:
                bet[i] = True
                low = fi
            else:
                low = min(low, fi)
        for start in range(0, n, H):
            idx = [i for i in range(start, min(start + H, n)) if bet[i]]
            if not idx:
                continue
            i = idx[0]
            if i + H >= n:
                continue
            if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                continue
            r = c[i + H] / c[i] - 1.0
            unusual = r - drift[coin]  # long side
            day = ts.iloc[i].floor("D")
            cases.append((day, float(unusual), float(f[i])))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    G = len(days)

    mean_u = None
    t_val = None
    if n_cases > 0:
        u = np.array([x for _, x, _ in cases])
        mean_u = float(u.mean())
        if G >= 2:
            dev = pd.Series(u - mean_u, index=[d for d, _, _ in cases])
            S = dev.groupby(level=0).sum().values
            var = (G / (G - 1.0)) * np.sum(S ** 2) / (n_cases ** 2)
            se = float(np.sqrt(var))
            t_val = float(mean_u / se) if se > 0 else None

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        fc = np.array([x for _, _, x in cases])
        u = np.array([x for _, x, _ in cases])
        med = np.median(fc)
        above = u[fc > med]
        below = u[fc < med]
        if len(above) > 0 and len(below) > 0:
            sup_val = float(above.mean() - below.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"case-days": int(G), "cases": int(n_cases)}

    if G < MIN_CASE_DAYS:
        status = "not observable"
        decided = "Only %d case-days, fewer than the 30 case-days the plan requires." % G
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed (zero standard error), so neither rule is met."
    elif mean_u > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move is above 0 with t >= 2 and the supporting check passes."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": ({"name": "t of the mean, cases grouped by day", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean unusual move above median forecast minus below median",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
