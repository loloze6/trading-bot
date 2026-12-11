import json
import math

import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    COMP = "thin_volume"

    def _get_comp_value(row_val, comp_id, key):
        v = row_val
        if v is None:
            return np.nan
        if isinstance(v, float) and np.isnan(v):
            return np.nan
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return np.nan
        if not isinstance(v, dict):
            return np.nan
        c = v.get(comp_id)
        if not isinstance(c, dict):
            return np.nan
        x = c.get(key)
        try:
            x = float(x)
        except Exception:
            return np.nan
        return x

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            return np.array([_get_comp_value(v, COMP, "last_history_value")
                             for v in df["debug_info.components"].tolist()], dtype=float)
        return np.full(len(df), np.nan)

    def _recompute_log_ratio(vol, i):
        # mean volume of bars i-6..i against mean of bars i-36..i-7, inside the window
        if i - 36 < 0:
            return np.nan
        short = vol[i - 6:i + 1]
        long_ = vol[i - 36:i - 6]
        if np.any(~np.isfinite(short)) or np.any(~np.isfinite(long_)):
            return np.nan
        m_l = long_.mean()
        m_s = short.mean()
        if m_l <= 0 or m_s <= 0:
            return np.nan
        return math.log(m_s / m_l)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            vol = pd.to_numeric(df["volume"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                lr = raw[i]
                if not np.isfinite(lr):
                    lr = _recompute_log_ratio(vol, i)
                in_situation = np.isfinite(lr) and lr < 0  # 7-day mean volume below prior 30-day mean
                if in_situation and f < 0:  # expected side: short (price falls)
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "position-weighted excess 2-bar return, -(forecast/10) x (r2 - coin mean r2)"
    threshold = "confirm: day-clustered t >= 2 with correlation < 0; reject: t <= -2; at least 30 distinct case days"

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are short bars where the 7-day mean volume is below "
                           "the prior 30-day mean, so the config does not trade the plan's thin-volume short situation."),
            "reading": "The situation is checked from the thin_volume raw log ratio (< 0), recomputed from window volumes where not recorded; regime is not part of the check.",
        }

    # ---------- 2. criterion ----------
    # coin mean 2-day return over all its windows, on the non-overlapping grid
    coin_mu = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        coin_mu[coin] = float(np.mean(rets)) if rets else np.nan

    vals, absf, excess, days = [], [], [], []
    for coin, wins in bars.items():
        mu = coin_mu.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df) - H, H):
                f = fc[i]
                if not np.isfinite(f) or f >= 0:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                ex = c[i + H] / c[i] - 1.0 - mu
                vals.append(-(f / 10.0) * ex)
                absf.append(abs(f))
                excess.append(ex)
                days.append(ts.iloc[i].floor("D"))

    n_cases = len(vals)
    n_days = len(set(days))
    counts = {"distinct case days": int(n_days), "cases": int(n_cases)}

    mean_v = None
    t_val = None
    if n_cases > 0:
        v = np.array(vals, dtype=float)
        mean_v = float(v.mean())
        dev = pd.Series(v - v.mean()).groupby(pd.Series(days)).sum().to_numpy()
        G = len(dev)
        if G > 1:
            se = math.sqrt(float(np.sum(dev ** 2)) * G / (G - 1)) / n_cases
            t_val = float(mean_v / se) if se > 0 else None

    corr = None
    if n_cases > 2:
        a = np.array(absf, dtype=float)
        e = np.array(excess, dtype=float)
        if np.std(a) > 0 and np.std(e) > 0:
            corr = float(np.corrcoef(a, e)[0, 1])
    corr_pass = None if corr is None else bool(corr < 0)

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 distinct case days, the plan's minimum, so the data cannot show the idea whatever the t."
    elif t_val is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and corr_pass:
        status = "confirmed"
        decided = "The main measure's t is 2 or more and the correlation between |forecast| and excess return is below 0."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The main measure's t is 2 or more but the supporting correlation is 0 or above (or undefined), which the plan calls inconclusive."
    elif t_val <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less: thin stretches are followed by rises beyond the coin's drift."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": mean_v,
            "statistic": ({"name": "t of the mean, cases on the same day summed (day-clustered)", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": "Pearson correlation of |forecast| with coin excess 2-bar return",
                             "value": corr, "passed": corr_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("The coin's mean 2-day return is taken on the same non-overlapping 2-bar grid of all its windows, the correlation is Pearson's, "
                    "the day-clustered standard error uses a G/(G-1) small-sample factor, and the plan's fewer-than-30-case-days rule is reported as not observable as the workflow requires."),
    }
