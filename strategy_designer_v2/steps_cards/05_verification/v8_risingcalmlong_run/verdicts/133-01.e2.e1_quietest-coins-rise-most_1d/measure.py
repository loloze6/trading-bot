import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    COMP = "quiet"

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _raw_series(df):
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        if "debug_info.components" not in df.columns:
            return pd.Series(np.nan, index=df.index)
        out = []
        for v in df["debug_info.components"].values:
            d = _parse(v)
            val = np.nan
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        val = float(x) if x is not None else np.nan
                    except Exception:
                        val = np.nan
            out.append(val)
        return pd.Series(out, index=df.index, dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = fc.notna() & (fc != 0) & raw.notna()
            n_active += int(active.sum())
            # situation: the 20-day swing quieter than the coin's year (centred ratio < 0), expected side long
            agree = active & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    threshold_words = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 100 grid cases in regime and 30 with forecast > 0"
    main_name = "t of OLS slope of 20-bar excess return on forecast, pooled, rising calm grid cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars where the 20-day return std is below the coin's 365-day std (raw centred ratio < 0), as the Fidelity's situation requires.",
            "reading": "The situation is read as the component's raw centred ratio below 0 with a positive forecast; active bars without a recorded raw value are left out of the check.",
        }

    # ---------- 2. criterion ----------
    # coin's mean 20-bar return over all windows (holding), on the non-overlapping grid
    coin_mean = {}
    cases = []
    for coin, wins in bars.items():
        all_rets = []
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
                all_rets.append(r)
                if tr[i] == "rising" and ag[i] == "calm" and np.isfinite(fc[i]):
                    cases.append((coin, r, float(fc[i])))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    xs, ys = [], []
    for coin, r, f in cases:
        m = coin_mean.get(coin, np.nan)
        if np.isfinite(m):
            xs.append(f)
            ys.append(r - m)
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    n_pos = int((x > 0).sum())

    slope, tval = None, None
    if n_cases >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        tval = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    counts = {
        "grid cases in the regime": n_cases,
        "cases with a forecast above 0": n_pos,
    }
    reading = ("Cases are grid bars (positions 0, 20, 40, ... of each window) with regime_trend 'rising' and regime_agitation 'calm' "
               "and a 20-bar forward return inside the window; holding is the coin's mean 20-bar return on that grid over all its windows "
               "regardless of regime; the t is the ordinary OLS slope t (n-2 dof); the situation check uses the raw centred ratio < 0 with a positive forecast, "
               "the regime left to the regime columns.")

    if n_cases < 100 or n_pos < 30:
        status = "not observable"
        decided = ("Fewer than 100 grid cases in the rising calm regime." if n_cases < 100
                   else "Fewer than 30 grid cases with a forecast above 0.")
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so it meets neither the confirm nor the reject rule."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 (confirm rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if tval is None else {"name": "OLS slope t", "value": tval},
            "threshold": threshold_words,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
