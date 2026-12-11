import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.weak_no_climax.last_history_value"
    FALL_PERIOD = 20

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = _num(df["forecast"]).values
            close = _num(df["close"]).values
            raw = _num(df[RAW]).values if RAW in df.columns else np.full(len(df), np.nan)
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                r = raw[i]
                if np.isfinite(r):
                    fell = r > 0
                elif i - FALL_PERIOD >= 0 and np.isfinite(close[i]) and np.isfinite(close[i - FALL_PERIOD]):
                    fell = close[i] / close[i - FALL_PERIOD] - 1 < 0
                else:
                    fell = False
                if fell and f < 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    reading = ("The situation is a 20-day fall, read as the raw component value above 0 (from closes when the raw value is "
               "missing), with the expected side short and the regime left out of the check; the drift is each coin's mean "
               "10-bar return on the non-overlapping grid of all its windows, kept fixed when windows are left out; "
               "'each window' in the supporting check is a window label (w1..wN) removed across all coins at once; "
               "the t clusters the weighted deviations by calendar day (UTC); the minimum counts lead to 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars after a 20-day fall "
                           f"({n_agree} of {n_active}): the config's forecast does not follow the plan's situation and side."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # normal 10-bar drift per coin, over all windows, non-overlapping grid
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = _num(df["close"]).values
            for i in range(0, len(close) - H, H):
                a, b = close[i], close[i + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (window, day, excess, weight)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = _num(df["close"]).values
            fc = _num(df["forecast"]).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for i in range(0, len(df) - H, H):
                f = fc[i]
                if not np.isfinite(f) or f >= 0:
                    continue
                a, b = close[i], close[i + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0) or pd.isna(ts.iloc[i]):
                    continue
                r = b / a - 1
                x = -(r - drift[coin])
                cases.append((str(w), ts.iloc[i].floor("D"), float(x), float(abs(f))))

    def wmean_t(cs):
        if not cs:
            return np.nan, np.nan
        x = np.array([c[2] for c in cs])
        wt = np.array([c[3] for c in cs])
        sw = wt.sum()
        if sw <= 0:
            return np.nan, np.nan
        m = float((wt * x).sum() / sw)
        dev = pd.Series(wt * (x - m)).groupby([c[1] for c in cs]).sum().values
        g = len(dev)
        if g < 2:
            return m, np.nan
        var = (g / (g - 1)) * np.sum(dev ** 2) / sw ** 2
        se = np.sqrt(var)
        t = float(m / se) if se > 0 else np.nan
        return m, t

    n_cases = len(cases)
    n_days = len(set(c[1] for c in cases))
    m, t = wmean_t(cases)

    windows = sorted(set(c[0] for c in cases))
    loo = []
    for w in windows:
        mw, _ = wmean_t([c for c in cases if c[0] != w])
        loo.append(mw)
    if loo:
        loo_min = float(np.nanmin(loo)) if np.any(np.isfinite(loo)) else np.nan
        check_pass = bool(all(np.isfinite(v) and v > 0 for v in loo))
    else:
        loo_min = np.nan
        check_pass = None

    def _f(v):
        return float(v) if v is not None and np.isfinite(v) else None

    counts = {"independent grid cases with a non-zero forecast": int(n_cases),
              "distinct days": int(n_days)}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided_by = (f"The plan's minimum is not reached: {n_cases} independent grid cases (needs 30) "
                      f"on {n_days} distinct days (needs 20).")
    elif np.isfinite(m) and np.isfinite(t) and m > 0 and t >= 2 and check_pass:
        status = "confirmed"
        decided_by = ("Confirm: the weighted mean short-side excess return is above 0 with t >= 2, "
                      "and it stays above 0 with every window left out.")
    elif np.isfinite(m) and np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided_by = "Reject: the weighted mean short-side excess return is below 0 with t <= -2."
    elif np.isfinite(t) and t >= 2 and not check_pass:
        status = "inconclusive"
        decided_by = "Inconclusive: t >= 2 but the weighted mean does not stay above 0 with every window left out."
    else:
        status = "inconclusive"
        decided_by = "Inconclusive: t is between -2 and 2 (or cannot be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "|forecast|-weighted mean 10-bar short-side excess return over the coin's normal drift",
            "value": _f(m),
            "statistic": {"name": "t of the weighted mean, cases of one day summed", "value": _f(t)} if _f(t) is not None else None,
            "threshold": "confirm: above 0 with t >= 2 and the check passing; reject: below 0 with t <= -2",
        },
        "supporting_check": {
            "name": "lowest weighted mean with one window left out (must stay above 0)",
            "value": _f(loo_min),
            "passed": check_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
