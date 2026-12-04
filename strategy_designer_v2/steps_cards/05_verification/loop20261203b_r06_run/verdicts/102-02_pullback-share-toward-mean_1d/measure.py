import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "gap_share"

    def _raw_series(df):
        # Raw value of the component (last_history_value), from a flattened column or from the nested dict column.
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                x = np.nan
                try:
                    d = v
                    if isinstance(d, str):
                        d = json.loads(d)
                    if isinstance(d, dict):
                        c = d.get(COMP)
                        if isinstance(c, str):
                            c = json.loads(c)
                        if isinstance(c, dict) and c.get("last_history_value") is not None:
                            x = float(c.get("last_history_value"))
                except Exception:
                    x = np.nan
                vals.append(x)
            return pd.Series(vals, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: a positive share of the gap (high - SMA200) given back; side: long
            sit = raw.notna() & np.isfinite(raw) & (raw > 0)
            n_agree += int((active & sit & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the config never takes the plan's long position on a positive pullback share."
                           if n_active == 0 else
                           "Fewer than 90% of active bars are long bars with a positive raw pullback share, "
                           "so the config does not trade the plan's situation on its long side."),
            "reading": "Situation bars are those where the raw gap_share value is recorded and above 0, with a positive forecast as the long side.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_all = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_all.append(r)
                if tr[i] == "rising" and ag[i] == "agitated" and np.isfinite(fc[i]):
                    coin_cases.append((r, float(fc[i])))
        if len(coin_all) == 0:
            continue
        mu = float(np.mean(coin_all))
        for r, f in coin_cases:
            rows.append((r - mu, f))

    n_cases = len(rows)
    counts = {"grid cases": n_cases}
    main_name = "OLS slope of coin-demeaned 5-day return on forecast, pooled, in-regime grid cases"
    thr = "slope t >= 2 confirms (with supporting check), t <= -2 rejects, at least 30 grid cases"

    ex = np.array([r[0] for r in rows], dtype=float)
    fx = np.array([r[1] for r in rows], dtype=float)

    slope = None
    tval = None
    if n_cases >= 3 and np.nanstd(fx) > 0:
        res = stats.linregress(fx, ex)
        slope = float(res.slope)
        if res.stderr is not None and np.isfinite(res.stderr) and res.stderr > 0:
            tval = float(res.slope / res.stderr)

    # supporting check
    sup_val = None
    sup_pass = None
    pos = fx > 0
    n_pos = int(pos.sum())
    counts["cases with positive forecast"] = n_pos
    if n_pos >= 3:
        order = np.argsort(fx[pos], kind="mergesort")
        e_sorted = ex[pos][order]
        k = n_pos // 3
        sup_val = float(np.mean(e_sorted[-k:]) - np.mean(e_sorted[:k]))
        sup_pass = bool(sup_val > 0)
    else:
        sup_pass = False

    main = {
        "name": main_name,
        "value": slope,
        "statistic": {"name": "OLS slope t", "value": tval} if tval is not None else None,
        "threshold": thr,
    }
    supporting = {"name": "top third minus bottom third mean excess return, positive-forecast cases",
                  "value": sup_val, "passed": sup_pass}

    if n_cases < 30:
        status = "not observable"
        decided = f"Only {n_cases} grid cases inside the rising agitated regime, below the plan's minimum of 30."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope t could not be computed (constant forecast), so it lies in neither the confirm nor the reject zone."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope t is >= 2, the supporting check passes, with at least 30 grid cases."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope t is <= -2: deeper pullbacks are followed by weaker 5-day returns than holding."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope t is >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": ("The coin's mean 5-day return is taken over all its non-overlapping grid cases in all windows (every regime), "
                    "the regressor is the recorded forecast including zeros, thirds are floor(n/3) cases at each end of the "
                    "positive-forecast cases sorted by forecast, and fewer than 30 grid cases is reported as not observable."),
    }
