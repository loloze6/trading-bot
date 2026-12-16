import json
import numpy as np
import pandas as pd


COMP_ID = "down_up_vol_skew"
HORIZON = 3
MIN_CASES = 100


def _parse_comp(cell):
    """Return the component's last_history_value from a debug_info.components cell, or nan."""
    if cell is None:
        return np.nan
    if isinstance(cell, float) and np.isnan(cell):
        return np.nan
    d = cell
    if isinstance(cell, str):
        try:
            d = json.loads(cell)
        except Exception:
            return np.nan
    if not isinstance(d, dict):
        return np.nan
    c = d.get(COMP_ID)
    if not isinstance(c, dict):
        return np.nan
    v = c.get("last_history_value")
    try:
        return float(v)
    except Exception:
        return np.nan


def _raw_values(df):
    """Raw DownUpVolumeSkew value per bar: from the record, else recomputed from prices."""
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        raw = pd.to_numeric(df[flat], errors="coerce").astype(float)
    elif "debug_info.components" in df.columns:
        raw = df["debug_info.components"].apply(_parse_comp).astype(float)
    else:
        raw = pd.Series(np.nan, index=df.index, dtype=float)

    # Fallback: recompute inside the window.
    # ln(mean volume on down-close days / mean volume on up-close days), last 10 bars.
    close = df["close"].astype(float).values
    vol = df["volume"].astype(float).values
    n = len(df)
    rec = np.full(n, np.nan)
    chg = np.full(n, np.nan)
    chg[1:] = close[1:] - close[:-1]
    for i in range(n):
        lo = i - 10 + 1
        if lo < 1:
            continue
        c = chg[lo:i + 1]
        v = vol[lo:i + 1]
        dn = v[c < 0]
        up = v[c > 0]
        if len(dn) == 0 or len(up) == 0:
            if len(dn) > 0 and len(up) == 0:
                rec[i] = np.inf
            elif len(up) > 0 and len(dn) == 0:
                rec[i] = -np.inf
            continue
        md, mu = dn.mean(), up.mean()
        if md > 0 and mu > 0:
            rec[i] = np.log(md / mu)
        elif md > 0 and mu == 0:
            rec[i] = np.inf
        elif md == 0 and mu > 0:
            rec[i] = -np.inf

    raw_vals = raw.values.copy()
    miss = np.isnan(raw_vals)
    raw_vals[miss] = rec[miss]
    return raw_vals


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            raw = _raw_values(df)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            situ = np.where(np.isnan(raw), False, raw > 0)  # down-day volume heavier than up-day
            n_agree += int((active & situ & (fc < 0)).sum())  # expected side: short

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    reading_base = (
        "The situation is a positive raw 10-day log down/up volume skew (recomputed from closes and volumes "
        "where unrecorded) with a short forecast; cases are grid bars (positions 0,3,6,... of each window) "
        "with regime_trend 'rising', regime_agitation 'calm', forecast < 0 and a 3-bar forward return "
        "inside the window; the coin's mean is the mean of its 3-bar returns on the same grid over all its "
        "windows; the t is cluster-by-day: weighted deviations w*(x-m) summed per UTC day, "
        "se = sqrt(D/(D-1) * sum of squared day sums) / sum of weights."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars where down-day "
                           "mean volume exceeds up-day mean volume over 10 days, so the config does not do "
                           "what the plan's Fidelity says."),
            "reading": reading_base,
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
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, HORIZON):
                if i + HORIZON >= n:
                    continue
                c0, c1 = close[i], close[i + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if tr[i] == "rising" and ag[i] == "calm" and np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((r, abs(fc[i]), ts.iloc[i].floor("D")))
        if not coin_rets:
            continue
        mean_r = float(np.mean(coin_rets))
        for r, wgt, day in coin_cases:
            rows.append((-(r - mean_r), wgt, day))

    n_cases = len(rows)
    n_days = len(set(r[2] for r in rows)) if rows else 0
    counts = {"independent cases": int(n_cases), "days": int(n_days)}

    threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; else inconclusive; at least 100 independent cases"
    name = "|forecast|-weighted mean short-side 3-bar excess return over coin drift"

    value = None
    tstat = None
    if n_cases > 0:
        x = np.array([r[0] for r in rows])
        wts = np.array([r[1] for r in rows])
        days = pd.Series([r[2] for r in rows])
        sw = wts.sum()
        if sw > 0:
            m = float((wts * x).sum() / sw)
            value = m
            dev = pd.Series(wts * (x - m)).groupby(days.values).sum().values
            D = len(dev)
            if D > 1:
                var = (D / (D - 1.0)) * float((dev ** 2).sum()) / (sw ** 2)
                se = np.sqrt(var)
                if se > 0:
                    tstat = float(m / se)

    main = {
        "name": name,
        "value": value,
        "statistic": {"name": "t of the weighted mean, cases of one day summed", "value": tstat} if tstat is not None else None,
        "threshold": threshold,
    }

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 100 independent cases (grid cells with forecast < 0 in the rising calm regime) were reached."
    elif value is None or tstat is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tstat >= 2:
        status = "confirmed"
        decided = "The weighted mean short-side excess return is above 0 with a t of 2 or more (confirm rule)."
    elif value < 0 and tstat <= -2:
        status = "rejected"
        decided = "The weighted mean short-side excess return is below 0 with a t of -2 or less (reject rule)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and +2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
