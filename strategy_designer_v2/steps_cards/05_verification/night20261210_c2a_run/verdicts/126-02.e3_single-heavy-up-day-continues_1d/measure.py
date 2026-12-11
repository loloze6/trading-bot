import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    VR_MIN = 2.0
    VR_N = 30
    MIN_CASE_DAYS = 30
    EPS = 1e-12

    # ---------- helpers ----------
    def _parse_comp(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                try:
                    d = json.loads(v.replace("'", '"').replace("None", "null")
                                   .replace("nan", "null").replace("True", "true")
                                   .replace("False", "false"))
                    return d if isinstance(d, dict) else None
                except Exception:
                    return None
        return None

    def _recorded_raw(df, cid):
        flat = "debug_info.components.%s.last_history_value" % cid
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_comp(v)
                if not d:
                    continue
                c = d.get(cid)
                if isinstance(c, str):
                    c = _parse_comp(c)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        pass
        return out

    def _vr_from_prices(vol):
        s = pd.Series(vol, dtype=float)
        prev_mean = s.shift(1).rolling(VR_N, min_periods=VR_N).mean()
        r = s / prev_mean
        r[(prev_mean <= 0) | prev_mean.isna()] = np.nan
        return r.to_numpy(dtype=float)

    def _fwd(close, h):
        n = len(close)
        out = np.full(n, np.nan)
        if n > h:
            out[:-h] = close[h:] / close[:-h] - 1.0
        return out

    # ---------- prepare windows ----------
    prepared = []  # (coin, wname, dict)
    for coin in sorted(bars.keys()):
        for wname in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][wname]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            vol = pd.to_numeric(df["volume"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            day = ts.dt.floor("D").astype(str).to_numpy()
            ret1 = np.full(len(df), np.nan)
            if len(df) > 1:
                ret1[1:] = close[1:] / close[:-1] - 1.0
            vr_price = _vr_from_prices(vol)
            vr_rec = _recorded_raw(df, "burst")
            vr_check = np.where(np.isfinite(vr_rec), vr_rec, vr_price)
            trend = df["regime_trend"].astype(str).str.lower().to_numpy() if "regime_trend" in df.columns else np.array(["unknown"] * len(df))
            agit = df["regime_agitation"].astype(str).str.lower().to_numpy() if "regime_agitation" in df.columns else np.array(["unknown"] * len(df))
            rising_calm = (trend == "rising") & (agit == "calm")
            prepared.append((coin, wname, dict(close=close, fc=fc, day=day, ret1=ret1,
                                                vr_price=vr_price, vr_check=vr_check,
                                                rc=rising_calm, fwd=_fwd(close, H))))

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_unevaluable = 0
    for coin, w, d in prepared:
        active = d["fc"] != 0
        for i in np.where(active)[0]:
            r, v = d["ret1"][i], d["vr_check"][i]
            if not (np.isfinite(r) and np.isfinite(v)):
                n_unevaluable += 1
                continue
            n_active += 1
            if r > 0 and v >= VR_MIN - 1e-9 and d["fc"][i] > 0:
                n_agree += 1

    base_reading = ("Situation check on active bars whose 1-day return and 30-day volume ratio can be evaluated "
                    "(recorded 'burst' raw value, else recomputed from prices; bars without enough in-window history left out); "
                    "cases are forecast rises of at least 2 points from the lowest long level since the last bet (reset at 0), "
                    "kept only on rising calm bars per the plan's regime, first case per 5-bar grid cell, return from the signal bar's close; "
                    "ordinary up days are likewise the first qualifying bar per grid cell; the plan's 'fewer than 30 case-days' is treated as the minimum count (not observable).")

    main_name = "mean unusual 5-day move per case (return minus coin's mean 5-bar return), before costs"
    main_thr = "mean > 0 with t >= 2 confirms (with supporting check); mean < 0 with t <= -2 rejects; at least 30 case-days"

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"case-days": 0, "cases": 0, "active bars": 0},
            "decided_by": "No evaluable active bar in the record, so neither the situation nor the idea can be observed.",
            "reading": base_reading,
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of active bars are up days with volume at least 2x the prior 30-day mean and a long forecast, "
                           "below the 90%% the plan's situation requires." % (100 * agreement)),
            "reading": base_reading,
        }

    # ---------- 2. drift per coin ----------
    drift = {}
    for coin in set(c for c, _, _ in prepared):
        rets = []
        for c, w, d in prepared:
            if c != coin:
                continue
            f = d["fwd"]
            idx = np.arange(0, len(f), H)
            x = f[idx]
            rets.extend(x[np.isfinite(x)].tolist())
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    case_vals, case_days = [], []
    ord_vals = []
    for coin, w, d in prepared:
        fc, rc, fwd = d["fc"], d["rc"], d["fwd"]
        n = len(fc)
        bet = np.zeros(n, dtype=bool)
        low = 0.0
        for i in range(n):
            f = fc[i]
            if f <= 0:
                low = 0.0
                continue
            if f - low >= BAND - 1e-12:
                bet[i] = True
                low = f
            else:
                low = min(low, f)
        dr = drift.get(coin, np.nan)
        if not np.isfinite(dr):
            continue
        ordinary = rc & np.isfinite(d["ret1"]) & (d["ret1"] > 0) & np.isfinite(d["vr_price"]) & (d["vr_price"] < VR_MIN)
        for start in range(0, n, H):
            end = min(start + H, n)
            # case
            for i in range(start, end):
                if bet[i] and rc[i] and np.isfinite(fwd[i]):
                    case_vals.append(fwd[i] - dr)
                    case_days.append(d["day"][i])
                    break
            for i in range(start, end):
                if ordinary[i] and np.isfinite(fwd[i]):
                    ord_vals.append(fwd[i] - dr)
                    break

    case_vals = np.array(case_vals, dtype=float)
    n_cases = int(len(case_vals))
    n_days = int(len(set(case_days)))
    n_ord = int(len(ord_vals))

    mean_c = float(np.mean(case_vals)) if n_cases else None
    t_val = None
    if n_cases and n_days >= 2:
        dev = pd.Series(case_vals - mean_c).groupby(np.array(case_days)).sum().to_numpy()
        var = np.sum(dev ** 2) / (n_cases ** 2) * (n_days / (n_days - 1.0))
        se = np.sqrt(var)
        if se > EPS:
            t_val = float(mean_c / se)

    sup_val, sup_pass = None, None
    if n_cases and n_ord:
        sup_val = float(mean_c - np.mean(ord_vals))
        sup_pass = bool(sup_val > 0)
    elif n_cases:
        sup_pass = False

    counts = {"case-days": n_days, "cases": n_cases, "ordinary up-day cells": n_ord, "active bars": int(n_active)}
    main = {"name": main_name, "value": mean_c,
            "statistic": {"name": "t of the mean, cases summed per day", "value": t_val} if t_val is not None else None,
            "threshold": main_thr}
    support = {"name": "cases' mean excess 5-day return minus ordinary up days'", "value": sup_val, "passed": sup_pass}

    if n_days < MIN_CASE_DAYS:
        status = "not observable"
        decided = "Only %d case-days, fewer than the plan's minimum of 30." % n_days
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed (zero dispersion), so neither rule is met."
    elif mean_c > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean unusual move above 0 with t >= 2 on at least 30 case-days, and the cases beat ordinary up days."
        else:
            status = "inconclusive"
            decided = "Confirming t >= 2, but the supporting check (cases above ordinary up days) is not positive."
    elif mean_c < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2 on at least 30 case-days (exhaustion)."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": base_reading,
    }
