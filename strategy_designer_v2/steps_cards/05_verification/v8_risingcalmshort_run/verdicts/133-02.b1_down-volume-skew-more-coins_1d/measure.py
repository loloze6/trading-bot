import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "down_up_skew"
    H = 3
    MIN_CASES = 100
    MIN_DAYS = 60

    def _parse_comp(cell):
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
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        v = d.get(COMP + ".last_history_value")
        try:
            return float(v) if v is not None else np.nan
        except Exception:
            return np.nan

    def _raw_values(df):
        flat = "debug_info.components." + COMP + ".last_history_value"
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        elif "debug_info.components" in df.columns:
            raw = np.array([_parse_comp(c) for c in df["debug_info.components"]], dtype=float)
        else:
            raw = np.full(len(df), np.nan)
        # Fallback: recompute from prices where not recorded (inside the window only)
        if np.isnan(raw).any():
            close = pd.to_numeric(df["close"], errors="coerce")
            vol = pd.to_numeric(df["volume"], errors="coerce")
            chg = close.diff()
            down = (chg < 0).astype(float).where(chg.notna())
            up = (chg > 0).astype(float).where(chg.notna())
            dv = (vol * down).rolling(10, min_periods=10).sum()
            dn = down.rolling(10, min_periods=10).sum()
            uv = (vol * up).rolling(10, min_periods=10).sum()
            un = up.rolling(10, min_periods=10).sum()
            with np.errstate(divide="ignore", invalid="ignore"):
                md = dv / dn.replace(0, np.nan)
                mu = uv / un.replace(0, np.nan)
                rec = np.log(md / mu)
            rec = rec.replace([np.inf, -np.inf], np.nan).to_numpy(dtype=float)
            raw = np.where(np.isnan(raw), rec, raw)
        return raw

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc < 0) & np.isfinite(raw) & (raw > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean of forecast/10 x 3-bar excess return (short cases, rising calm)"
    threshold = "confirm: positive with t >= 2 and supporting check passes; reject: negative with t <= -2"
    sup_name = "mean excess return, larger-|forecast| half minus smaller half, below 0"
    reading = ("Situation = raw log down/up volume skew > 0 with forecast < 0 (regime excluded); "
               "t clusters cases by UTC day (per-day summed deviations, m/(m-1) correction) around the mean over cases; "
               "the larger-short half is |forecast| strictly above the median, the smaller half at or below it; "
               "the coin's mean 3-bar return is over the non-overlapping grid of all its windows; "
               "a missing minimum count gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where down-day volume "
                           "outweighs up-day volume over 10 days, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    cases = []  # (day, forecast, excess)
    for coin, wins in bars.items():
        grid_rets = []
        grid_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                grid_rows.append((ts.iloc[i].normalize(), fc[i], tr[i], ag[i], r))
        if not grid_rets:
            continue
        mean_r = float(np.mean(grid_rets))
        for day, f, t_, a_, r in grid_rows:
            if t_ == "rising" and a_ == "calm" and np.isfinite(f) and f < 0:
                cases.append((day, float(f), r - mean_r))

    n_cases = len(cases)
    days = pd.Series([c[0] for c in cases]) if cases else pd.Series([], dtype="datetime64[ns, UTC]")
    n_days = int(days.nunique()) if n_cases else 0
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    value = None
    tstat = None
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        f_arr = np.array([c[1] for c in cases])
        ex_arr = np.array([c[2] for c in cases])
        x = f_arr / 10.0 * ex_arr
        value = float(np.mean(x))
        dev = pd.Series(x - value).groupby(days.values).sum().to_numpy()
        m = len(dev)
        if m > 1:
            var = (dev ** 2).sum() / (n_cases ** 2) * (m / (m - 1))
            se = np.sqrt(var)
            tstat = float(value / se) if se > 0 else None
        absf = np.abs(f_arr)
        med = np.median(absf)
        big = absf > med
        small = ~big
        if big.sum() > 0 and small.sum() > 0:
            sup_val = float(ex_arr[big].mean() - ex_arr[small].mean())
            sup_pass = bool(sup_val < 0)
        else:
            sup_pass = False

    main = {"name": main_name, "value": value,
            "statistic": ({"name": "t of the mean, cases clustered by day", "value": tstat}
                          if tstat is not None else None),
            "threshold": threshold}
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of 100 cases on 60 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main measure is positive with t >= 2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The main measure is positive with t >= 2 but the supporting check fails."
    elif value < 0 and tstat <= -2:
        status = "rejected"
        decided = "The main measure is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
