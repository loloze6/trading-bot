import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    COMP = "vol_growth"

    # ---------- helpers ----------
    def _raw_from_debug(df):
        """Recorded raw value (last_history_value) of the component, NaN where not recorded."""
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val)
                    except (TypeError, ValueError):
                        pass
        return out

    def _raw_from_prices(df):
        """ln(mean vol t-29..t / mean vol t-59..t-30), inside the window only."""
        vol = pd.to_numeric(df["volume"], errors="coerce")
        recent = vol.rolling(30, min_periods=30).mean()
        prior = vol.shift(30).rolling(30, min_periods=30).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            r = np.log(recent.to_numpy(dtype=float) / prior.to_numpy(dtype=float))
        r[~np.isfinite(r)] = np.nan
        return r

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_from_debug(df)
            miss = np.isnan(raw)
            if miss.any():
                rec = _raw_from_prices(df)
                raw = np.where(miss, rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            # expected side: short when volume grew (raw > 0), long when it shrank (raw < 0)
            ok = active & np.isfinite(raw) & (raw != 0) & (np.sign(fc) == -np.sign(raw))
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "pooled OLS slope of 20-bar forward return minus coin drift on forecast, in-regime grid bars"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 30 independent 20-bar cases in regime"
    reading = ("Regression includes an intercept; 'recorded forecast' means a non-missing forecast (zeros kept); "
               "the regime is regime_trend == 'rising' and regime_agitation == 'agitated'; the drift is the mean of each "
               "coin's 20-bar returns on the non-overlapping grid of all its windows; the plan's 'fewer than 30 cases' "
               "rule is reported as 'not observable' per the workflow; situation agreement counts active bars whose "
               "forecast sign is opposite the raw log volume ratio's sign (raw recomputed from volume only where unrecorded).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent 20-bar cases in the regime": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of active bars have a forecast short when 30-day volume grew and long when it "
                           "shrank (agreement %s)." % (None if agreement is None else round(agreement, 4))),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                ret = c1 / c0 - 1.0
                in_reg = (tr[t] == "rising") and (ag[t] == "agitated")
                grid_rows.append((ret, fc[t], in_reg))
        if not grid_rows:
            continue
        drift = float(np.mean([r[0] for r in grid_rows]))
        for ret, f, in_reg in grid_rows:
            if in_reg and np.isfinite(f):
                xs.append(float(f))
                ys.append(ret - drift)

    n_cases = len(xs)
    counts = {"independent 20-bar cases in the regime": n_cases}

    slope = None
    tstat = None
    if n_cases >= 3:
        x = np.asarray(xs)
        y = np.asarray(ys)
        xm = x.mean()
        sxx = float(np.sum((x - xm) ** 2))
        if sxx > 0:
            b = float(np.sum((x - xm) * (y - y.mean())) / sxx)
            a = float(y.mean() - b * xm)
            resid = y - (a + b * x)
            s2 = float(np.sum(resid ** 2) / (n_cases - 2))
            se = np.sqrt(s2 / sxx) if s2 > 0 else 0.0
            slope = b
            tstat = float(b / se) if se > 0 else (float(np.sign(b)) * np.inf if b != 0 else 0.0)

    stat = None if tstat is None else {"name": "OLS slope t", "value": float(tstat)}

    if n_cases < 30:
        status = "not observable"
        decided = "Fewer than the plan's minimum of 30 independent 20-bar cases in the regime (%d)." % n_cases
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope could not be estimated (no variation in the forecast), so neither rule is met."
    elif slope > 0 and tstat >= 2:
        status = "confirmed"
        decided = "Confirm rule: the slope is positive with t >= 2."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "Reject rule: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the t lies between -2 and 2."

    if tstat is not None and not np.isfinite(tstat):
        stat = {"name": "OLS slope t", "value": float(np.sign(tstat) * 1e9)}

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": slope, "statistic": stat, "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
