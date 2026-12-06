import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    COMP = "vol_growth"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _parse_cell(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(cell, str):
            try:
                d = json.loads(cell)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_values(df):
        raw = None
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_parse_cell).astype(float)
        # Recompute from volume inside the window where the component is not recorded
        vol = pd.to_numeric(df["volume"], errors="coerce")
        last = vol.rolling(30, min_periods=30).mean()
        prior = vol.shift(30).rolling(30, min_periods=30).mean()
        recomputed = last / prior - 1.0
        recomputed = recomputed.replace([np.inf, -np.inf], np.nan)
        if raw is None:
            return recomputed
        return raw.where(raw.notna(), recomputed)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_values(df)
            active = fc.notna() & (fc != 0) & raw.notna()
            n_active += int(active.sum())
            # Plan: ratio above 1 (volume grown) -> short; below 1 (shrunk) -> long.
            expected = -np.sign(raw)
            agree = active & (expected != 0) & (np.sign(fc) == expected)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    check_passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "t of mean of forecast/10 x (10-bar return minus coin's mean 10-bar return)"
    main_thr = "confirm if t >= 2 with positive mean (and supporting difference > 0); reject if t <= -2"
    sup_name = "mean 10-bar excess return, positive-forecast cases minus negative-forecast cases (Welch t)"
    reading_base = (
        "Situation = bars where the raw volume ratio (recorded last_history_value, recomputed from volume inside "
        "the window when not recorded) differs from 1, side short when above 1 and long when below; active bars "
        "without a computable ratio are left out of the agreement; "
        "the coin's mean 10-bar return is taken on the same 0,10,20,... grid over all its windows; "
        "the supporting check passes when the difference (and so its Welch t) is above 0; "
        "the minimum counts (30 cases, 10 per side) are treated as observability minimums."
    )

    if not check_passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars on the plan's side": int(n_agree)},
            "decided_by": "Fewer than 90% of nonzero-forecast bars have the sign the plan expects "
                          "(short when 30-day volume grew against the prior 30 days, long when it shrank).",
            "reading": reading_base,
        }

    # ---------- 2. criterion ----------
    # coin's mean 10-bar return over all windows (non-overlapping grid)
    coin_mu = {}
    grid_cache = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            idx = np.arange(0, n, H)
            idx = idx[idx + H < n]
            r = close[idx + H] / close[idx] - 1.0
            grid_cache[(coin, w)] = (df, idx, r)
            rets.extend([x for x in r if np.isfinite(x)])
        coin_mu[coin] = float(np.mean(rets)) if len(rets) else np.nan

    vals, excess, fcs = [], [], []
    for (coin, w), (df, idx, r) in grid_cache.items():
        mu = coin_mu.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        fc = pd.to_numeric(df["forecast"], errors="coerce").values
        rt = df["regime_trend"].astype(str).values
        ra = df["regime_agitation"].astype(str).values
        for k, i in enumerate(idx):
            f = fc[i]
            if not np.isfinite(f) or f == 0:
                continue
            if rt[i] != "rising" or ra[i] != "agitated":
                continue
            if not np.isfinite(r[k]):
                continue
            ex = r[k] - mu
            vals.append(f / 10.0 * ex)
            excess.append(ex)
            fcs.append(f)

    vals = np.array(vals, dtype=float)
    excess = np.array(excess, dtype=float)
    fcs = np.array(fcs, dtype=float)
    n = int(len(vals))
    pos = excess[fcs > 0]
    neg = excess[fcs < 0]
    n_pos, n_neg = int(len(pos)), int(len(neg))

    counts = {
        "grid cases with a nonzero forecast": n,
        "cases with a positive forecast": n_pos,
        "cases with a negative forecast": n_neg,
    }

    mean_v = float(np.mean(vals)) if n > 0 else None
    t_main = None
    if n > 1:
        sd = float(np.std(vals, ddof=1))
        if sd > 0:
            t_main = float(mean_v / (sd / np.sqrt(n)))

    diff = None
    t_w = None
    if n_pos > 0 and n_neg > 0:
        diff = float(np.mean(pos) - np.mean(neg))
    if n_pos > 1 and n_neg > 1:
        tw = stats.ttest_ind(pos, neg, equal_var=False).statistic
        if np.isfinite(tw):
            t_w = float(tw)
    sup_passed = None if diff is None else bool(diff > 0 and (t_w is None or t_w > 0))

    main = {
        "name": main_name,
        "value": mean_v,
        "statistic": None if t_main is None else {"name": "t of the mean", "value": t_main},
        "threshold": main_thr,
    }
    supporting = {
        "name": sup_name,
        "value": diff,
        "passed": sup_passed,
    }
    if t_w is not None:
        supporting["name"] = sup_name + " (Welch t = %.3f)" % t_w

    sc = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n < 30 or n_pos < 10 or n_neg < 10:
        if n < 30:
            why = "Fewer than 30 grid cases with a nonzero forecast (%d)." % n
        else:
            why = "Fewer than 10 cases on one side of zero (positive %d, negative %d)." % (n_pos, n_neg)
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": main,
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": why,
            "reading": reading_base,
        }

    if t_main is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed (zero dispersion), so neither rule is met."
    elif t_main >= 2 and mean_v > 0:
        if sup_passed:
            status = "confirmed"
            decided = "The main measure has t >= 2 with a positive mean and the supporting difference is above 0."
        else:
            status = "inconclusive"
            decided = "The main measure has t >= 2 but the supporting difference is not above 0."
    elif t_main <= -2:
        status = "rejected"
        decided = "The main measure has t <= -2 (a negative mean)."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
