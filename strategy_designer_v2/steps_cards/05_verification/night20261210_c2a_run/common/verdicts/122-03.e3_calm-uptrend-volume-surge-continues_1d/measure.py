import json
import numpy as np
import pandas as pd
from scipy import stats

COMP = "vol_excess"
H = 3


def _parse_comp(cell, field):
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
    if not isinstance(c, dict):
        return np.nan
    v = c.get(field)
    try:
        return float(v) if v is not None else np.nan
    except Exception:
        return np.nan


def _component(df, field):
    flat = "debug_info.components.%s.%s" % (COMP, field)
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    if "debug_info.components" in df.columns:
        return np.array([_parse_comp(c, field) for c in df["debug_info.components"]], dtype=float)
    return np.full(len(df), np.nan)


def _recompute_raw(df):
    # VolumeRatioComponent, centred: mean(last 10 volumes) / mean(last 60 volumes) - 1, current bar included
    v = pd.to_numeric(df["volume"], errors="coerce")
    short = v.rolling(10, min_periods=10).mean()
    long_ = v.rolling(60, min_periods=60).mean()
    return (short / long_ - 1.0).to_numpy(dtype=float)


def measure(bars):
    # ---------- prepare ----------
    prepared = {}
    for coin in sorted(bars):
        for w in sorted(bars[coin], key=lambda s: (len(str(s)), str(s))):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw_rec = _component(df, "last_history_value")
            raw_full = raw_rec.copy()
            miss = np.isnan(raw_full)
            if miss.any():
                rc = _recompute_raw(df)
                raw_full[miss] = rc[miss]
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            prepared[(coin, w)] = dict(close=close, fc=fc, raw_rec=raw_rec,
                                       raw_full=raw_full, rt=rt, ra=ra)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for (coin, w), p in prepared.items():
        fc = p["fc"]
        active = np.isfinite(fc) & (fc != 0)
        n_active += int(active.sum())
        raw = p["raw_full"]
        ok = active & np.isfinite(raw) & (raw > 0) & (fc > 0)
        n_agree += int(ok.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "OLS slope of 3-bar excess return on raw vol_excess (regime grid bars)"
    threshold = "t >= 2 with positive check confirms; t <= -2 rejects; else inconclusive"
    sup_name = "forecast-weighted mean excess 3-bar return on grid bars with forecast > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars with the 10/60 volume ratio "
                           "above its average (raw vol_excess > 0), as the plan's situation requires"
                           if n_active > 0 else "The record has no bar with a non-zero forecast to match the plan's situation"),
            "reading": "The situation is raw vol_excess > 0 with a long (positive) forecast; missing raw values recomputed from volumes.",
        }

    # ---------- coin mean 3-bar return over all windows (non-overlapping grid) ----------
    coin_rets = {}
    for (coin, w), p in prepared.items():
        c = p["close"]
        n = len(c)
        for i in range(0, n, H):
            if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                coin_rets.setdefault(coin, []).append(c[i + H] / c[i] - 1.0)
    coin_mean = {k: float(np.mean(v)) for k, v in coin_rets.items() if len(v) > 0}

    # ---------- sample ----------
    xs, ys, fcs = [], [], []
    for (coin, w), p in prepared.items():
        c = p["close"]
        n = len(c)
        if coin not in coin_mean:
            continue
        for i in range(0, n, H):
            if not (p["rt"][i] == "rising" and p["ra"][i] == "calm"):
                continue
            x = p["raw_rec"][i]
            if not np.isfinite(x):
                continue
            if i + H >= n or not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                continue
            r = c[i + H] / c[i] - 1.0 - coin_mean[coin]
            xs.append(float(x))
            ys.append(float(r))
            fcs.append(float(p["fc"][i]) if np.isfinite(p["fc"][i]) else np.nan)
    xs = np.array(xs)
    ys = np.array(ys)
    fcs = np.array(fcs)
    n_cases = int(len(xs))
    pos = np.isfinite(fcs) & (fcs > 0)
    n_pos = int(pos.sum())

    slope, tval = None, None
    if n_cases >= 3 and np.std(xs) > 0:
        res = stats.linregress(xs, ys)
        slope = float(res.slope)
        tval = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    sup_val = None
    if n_pos > 0 and fcs[pos].sum() > 0:
        sup_val = float(np.sum(ys[pos] * fcs[pos]) / np.sum(fcs[pos]))
    sup_pass = (sup_val > 0) if sup_val is not None else None

    counts = {"regime grid cases": n_cases, "regime grid cases at forecast > 0": n_pos}

    if n_cases < 100:
        status = "not observable"
        decided = "Fewer than the plan's minimum of 100 regime grid cases (%d)." % n_cases
    elif n_pos < 30:
        status = "not observable"
        decided = "Fewer than the plan's minimum of 30 regime grid cases at forecast > 0 (%d)." % n_pos
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted excess return is above 0 (confirm rule)."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule: heavier volume followed by weaker 3-day moves)."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check is not above 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Regime bars are regime_trend 'rising' and regime_agitation 'calm' at the grid bar; the coin's mean "
                    "3-bar return is taken on the non-overlapping grid of all its windows; cases need the recorded "
                    "vol_excess and a 3-bar return inside the window; the plan's minimum counts, if unmet, give 'not observable'."),
    }
