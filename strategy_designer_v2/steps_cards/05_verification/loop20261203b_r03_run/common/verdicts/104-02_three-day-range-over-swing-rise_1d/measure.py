import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if val is None:
        return None
    if isinstance(val, float) and np.isnan(val):
        return None
    if isinstance(val, str):
        s = val.strip()
        if not s:
            return None
        try:
            return json.loads(s)
        except Exception:
            try:
                return ast.literal_eval(s)
            except Exception:
                return None
    return None


def _raw_values(df, comp_id="stretch3", key="last_history_value"):
    flat = f"debug_info.components.{comp_id}.{key}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, v in enumerate(df["debug_info.components"].tolist()):
        d = _parse_components(v)
        if not isinstance(d, dict):
            continue
        c = d.get(comp_id)
        if isinstance(c, str):
            c = _parse_components(c)
        if not isinstance(c, dict):
            continue
        x = c.get(key)
        try:
            x = float(x)
        except (TypeError, ValueError):
            x = np.nan
        out[i] = x
    return out


def measure(bars):
    H = 5
    MIN_CASES = 30

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            active = np.isfinite(f) & (f != 0)
            # situation: the 3-day range over 20-day return volatility is measured (a finite raw value, > 0);
            # expected side: long (a rise)
            situ = np.isfinite(raw) & (raw > 0)
            agree = active & situ & (f > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {
                "name": "top-third minus bottom-third 5-bar forward return (forecast terciles, regime grid bars)",
                "value": None, "statistic": None,
                "threshold": "Welch t >= 2 confirms (with supporting check), <= -2 rejects",
            },
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars with a measured "
                           f"positive 3-day range over 20-day volatility (stretch3 raw value), below the 90% needed."),
            "reading": "The situation is a recorded, positive stretch3 raw value with a positive (long) forecast; the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    cases = []          # (order, coin, forecast, fwd return)
    coin_grid_rets = {}
    order = 0
    for coin in sorted(bars.keys()):
        allr = []
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            rt = df["regime_trend"].astype(str).str.lower().to_numpy()
            ra = df["regime_agitation"].astype(str).str.lower().to_numpy()
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                if rt[t] == "rising" and ra[t] == "agitated" and np.isfinite(f[t]):
                    cases.append((order, coin, float(f[t]), r))
                    order += 1
        coin_grid_rets[coin] = allr
    drift = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_grid_rets.items()}

    n_cases = len(cases)
    k = n_cases // 3
    if n_cases > 0:
        fc = np.array([c[2] for c in cases])
        idx = np.argsort(fc, kind="mergesort")  # stable: ties kept in coin/window/time order
        bottom = [cases[i] for i in idx[:k]]
        top = [cases[i] for i in idx[n_cases - k:]] if k > 0 else []
    else:
        bottom, top = [], []

    counts = {
        "grid cases in regime": n_cases,
        "grid cases in top third": len(top),
        "grid cases in bottom third": len(bottom),
    }
    reading = ("Regime bars are those with regime_trend 'rising' and regime_agitation 'agitated'; thirds are the "
               "n//3 grid cases with the highest and lowest forecast, pooled over all coins and windows, ties broken "
               "by a stable sort in coin, window and time order; the normal drift is each coin's mean non-overlapping "
               "5-bar return over all its windows, subtracted per case.")
    mm_name = "top-third minus bottom-third mean 5-bar forward return (forecast terciles, regime grid bars)"
    threshold = "Welch t >= 2 confirms (with supporting check passing); Welch t <= -2 rejects; otherwise inconclusive"
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if len(top) < MIN_CASES or len(bottom) < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "top-third mean 5-bar return minus coin's normal 5-bar drift > 0",
                                 "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Fewer than {MIN_CASES} grid cases in a third (top {len(top)}, bottom {len(bottom)}), the plan's minimum count.",
            "reading": reading,
        }

    rt_top = np.array([c[3] for c in top])
    rt_bot = np.array([c[3] for c in bottom])
    diff = float(rt_top.mean() - rt_bot.mean())
    tstat = stats.ttest_ind(rt_top, rt_bot, equal_var=False).statistic
    tstat = float(tstat) if np.isfinite(tstat) else float("nan")

    excess = np.array([c[3] - drift.get(c[1], np.nan) for c in top])
    excess = excess[np.isfinite(excess)]
    sup_val = float(excess.mean()) if len(excess) else None
    sup_pass = bool(sup_val is not None and sup_val > 0)

    if np.isfinite(tstat) and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = f"Welch t {tstat:.2f} >= 2 and the top third beats the coin's normal drift: confirm rule met."
        else:
            status = "inconclusive"
            decided = f"Welch t {tstat:.2f} >= 2 but the supporting check fails: a confirming t with a failed check is inconclusive."
    elif np.isfinite(tstat) and tstat <= -2:
        status = "rejected"
        decided = f"Welch t {tstat:.2f} <= -2: reject rule met."
    else:
        status = "inconclusive"
        decided = f"Welch t {tstat:.2f} between -2 and 2: inconclusive rule."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {
            "name": mm_name,
            "value": diff,
            "statistic": {"name": "Welch t", "value": tstat},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "top-third mean 5-bar return minus coin's normal 5-bar drift > 0",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
