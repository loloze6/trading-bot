import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RANGE_ID = "range_in_std"
    PROX_ID = "high_proximity"

    def _parse_components(val):
        if isinstance(val, dict):
            return val
        if isinstance(val, str):
            try:
                d = json.loads(val)
                return d if isinstance(d, dict) else {}
            except Exception:
                return {}
        return {}

    def _component_raw(df, cid):
        # Flattened column first, then the nested dict column.
        flat = "debug_info.components.%s.last_history_value" % cid
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_components(v)
                c = d.get(cid)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x)
                    except (TypeError, ValueError):
                        pass
        return out

    def _recompute(df):
        # Computed only where the record lacks the raw values, from this window's prices only.
        c = df["close"].astype(float)
        h = df["high"].astype(float)
        l = df["low"].astype(float)
        ret = c.pct_change()
        sd = ret.rolling(20, min_periods=20).std()
        rng = ((h - l) / c) / sd
        hi = c.rolling(20, min_periods=20).max()
        below = (hi - c) / hi * 100.0
        prox = 1.0 / (1.0 + below)
        return rng.to_numpy(dtype=float), prox.to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            r_rec = _component_raw(df, RANGE_ID)
            p_rec = _component_raw(df, PROX_ID)
            r_cmp, p_cmp = _recompute(df)
            r = np.where(np.isfinite(r_rec), r_rec, r_cmp)
            p = np.where(np.isfinite(p_rec), p_rec, p_cmp)
            active = np.isfinite(f) & (f != 0)
            # Situation: the graded measures exist and at least one is positive
            # (so their clipped, standardised mean is positive); expected side: long.
            sit = np.isfinite(r) & np.isfinite(p) & ((r > 0) | (p > 0))
            n_active += int(active.sum())
            n_agree += int((active & sit & (f > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "mean excess 5-bar return, top third minus bottom third of forecast (per coin), regime bars"
    thr = "confirm if Welch t >= 2 and supporting check passes; reject if t <= -2; otherwise inconclusive"
    sup_name = "mean excess 5-bar return of top-third cases whose day closed below the prior close"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Only %.1f%% of the %d bars with a non-zero forecast are long bars where the range-in-std "
                           "and proximity-to-20-day-high measures are positive, below the 90%% needed."
                           % (agreement * 100, n_active)),
            "reading": "Situation bars are those where both raw measures exist and at least one is positive "
                       "(their clipped standardised mean is then positive), expected side long.",
        }

    # ---------- 2. criterion ----------
    top_ex, bot_ex, down_top_ex = [], [], []
    n_cases_total = 0
    for coin, wins in bars.items():
        all_grid_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float).to_numpy()
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            ts = df["timestamp"].to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                fr = c[i + H] / c[i] - 1.0
                all_grid_rets.append(fr)
                if tr[i] == "rising" and ag[i] == "agitated" and np.isfinite(f[i]):
                    down = None
                    if i >= 1 and np.isfinite(c[i - 1]):
                        down = bool(c[i] < c[i - 1])
                    cases.append((f[i], str(ts[i]), fr, down))
        if not cases or not all_grid_rets:
            continue
        mean5 = float(np.mean(all_grid_rets))
        cases.sort(key=lambda x: (x[0], x[1]))
        n_cases_total += len(cases)
        thirds = np.array_split(np.arange(len(cases)), 3)
        for k in thirds[0]:
            bot_ex.append(cases[k][2] - mean5)
        for k in thirds[2]:
            ex = cases[k][2] - mean5
            top_ex.append(ex)
            if cases[k][3] is True:
                down_top_ex.append(ex)

    n_top, n_bot, n_down = len(top_ex), len(bot_ex), len(down_top_ex)
    counts = {
        "cases in top third": n_top,
        "cases in bottom third": n_bot,
        "down-close top-third cases": n_down,
        "regime cases": n_cases_total,
    }

    value = None
    tstat = None
    if n_top >= 2 and n_bot >= 2:
        value = float(np.mean(top_ex) - np.mean(bot_ex))
        t = stats.ttest_ind(top_ex, bot_ex, equal_var=False).statistic
        tstat = float(t) if np.isfinite(t) else None

    sup_val = float(np.mean(down_top_ex)) if n_down > 0 else None
    sup_pass = (bool(sup_val > 0) if sup_val is not None else None)

    reading = ("Cases are rising-agitated bars at grid positions 0,5,10,... of each window with a full 5-bar return; "
               "thirds are split per coin by sorting on forecast (ties by time) into three near-equal groups; "
               "'closed below the prior close' compares with the previous bar of the same window (first bar excluded); "
               "the plan's minimum counts, when unmet, give 'not observable' as the workflow requires.")

    result = {
        "status": None,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": value,
                         "statistic": ({"name": "Welch t", "value": tstat} if tstat is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": None,
        "reading": reading,
    }

    missing = []
    if n_top < 30:
        missing.append("top third has %d cases (< 30)" % n_top)
    if n_bot < 30:
        missing.append("bottom third has %d cases (< 30)" % n_bot)
    if n_down < 10:
        missing.append("down-close top-third cases are %d (< 10)" % n_down)
    if missing or tstat is None:
        result["status"] = "not observable"
        result["decided_by"] = ("Minimum count not reached: " + "; ".join(missing) + ".") if missing else \
            "The Welch t could not be computed."
        return result

    if tstat >= 2 and sup_pass:
        result["status"] = "confirmed"
        result["decided_by"] = "Confirm: top-minus-bottom Welch t = %.2f >= 2 and the down-close top-third mean excess return is above 0." % tstat
    elif tstat <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "Reject: top-minus-bottom Welch t = %.2f <= -2." % tstat
    elif tstat >= 2:
        result["status"] = "inconclusive"
        result["decided_by"] = "Inconclusive: t = %.2f >= 2 but the supporting check fails (down-close top-third mean excess return not above 0)." % tstat
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "Inconclusive: top-minus-bottom Welch t = %.2f lies between -2 and 2." % tstat
    return result
