import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    COMP = "peak_age"
    MIN_CASES = 30
    MIN_DAYS = 30

    # ---------- helpers ----------
    def _to_dict(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                try:
                    d = json.loads(v.replace("'", '"').replace("None", "null")
                                   .replace("nan", "NaN"))
                    return d if isinstance(d, dict) else None
                except Exception:
                    return None
        return None

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].tolist()):
            d = _to_dict(v)
            if not d:
                continue
            c = d.get(COMP)
            c = _to_dict(c) if not isinstance(c, dict) else c
            if not c:
                continue
            x = c.get("last_history_value")
            try:
                out[i] = float(x) if x is not None else np.nan
            except Exception:
                pass
        return out

    def _days(ts):
        s = pd.Series(ts)
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if s.abs().max() > 1e11 else "s"
            d = pd.to_datetime(s, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True, errors="coerce")
        return d.dt.strftime("%Y-%m-%d").to_numpy()

    # ---------- prepare ----------
    total_active = 0
    agree_active = 0
    baseline = {}
    prepared = {}
    for coin, wins in bars.items():
        grid_rets = []
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _raw_values(df)
            n = len(df)
            # baseline grid returns
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] != 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            # situation: recorded raw age of the cleared 365-close peak in 1..365,
            # and the close strictly above every prior close available in the window (<=365 back)
            prior_max = pd.Series(close).shift(1).rolling(365, min_periods=1).max().to_numpy()
            price_ok = np.where(np.isfinite(prior_max), close > prior_max, True)
            situation = (raw >= 1) & (raw <= 365) & price_ok
            active = fc != 0
            total_active += int(active.sum())
            agree_active += int((active & situation & (fc > 0)).sum())
            prepared[coin][w] = (df, close, fc, raw)
        baseline[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    agreement = (agree_active / total_active) if total_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean 20-bar excess return over holding on clearing-bar cases"
    threshold = "confirm: mean > 0 with t >= 2 and older-minus-younger > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars on a close strictly "
                          "above the prior 365-day closing high (recorded peak age 1..365), as the plan's situation requires.",
            "reading": "Situation read from the recorded peak_age raw value (>=1) plus a within-window check that the close exceeds all prior closes.",
        }

    # ---------- cases ----------
    ex_list, age_list, day_list = [], [], []
    for coin, wins in prepared.items():
        base = baseline.get(coin, np.nan)
        if not np.isfinite(base):
            continue
        for w, (df, close, fc, raw) in wins.items():
            n = len(df)
            trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array([""] * n)
            agit = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else np.array([""] * n)
            prev = np.concatenate([[0.0], fc[:-1]])
            rise = (fc > 0) & (prev <= 0) & (trend == "rising") & (agit == "calm")
            days = _days(df["timestamp"])
            used_cells = set()
            for t in np.where(rise)[0]:
                cell = t // H
                if cell in used_cells:
                    continue
                if t + H >= n or not (np.isfinite(close[t]) and np.isfinite(close[t + H])) or close[t] == 0:
                    continue
                used_cells.add(cell)
                r = close[t + H] / close[t] - 1.0
                ex_list.append(r - base)
                age_list.append(raw[t])
                day_list.append(days[t])

    ex = np.array(ex_list, dtype=float)
    ages = np.array(age_list, dtype=float)
    n_cases = int(len(ex))
    n_days = int(len(set(day_list)))

    mean_ex = float(ex.mean()) if n_cases > 0 else None
    t_val = None
    if n_cases > 1:
        dev = ex - ex.mean()
        D = pd.Series(dev).groupby(pd.Series(day_list)).sum().to_numpy()
        G = len(D)
        if G > 1:
            var = (G / (G - 1.0)) * np.sum(D ** 2) / (n_cases ** 2)
            if var > 0:
                t_val = float(ex.mean() / np.sqrt(var))

    # supporting check
    sup_val, sup_pass = None, None
    ok = np.isfinite(ages)
    if ok.sum() > 0:
        med = np.median(ages[ok])
        older = ex[ok & (ages > med)]
        younger = ex[ok & (ages <= med)]
        if len(older) > 0 and len(younger) > 0:
            sup_val = float(older.mean() - younger.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False
    else:
        sup_pass = False

    reading = ("Cases are bars where the forecast rises from <=0 to >0 (first window row counts from flat) with "
               "regime_trend 'rising' and regime_agitation 'calm', first case per 20-bar grid cell of each window, "
               "baseline from the non-overlapping grid of all the coin's windows, t with same-day deviations summed "
               "(cluster factor G/(G-1)), and the age split puts ages above the median in the older half and the rest in the younger.")

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 cases or cases on fewer than 30 distinct days (%d cases, %d days)." % (n_cases, n_days)
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean excess above 0 with t >= 2 and the older-minus-younger difference above 0."
        else:
            status = "inconclusive"
            decided = "A positive main result with t >= 2 whose age check fails is inconclusive."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean excess below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or the sign and t do not meet a rule), which is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t_val is None else {"name": "t of the mean, same-day cases summed", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "older-half minus younger-half mean excess (median peak age)",
                             "value": sup_val, "passed": sup_pass},
        "counts": {"cases": n_cases, "distinct days": n_days},
        "decided_by": decided,
        "reading": reading,
    }
