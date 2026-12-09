import json
import numpy as np
import pandas as pd

COMP_ID = "young_bounce"
H = 10
RISE_P = 5


def _to_dt(s):
    if np.issubdtype(s.dtype, np.number):
        mx = np.nanmax(s.values) if len(s) else 0
        unit = "ms" if mx > 1e12 else "s"
        return pd.to_datetime(s, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def _parse_comp(v, key):
    if v is None:
        return np.nan
    if isinstance(v, float) and np.isnan(v):
        return np.nan
    d = v
    if isinstance(v, str):
        try:
            d = json.loads(v)
        except Exception:
            try:
                import ast
                d = ast.literal_eval(v)
            except Exception:
                return np.nan
    if not isinstance(d, dict):
        return np.nan
    c = d.get(COMP_ID)
    if not isinstance(c, dict):
        return np.nan
    x = c.get(key)
    try:
        return float(x)
    except Exception:
        return np.nan


def _raw(df):
    col = f"debug_info.components.{COMP_ID}.last_history_value"
    if col in df.columns:
        return pd.to_numeric(df[col], errors="coerce").values.astype(float)
    if "debug_info.components" in df.columns:
        return np.array([_parse_comp(v, "last_history_value") for v in df["debug_info.components"]], dtype=float)
    return np.full(len(df), np.nan)


def _clustered_t(scores, days):
    n = len(scores)
    if n < 2:
        return None, None
    m = float(np.mean(scores))
    dev = pd.Series(np.asarray(scores) - m).groupby(np.asarray(days)).sum().values
    J = len(dev)
    if J < 2:
        return m, None
    var = float(np.sum(dev ** 2)) * J / (J - 1) / (n ** 2)
    if var <= 0:
        return m, None
    return m, m / np.sqrt(var)


def measure(bars):
    # ---------- 1. situation check ----------
    active_total = 0
    active_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            raw = _raw(df)
            rise = np.full(len(df), np.nan)
            if len(df) > RISE_P:
                rise[RISE_P:] = close[RISE_P:] / close[:-RISE_P] - 1.0
            # situation: coin rose over the past 5 days, inside a falling state (raw youth-weighted rise > 0)
            sit = np.isfinite(raw) & (raw > 0)
            price_known = np.isfinite(rise)
            sit = sit & (~price_known | (rise > 0))
            act = fc != 0
            active_total += int(act.sum())
            active_agree += int((act & sit & (fc < 0)).sum())
            prepared[(coin, w)] = (df, close, fc, raw, rise)

    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)
    threshold_txt = "mean > 0 with t >= 2 (confirm, with younger half > older half); mean < 0 with t <= -2 (reject); at least 30 cases on 30 distinct days"
    mm_name = "mean short score (-forecast/10) x -(10-bar return - coin mean 10-bar return), falling regime, forecast < 0, non-overlapping grid"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": active_total, "active bars in situation on short side": active_agree},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars where the coin rose over the past 5 days inside a falling state (youth-weighted rise > 0), so the config does not do what the Fidelity says.",
            "reading": "Situation = recorded raw value of young_bounce > 0 (and 5-day close rise > 0 where computable inside the window), expected side short.",
        }

    # ---------- 2. coin mean 10-bar return over all windows (non-overlapping grid) ----------
    coin_rets = {}
    for (coin, w), (df, close, fc, raw, rise) in prepared.items():
        idx = np.arange(0, len(df) - H, H)
        r = close[idx + H] / close[idx] - 1.0
        r = r[np.isfinite(r)]
        coin_rets.setdefault(coin, []).extend(r.tolist())
    coin_mu = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_rets.items()}

    # ---------- 3. cases ----------
    scores, days, ages = [], [], []
    for (coin, w), (df, close, fc, raw, rise) in prepared.items():
        if "regime_trend" not in df.columns:
            continue
        rt = df["regime_trend"].astype(str).values
        ts = _to_dt(df["timestamp"])
        idx = np.arange(0, len(df) - H, H)
        for i in idx:
            if rt[i] != "falling" or not (fc[i] < 0):
                continue
            r = close[i + H] / close[i] - 1.0
            mu = coin_mu.get(coin, np.nan)
            if not (np.isfinite(r) and np.isfinite(mu)):
                continue
            s = (-fc[i] / 10.0) * -(r - mu)
            scores.append(float(s))
            days.append(ts.iloc[i].strftime("%Y-%m-%d"))
            # age rank key: rise / raw = c * (1 + n - 20), monotone in days since falling state began
            if np.isfinite(rise[i]) and rise[i] > 0 and np.isfinite(raw[i]) and raw[i] > 0:
                ages.append(float(rise[i] / raw[i]))
            else:
                ages.append(np.nan)

    n_cases = len(scores)
    n_days = len(set(days))
    counts = {"cases": n_cases, "distinct days": n_days}
    reading = ("Score t uses the mean of case scores with a standard error from per-day summed deviations; "
               "days since the falling state began are ranked by 5-day close rise / recorded raw value (= scale x (1 + n - 20)), "
               "cases with no 5-day rise inside the window are left out of the halves, and the halves are the floor(N/2) youngest vs the floor(N/2) oldest.")

    mean, t = _clustered_t(scores, days) if n_cases else (None, None)

    # supporting check
    sc_val, sc_pass = None, None
    a = np.array(ages, dtype=float)
    sarr = np.array(scores, dtype=float)
    ok = np.isfinite(a)
    if ok.sum() >= 2:
        aa = a[ok]
        ss = sarr[ok]
        order = np.argsort(aa, kind="mergesort")
        k = len(order) // 2
        young = ss[order[:k]]
        old = ss[order[-k:]]
        sc_val = float(np.mean(young) - np.mean(old))
        sc_pass = bool(sc_val > 0)
    supporting = {"name": "younger-half mean score minus older-half mean score", "value": sc_val, "passed": sc_pass}

    stat = {"name": "t of the mean (cases of one day summed)", "value": float(t)} if t is not None else None
    main = {"name": mm_name, "value": (float(mean) if mean is not None else None), "statistic": stat, "threshold": threshold_txt}
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < 30 or n_days < 30:
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": f"Minimum not reached: the plan needs at least 30 cases on at least 30 distinct days, got {n_cases} cases on {n_days} days.",
                "reading": reading}

    if t is None:
        status, dec = "inconclusive", "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and t >= 2:
        if sc_pass:
            status, dec = "confirmed", "The mean score is positive with t >= 2 and the younger half's mean score exceeds the older half's."
        else:
            status, dec = "inconclusive", "The mean score is positive with t >= 2 but the supporting check (younger half > older half) fails, which the plan calls inconclusive."
    elif mean < 0 and t <= -2:
        status, dec = "rejected", "The mean score is negative with t <= -2: the bounces were not given back, compared with holding."
    else:
        status, dec = "inconclusive", "The t lies between -2 and 2, which the plan calls inconclusive."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": supporting, "counts": counts, "decided_by": dec, "reading": reading}
