import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    COMP = "vol_growth"
    MIN_CASES = 60

    def _get_raw_from_cell(cell):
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
        if c is None and "components" in d and isinstance(d["components"], dict):
            c = d["components"].get(COMP)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            v = float(v)
        except Exception:
            return np.nan
        return v

    def _raw_series(df):
        flat = "debug_info.components." + COMP + ".last_history_value"
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce").astype(float)
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_get_raw_from_cell).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index, dtype=float)
        # where not recorded, recompute from the window's volumes
        vol = pd.to_numeric(df["volume"], errors="coerce").astype(float)
        m_recent = vol.rolling(30, min_periods=30).mean()
        m_prior = vol.shift(30).rolling(30, min_periods=30).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            rec = np.log(m_recent / m_prior)
        rec = rec.replace([np.inf, -np.inf], np.nan)
        raw = raw.where(raw.notna(), rec)
        return raw

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _raw_series(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            ok = active & raw.notna() & (raw != 0) & (np.sign(fc) == -np.sign(raw))
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "t of the slope of next 20-bar excess return on forecast"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; min 60 grid cases in the regime"
    reading = ("The situation check compares the forecast's sign with minus the sign of the raw log volume ratio "
               "(recorded value, recomputed from the window's volumes where missing); the sample is the grid bars "
               "(positions 0, 20, 40, ... of each window) with a non-zero forecast and regime_trend 'rising' and "
               "regime_agitation 'agitated' and a 20-bar forward return inside the window; the drift is the coin's mean "
               "20-bar return over the same grid of all its windows; OLS with intercept, ordinary slope t.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases in the regime": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast have a forecast whose sign is opposite "
                           "to the log volume change (short when volume grew, long when it shrank), as the Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs = []
    ys_raw = []
    coins_of = []
    drift = {}
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            tr = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array([""] * len(df))
            ag = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else np.array([""] * len(df))
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                f = fc[t]
                if np.isfinite(f) and f != 0 and tr[t] == "rising" and ag[t] == "agitated":
                    xs.append(float(f))
                    ys_raw.append(r)
                    coins_of.append(coin)
        drift[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    x = np.array(xs, dtype=float)
    y = np.array([ys_raw[i] - drift[coins_of[i]] for i in range(len(ys_raw))], dtype=float)
    m = np.isfinite(x) & np.isfinite(y)
    x, y = x[m], y[m]
    n_cases = int(len(x))

    slope = None
    tval = None
    if n_cases >= 3:
        xm, ym = x.mean(), y.mean()
        sxx = float(np.sum((x - xm) ** 2))
        if sxx > 0:
            b = float(np.sum((x - xm) * (y - ym)) / sxx)
            a = ym - b * xm
            resid = y - a - b * x
            s2 = float(np.sum(resid ** 2) / (n_cases - 2))
            se = np.sqrt(s2 / sxx) if s2 > 0 else 0.0
            slope = b
            if se > 0:
                tval = float(b / se)

    counts = {"grid cases in the regime": n_cases}
    agree_out = None if agreement is None else float(agreement)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases in the regime, fewer than the plan's minimum of 60."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast or residuals), so neither rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 (plan's confirm rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (plan's reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (plan's inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agree_out, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": None if tval is None else float(tval),
            "statistic": None if tval is None else {"name": "OLS slope t", "value": float(tval)},
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
