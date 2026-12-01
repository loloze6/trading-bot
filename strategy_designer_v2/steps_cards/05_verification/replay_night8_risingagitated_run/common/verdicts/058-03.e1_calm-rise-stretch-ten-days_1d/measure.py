import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    COMP = "dist20"

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str) and v.strip():
            try:
                return json.loads(v)
            except Exception:
                return None
        return None

    def comp_value(df, key):
        flat = "debug_info.components.%s.%s" % (COMP, key)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").astype(float)
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse(v)
                x = np.nan
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and c.get(key) is not None:
                        try:
                            x = float(c.get(key))
                        except Exception:
                            x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        return out

    # ---- prepare each coin/window ----
    prepared = {}
    rec_all, recmp_all = [], []
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            rec = comp_value(df, "last_history_value")
            sma = close.rolling(20, min_periods=20).mean()
            recmp = close / sma - 1.0
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            fwd = close.shift(-H) / close - 1.0
            prepared[coin][w] = dict(df=df, close=close, rec=rec, recmp=recmp, fc=fc, fwd=fwd)
            m = rec.notna() & recmp.notna()
            rec_all.append(rec[m].values)
            recmp_all.append(recmp[m].values)

    # unit of the recorded distance (fraction or percent), for filling unrecorded bars
    scale = 1.0
    if rec_all:
        r = np.concatenate(rec_all) if rec_all else np.array([])
        p = np.concatenate(recmp_all) if recmp_all else np.array([])
        if len(r) > 0:
            d1 = np.nanmedian(np.abs(r - p))
            d100 = np.nanmedian(np.abs(r - 100.0 * p))
            scale = 100.0 if d100 < d1 else 1.0

    # ---- situation check ----
    n_active, n_agree = 0, 0
    for coin, wins in prepared.items():
        for w, P in wins.items():
            dist = P["rec"].copy()
            miss = dist.isna()
            dist[miss] = P["recmp"][miss] * scale
            active = P["fc"].fillna(0) != 0
            n_active += int(active.sum())
            ok = active & (P["fc"] > 0) & (dist > 0)
            n_agree += int(ok.sum())
            P["dist"] = dist
    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    main_name = "OLS slope of 10-bar forward excess return on raw dist20, in-profile grid bars, pooled"
    thr = "slope t >= 2 (with supporting mean excess > 0) confirms; t <= -2 rejects; fewer than 30 in-profile grid cases"
    reading = ("Situation = close above its 20-day SMA (raw dist20 > 0) with forecast > 0 (long); dist20 read from "
               "last_history_value, recomputed from the window's closes (same units) where not recorded; in-profile = "
               "regime_trend 'rising' and regime_agitation 'calm'; coin mean 10-bar return from the non-overlapping grid "
               "of all its windows; the supporting check uses all grid bars with forecast > 0; the plan's 'fewer than 30 "
               "in-profile grid cases' is treated as a minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are long bars with the close above its 20-day average, as the plan's situation requires.",
            "reading": reading,
        }

    # ---- criterion ----
    xs, ys, sup = [], [], []
    for coin, wins in prepared.items():
        grid_rets = []
        for w, P in wins.items():
            n = len(P["close"])
            idx = np.arange(0, n, H)
            fr = P["fwd"].iloc[idx]
            grid_rets.extend(fr.dropna().tolist())
        coin_mean = float(np.mean(grid_rets)) if grid_rets else np.nan
        for w, P in wins.items():
            df = P["df"]
            n = len(df)
            idx = np.arange(0, n, H)
            for i in idx:
                fr = P["fwd"].iloc[i]
                if not np.isfinite(fr) or not np.isfinite(coin_mean):
                    continue
                ex = fr - coin_mean
                tr = str(df["regime_trend"].iloc[i]) if "regime_trend" in df.columns else ""
                ag = str(df["regime_agitation"].iloc[i]) if "regime_agitation" in df.columns else ""
                dv = P["dist"].iloc[i]
                if tr == "rising" and ag == "calm" and np.isfinite(dv):
                    xs.append(float(dv))
                    ys.append(float(ex))
                f = P["fc"].iloc[i]
                if np.isfinite(f) and f > 0:
                    sup.append(float(ex))

    n_cases = len(xs)
    sup_mean = float(np.mean(sup)) if sup else None
    sup_pass = (sup_mean > 0) if sup_mean is not None else None
    counts = {"in-profile grid cases": n_cases, "supporting grid cases (forecast > 0)": len(sup)}

    slope, tval = None, None
    if n_cases >= 3 and np.std(xs) > 0:
        lr = stats.linregress(np.array(xs), np.array(ys))
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    main = {"name": main_name, "value": slope,
            "statistic": {"name": "OLS slope t", "value": tval} if tval is not None else None,
            "threshold": thr}
    supc = {"name": "mean 10-bar excess return on grid bars with forecast > 0", "value": sup_mean, "passed": sup_pass}

    if n_cases < 30:
        status = "not observable"
        decided = "Fewer than 30 in-profile grid cases (%d), the plan's minimum." % n_cases
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting check's mean excess return is above 0."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check's mean excess return is not positive."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: a larger distance above the average is followed by a smaller rise."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement) if agreement is not None else None, "passed": True},
        "main_measure": main,
        "supporting_check": supc,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
