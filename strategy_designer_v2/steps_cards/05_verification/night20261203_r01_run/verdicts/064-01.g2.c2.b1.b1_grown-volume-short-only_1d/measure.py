import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    COMP = "vol_growth"

    def _raw_component(df):
        """Raw last_history_value of the vol_growth component, NaN where not recorded."""
        n = len(df)
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(n, np.nan)
        if "debug_info.components" not in df.columns:
            return out
        col = df["debug_info.components"].to_numpy()
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val)
                    except (TypeError, ValueError):
                        pass
        return out

    def _recompute(df):
        """ln(mean vol t-29..t / mean vol t-59..t-30), inside the window only."""
        v = pd.to_numeric(df["volume"], errors="coerce").astype(float)
        recent = v.rolling(30, min_periods=30).mean()
        prior = recent.shift(30)
        with np.errstate(divide="ignore", invalid="ignore"):
            r = np.log(recent.to_numpy() / prior.to_numpy())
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
            raw = _raw_component(df)
            rec = _recompute(df)
            raw = np.where(np.isnan(raw), rec, raw)
            trend = df["regime_trend"].astype(str).to_numpy()
            agit = df["regime_agitation"].astype(str).to_numpy()
            in_regime = (trend == "rising") & (agit == "agitated")
            grown = np.where(np.isnan(raw), False, raw > 0)
            situation = in_regime & grown
            active = np.where(np.isnan(fc), False, fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean of -forecast/10 x drift-adjusted 20-bar return, grid cases with forecast < 0"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars in a rising agitated "
                           "regime with grown 30-day volume, so the config does not do what the Fidelity says"
                           if n_active > 0 else "The forecast is never non-zero, so the plan's situation is never traded."),
            "reading": "Situation = regime_trend rising and regime_agitation agitated and raw log volume growth > 0 "
                       "(recomputed from volume inside the window where not recorded); expected side short.",
        }

    # ---------- 2. coin drift: mean 20-bar return on the grid of all windows ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. cases ----------
    prods, adj, absf, days = [], [], [], []
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for p in range(0, len(df) - H, H):
                f = fc[p]
                if not np.isfinite(f) or f >= 0:
                    continue
                if not (np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0):
                    continue
                if pd.isna(ts.iloc[p]):
                    continue
                r = c[p + H] / c[p] - 1.0
                a = r - drift[coin]
                prods.append(-f / 10.0 * a)
                adj.append(a)
                absf.append(abs(f))
                days.append(ts.iloc[p].strftime("%Y-%m-%d"))

    n_cases = len(prods)
    n_days = len(set(days))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean = float(np.mean(prods)) if n_cases > 0 else None
    tstat = None
    if n_cases > 0 and n_days > 1:
        x = np.asarray(prods, dtype=float)
        dev = pd.Series(x - mean).groupby(pd.Series(days)).sum().to_numpy()
        var = (dev ** 2).sum() * n_days / (n_days - 1)
        se = np.sqrt(var) / n_cases
        if se > 0:
            tstat = float(mean / se)

    sup_val, sup_pass = None, None
    if n_cases > 0:
        af = np.asarray(absf)
        aa = np.asarray(adj)
        med = np.median(af)
        hi, lo = aa[af > med], aa[af <= med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val < 0)
        else:
            sup_pass = False

    reading = ("Cases are grid bars (0, 20, 40, ... of each window) with forecast < 0 and a close 20 bars later in the same "
               "window; the drift is the coin's mean 20-bar return on that grid over all its windows; the t uses deviations "
               "summed per UTC day; the supporting check splits cases at the median |forecast| (above vs at-or-below); the "
               "plan's minimum of 30 cases on 30 distinct days is applied as 'not observable' per the workflow.")

    base = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": ({"name": "t of the mean, cases of one day summed", "value": tstat}
                                       if tstat is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "drift-adjusted 20-bar return, |forecast| above median minus at/below median",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < 30 or n_days < 30:
        base["status"] = "not observable"
        base["decided_by"] = ("The plan needs at least 30 cases on at least 30 distinct days; the record has %d cases on %d days."
                              % (n_cases, n_days))
        return base

    if tstat is None:
        base["status"] = "inconclusive"
        base["decided_by"] = "The t of the main measure could not be computed, so neither the confirm nor the reject rule is met."
        return base

    if mean > 0 and tstat >= 2:
        if sup_pass:
            base["status"] = "confirmed"
            base["decided_by"] = "The main measure's mean is positive with t >= 2 and the supporting check is below 0 (confirm rule)."
        else:
            base["status"] = "inconclusive"
            base["decided_by"] = "The main measure meets the confirm rule (mean > 0, t >= 2) but the supporting check fails, which the plan calls inconclusive."
    elif mean < 0 and tstat <= -2:
        base["status"] = "rejected"
        base["decided_by"] = "The main measure's mean is negative with t <= -2 (reject rule)."
    else:
        base["status"] = "inconclusive"
        base["decided_by"] = "The main measure's t lies between -2 and 2 (inconclusive rule)."
    return base
