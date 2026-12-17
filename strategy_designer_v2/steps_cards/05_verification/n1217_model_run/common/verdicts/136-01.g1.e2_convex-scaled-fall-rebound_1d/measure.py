import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    THR = 5.0
    MIN_DAYS = 30
    COMP = "scaled_fall"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_components(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # fallback where not recorded: the day's return (same sign as the scaled return), inside the window
        close = pd.to_numeric(df["close"], errors="coerce")
        r1 = close / close.shift(1) - 1.0
        raw = raw.where(raw.notna(), r1)
        return raw

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the forecast never speaks, so it cannot be checked against the plan's situation (a one-day fall, long)."
                           if agreement is None else
                           "Fewer than 90% of the bars with a non-zero forecast are one-day falls (negative raw scaled return) with a long forecast, as the Fidelity's situation and side require."),
            "reading": "The situation is a negative raw scaled_fall value (the day's return over its 20-day swing) and the expected side is long (forecast > 0); the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    coin_all = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array([""] * len(df))
            ra = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else np.array([""] * len(df))
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c2 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c2)) or c0 == 0:
                    continue
                r = c2 / c0 - 1.0
                allr.append(r)
                rows.append({
                    "coin": coin, "ret": r, "fc": fc[i],
                    "inreg": (rt[i] == "choppy") and (ra[i] == "agitated"),
                    "day": ts.iloc[i].normalize(),
                })
        coin_all[coin] = float(np.mean(allr)) if len(allr) else np.nan

    df = pd.DataFrame(rows)
    if len(df) == 0:
        df = pd.DataFrame(columns=["coin", "ret", "fc", "inreg", "day"])
    df["excess"] = df["ret"] - df["coin"].map(coin_all)
    df = df[np.isfinite(df["excess"].astype(float)) & df["fc"].notna()]

    hi = df[df["inreg"].astype(bool) & (df["fc"] >= THR)]
    lo = df[df["inreg"].astype(bool) & (df["fc"] > 0) & (df["fc"] < THR)]

    n_hi = int(len(hi))
    days_hi = int(hi["day"].nunique()) if n_hi else 0
    n_lo = int(len(lo))

    counts = {
        "independent cases (distinct days) with forecast >= 5": days_hi,
        "cases with forecast >= 5": n_hi,
        "cases with 0 < forecast < 5": n_lo,
    }
    reading = ("Cases are bars at grid positions 0, 2, 4, ... of each window whose regime_trend is 'choppy' and regime_agitation is 'agitated', "
               "with a 2-bar return inside the window, minus the coin's mean 2-bar return on the same grid over all its windows; "
               "the main t is the day-clustered t (deviations summed per UTC day, with a G/(G-1) correction), and the supporting check passes when the high-minus-low mean difference is above 0.")
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2; at least 30 distinct days with forecast >= 5"

    # main measure
    mean_hi = None
    t_hi = None
    if n_hi >= 1:
        e = hi["excess"].astype(float).values
        m = float(np.mean(e))
        mean_hi = m
        g = hi.assign(dev=hi["excess"].astype(float) - m).groupby("day")["dev"].sum().values
        G = len(g)
        if G >= 2:
            se = np.sqrt(G / (G - 1.0) * np.sum(g ** 2)) / n_hi
            t_hi = float(m / se) if se > 0 else None

    # supporting check
    diff = None
    welch = None
    sup_pass = None
    if n_hi >= 1 and n_lo >= 1:
        a = hi["excess"].astype(float).values
        b = lo["excess"].astype(float).values
        diff = float(np.mean(a) - np.mean(b))
        if n_hi >= 2 and n_lo >= 2:
            tt = stats.ttest_ind(a, b, equal_var=False)
            welch = float(tt.statistic) if np.isfinite(tt.statistic) else None
        sup_pass = bool(diff > 0)
    elif n_hi >= 1:
        sup_pass = False

    main = {
        "name": "mean excess 2-day return after forecast >= 5 in choppy agitated regime",
        "value": mean_hi,
        "statistic": {"name": "day-clustered t of the mean", "value": t_hi} if t_hi is not None else None,
        "threshold": threshold,
    }
    support = {
        "name": "excess 2-day return, forecast >= 5 minus 0 < forecast < 5 (Welch t %s)" % (
            "%.3f" % welch if welch is not None else "n/a"),
        "value": diff,
        "passed": sup_pass,
    }

    if days_hi < MIN_DAYS:
        status = "not observable"
        decided = "Only %d distinct days with forecast >= 5, under the plan's minimum of 30 independent cases." % days_hi
    elif t_hi is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed, so it meets neither the confirm nor the reject rule."
    elif mean_hi > 0 and t_hi >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main measure's mean is above 0 with t >= 2 and the supporting check passes (difference above 0)."
        else:
            status = "inconclusive"
            decided = "The main measure's mean is above 0 with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif mean_hi < 0 and t_hi <= -2:
        status = "rejected"
        decided = "The main measure's mean is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
