import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.updown_vol.last_history_value"

    def to_dt(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            mx = np.nanmax(v.values) if len(v) else 0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def recompute_raw(df):
        # fallback only: log(mean volume on up-close days / mean volume on down-close days), last 10 bars
        c = df["close"].astype(float).values
        v = df["volume"].astype(float).values
        out = np.full(len(df), np.nan)
        for i in range(len(df)):
            if i - H < 0:
                continue
            up, dn = [], []
            for j in range(i - H + 1, i + 1):
                if c[j] > c[j - 1]:
                    up.append(v[j])
                elif c[j] < c[j - 1]:
                    dn.append(v[j])
            if up and dn:
                mu, md = np.mean(up), np.mean(dn)
                if mu > 0 and md > 0:
                    out[i] = np.log(mu / md)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(df), np.nan)
            if np.isnan(raw).any():
                rc = recompute_raw(df)
                raw = np.where(np.isnan(raw), rc, raw)
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            agree = active & (f > 0) & np.isfinite(raw) & (raw > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 10-bar excess return on forecast (forecast >= 0, in-regime grid cases)"
    thr = "confirm: slope > 0 with day-clustered t >= 2 and supporting check passes; reject: slope < 0 with t <= -2"
    sup_name = "mean 10-bar excess return of in-regime grid cases with forecast > 2 is above 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active (non-zero forecast) bars are long bars where the raw "
                           "up/down mean-volume log ratio is positive, as the plan's situation requires"
                           if n_active > 0 else "The record has no active bar to compare with the plan's situation."),
            "reading": "Situation taken as raw log ratio > 0 with a positive (long) forecast; regime excluded from this check as instructed.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            f = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = to_dt(df["timestamp"])
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                coin_rets.append(r)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(f[i]):
                    day = ts.iloc[i]
                    day = day.strftime("%Y-%m-%d") if pd.notna(day) else f"{coin}-{w}-{i}"
                    coin_cases.append((r, f[i], day))
        if coin_rets:
            mean_hold = float(np.mean(coin_rets))
            for r, fv, d in coin_cases:
                rows.append((r - mean_hold, fv, d))

    cases = pd.DataFrame(rows, columns=["y", "x", "day"])
    cases = cases[cases["x"] >= 0].reset_index(drop=True)
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    hi = cases[cases["x"] > 2]
    n_hi = int(len(hi))

    counts = {
        "in-regime grid cases": n_cases,
        "distinct days": n_days,
        "in-regime grid cases with forecast above 2": n_hi,
    }

    # slope with day-clustered t
    slope, tval = None, None
    if n_cases >= 3:
        x = cases["x"].values.astype(float)
        y = cases["y"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            slope = float(np.sum(xc * (y - y.mean())) / sxx)
            e = (y - y.mean()) - slope * xc
            g = pd.Series(xc * e).groupby(cases["day"].values).sum().values
            G = len(g)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(g ** 2)) / sxx ** 2
                if var > 0:
                    tval = float(slope / np.sqrt(var))

    sup_val = float(hi["y"].mean()) if n_hi > 0 else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    reading = ("Cases are rising-calm bars on each window's 0,10,20,... grid with a full 10-bar forward return in the "
               "window and forecast >= 0; the coin's mean is the mean of all its grid 10-bar returns over all windows; "
               "the slope is OLS with intercept and its t uses day-clustered errors (per-day sums of score, G/(G-1) correction).")

    if n_cases < 100 or n_days < 100 or n_hi < 40:
        missing = []
        if n_cases < 100:
            missing.append(f"{n_cases} in-regime grid cases (< 100)")
        if n_days < 100:
            missing.append(f"{n_days} distinct days (< 100)")
        if n_hi < 40:
            missing.append(f"{n_hi} cases with forecast above 2 (< 40)")
        status = "not observable"
        decided = "Minimum count not reached: " + "; ".join(missing) + "."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in the forecast), so neither rule is met."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t of 2 or more and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t of 2 or more but the supporting check fails, which the plan calls inconclusive."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "day-clustered t of the slope", "value": tval} if tval is not None else None),
            "threshold": thr,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
