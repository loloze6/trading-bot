import json
import numpy as np
import pandas as pd

H = 14
COMP_ID = "jump_share"
PERIOD = 28


def _to_dt(s):
    s = pd.Series(s)
    if pd.api.types.is_numeric_dtype(s):
        v = pd.to_numeric(s, errors="coerce")
        med = np.nanmedian(v.values) if len(v) else 0
        unit = "ms" if med > 1e11 else "s"
        return pd.to_datetime(v, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True, errors="coerce")


def _parse_cell(cell):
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
    c = d.get(COMP_ID)
    if isinstance(c, dict):
        v = c.get("last_history_value", np.nan)
    else:
        v = d.get(COMP_ID + ".last_history_value", np.nan)
    try:
        return float(v)
    except Exception:
        return np.nan


def _raw_values(df):
    col = "debug_info.components.%s.last_history_value" % COMP_ID
    if col in df.columns:
        return pd.to_numeric(df[col], errors="coerce").values.astype(float)
    if "debug_info.components" in df.columns:
        return np.array([_parse_cell(c) for c in df["debug_info.components"].values], dtype=float)
    return np.full(len(df), np.nan)


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            raw = _raw_values(df)
            # fallback where the component is not recorded: the window rose over 28 bars
            rose = np.full(len(df), np.nan)
            for i in range(PERIOD, len(df)):
                if np.isfinite(close[i]) and np.isfinite(close[i - PERIOD]):
                    rose[i] = 1.0 if close[i] > close[i - PERIOD] else 0.0
            situ = np.where(np.isfinite(raw), (raw > 0).astype(float), rose)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (situ == 1.0) & (fc < 0)).sum())
            prepared[coin][w] = (df, close, fc)

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "OLS slope of 14-bar excess return on short size (calm, non-overlapping grid)"
    threshold = "confirm: t <= -2 with supporting check passing; reject: t >= +2; else inconclusive; min 100 cases on 60 days"
    sup_name = "mean position-signed excess return (minus y) > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active_bars": int(n_active), "active_bars_in_situation_short": int(n_agree)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars on which the coin's "
                          "28-day window rose (positive top-3 share), as the Fidelity's situation and side require.",
            "reading": "The situation is a positive raw top-3 share (recorded last_history_value, or a 28-bar rise "
                       "from prices where unrecorded) with a negative forecast; regime is left to the regime columns.",
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in prepared.items():
        # coin's mean 14-bar return over all its windows (holding), on the non-overlapping grid
        all_rets = []
        cand = []
        for w, (df, close, fc) in wins.items():
            n = len(df)
            ts = _to_dt(df["timestamp"]) if "timestamp" in df.columns else pd.Series([pd.NaT] * n)
            agit = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else np.array([""] * n)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                all_rets.append(r)
                if agit[i] == "calm" and np.isfinite(fc[i]) and fc[i] < 0:
                    t = ts.iloc[i]
                    day = t.strftime("%Y-%m-%d") if pd.notna(t) else "%s_%s_%d" % (coin, w, i)
                    cand.append((-fc[i], r, day))
        if not all_rets:
            continue
        mu = float(np.mean(all_rets))
        for x, r, day in cand:
            xs.append(x)
            ys.append(r - mu)
            days.append(day)

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days)))
    counts = {"independent cases": n_cases, "distinct days": n_days}

    slope = None
    tval = None
    sup_val = float(np.mean(-y)) if n_cases > 0 else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    if n_cases >= 3:
        xm, ym = x.mean(), y.mean()
        sxx = float(np.sum((x - xm) ** 2))
        if sxx > 0:
            b = float(np.sum((x - xm) * (y - ym)) / sxx)
            a = ym - b * xm
            e = y - a - b * x
            sc = pd.Series((x - xm) * e).groupby(pd.Series(days)).sum().values
            G = len(sc)
            if G > 1:
                var_b = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / sxx ** 2
                se = np.sqrt(var_b)
                slope = b
                tval = float(b / se) if se > 0 else None
            else:
                slope = b

    reading = ("Cases are bars at grid positions 0,14,28,... of each window with regime_agitation 'calm', a "
               "forecast below 0 and a close 14 bars later in the same window; the coin's mean is over the same "
               "grid on all its windows; the slope's t is a day-clustered (cases of a UTC day summed) sandwich "
               "standard error with G/(G-1) correction; the minimum counts make the status 'not observable'.")

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t, day-clustered", "value": tval} if tval is not None else None),
            "threshold": threshold}
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}
    sc_out = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = ("The minimum of 100 independent cases on at least 60 distinct days is not reached "
                   "(%d cases on %d days)." % (n_cases, n_days))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope's t is -2 or less and the mean position-signed excess return is above 0."
        else:
            status = "inconclusive"
            decided = "The slope's t is -2 or less but the supporting check fails, which the plan calls inconclusive."
    elif tval >= 2:
        status = "rejected"
        decided = "The slope's t is +2 or more: a larger short size goes with a higher excess return."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": sc_out,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
