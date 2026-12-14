import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    THR = 2.0
    COMP = "rally_fade"
    MIN_CASE_DAYS = 30

    def _component_raw(df):
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = []
        col = df["debug_info.components"] if "debug_info.components" in df.columns else None
        for i in range(len(df)):
            v = np.nan
            if col is not None:
                c = col.iloc[i]
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    d = c.get(COMP)
                    if isinstance(d, str):
                        try:
                            d = json.loads(d)
                        except Exception:
                            d = None
                    if isinstance(d, dict):
                        x = d.get("last_history_value")
                        try:
                            v = float(x) if x is not None else np.nan
                        except Exception:
                            v = np.nan
            out.append(v)
        return pd.Series(out, dtype=float)

    def _scaled(df):
        close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
        ret = close / close.shift(1) - 1.0
        vol = ret.rolling(20, min_periods=20).std(ddof=1)
        recomputed = ret / vol.replace(0, np.nan)
        rec = _component_raw(df)
        return rec.where(rec.notna(), recomputed)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            sc = _scaled(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            prepared[(coin, w)] = (df, sc)
            act = fc != 0
            n_active += int(act.sum())
            n_agree += int((act & (sc >= THR - 1e-9) & (fc < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    mm_name = "mean unusual 3-day short gain after a scaled rise >= 2 in choppy agitated regime"
    mm_thr = "confirm: mean > 0 with t >= 2 (and upper half falls more); reject: mean < 0 with t <= -2"
    sc_name = "mean unusual short gain, upper half minus lower half of scaled rise"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": mm_thr},
            "supporting_check": None,
            "counts": {"case-days": None},
            "decided_by": ("fewer than 90% of the bars with a non-zero forecast are short bars with a "
                           "1-day return / 20-day std of daily returns >= 2" if n_active > 0 else
                           "the forecast is never non-zero, so the config never takes the plan's short on sharp rallies"),
            "reading": "Scaled rise taken from the recorded rally_fade raw value, recomputed from closes "
                       "(1-day return / 20-day std of daily returns) where not recorded.",
        }

    # ---------- coin drift over all windows ----------
    drift = {}
    for coin, wins in bars.items():
        rs = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rs.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rs)) if rs else np.nan

    # ---------- cases ----------
    cases = []
    for (coin, w), (df, sc) in prepared.items():
        c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
        ts = pd.to_datetime(df["timestamp"], utc=True)
        rt = df["regime_trend"].astype(str).to_numpy()
        ra = df["regime_agitation"].astype(str).to_numpy()
        s = sc.to_numpy()
        n = len(df)
        for start in range(0, n, H):
            for i in range(start, min(start + H, n)):
                if rt[i] == "choppy" and ra[i] == "agitated" and np.isfinite(s[i]) and s[i] >= THR:
                    if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0 \
                            and np.isfinite(drift.get(coin, np.nan)):
                        r = c[i + H] / c[i] - 1.0
                        gain = -(r - drift[coin])
                        cases.append((ts.iloc[i].floor("D"), float(s[i]), float(gain)))
                    break  # once per grid cell

    n_cases = len(cases)
    days = pd.Series([x[0] for x in cases])
    n_days = int(days.nunique()) if n_cases else 0
    counts = {"case-days": n_days, "cases": n_cases}

    reading = ("A case is the first bar of each 3-bar grid cell (positions 0,3,6,... of each window) whose "
               "regime_trend is choppy and regime_agitation agitated with scaled rise >= 2 (recorded rally_fade raw "
               "value, recomputed from closes where not recorded) and with 3 bars ahead in its window; the drift is "
               "the coin's mean non-overlapping 3-bar return over all its windows; the median split puts cases "
               "strictly above the median in the upper half; 'case-days' are the distinct days carrying cases.")

    if n_days < MIN_CASE_DAYS:
        mean_val = float(np.mean([x[2] for x in cases])) if n_cases else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": mm_name, "value": mean_val, "statistic": None, "threshold": mm_thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The plan needs at least 30 case-days; only {n_days} were found.",
            "reading": reading,
        }

    g = np.array([x[2] for x in cases])
    srise = np.array([x[1] for x in cases])
    mean = float(g.mean())
    dev = pd.Series(g - mean).groupby(days.values).sum().to_numpy()
    G = len(dev)
    var_sum = float(np.sum(dev ** 2)) * (G / (G - 1) if G > 1 else 1.0)
    se = np.sqrt(var_sum) / n_cases
    t = float(mean / se) if se > 0 else (0.0 if mean == 0 else float(np.sign(mean) * np.inf))

    med = float(np.median(srise))
    up = g[srise > med]
    lo = g[srise <= med]
    if len(up) > 0 and len(lo) > 0:
        diff = float(up.mean() - lo.mean())
        sup_pass = bool(diff > 0)
    else:
        diff = None
        sup_pass = False

    if mean > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean unusual short gain is above 0 with t >= 2 and the upper half falls more than the lower half."
        else:
            status = "inconclusive"
            decided = "A confirming t, but the upper half does not fall more than the lower half, so inconclusive."
    elif mean < 0 and t <= -2:
        status = "rejected"
        decided = "Mean unusual short gain is below 0 with t <= -2: coins rise further after such rallies."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": mm_name, "value": mean,
                         "statistic": {"name": "t of the mean, cases summed by day", "value": t},
                         "threshold": mm_thr},
        "supporting_check": {"name": sc_name, "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
