import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    COMP = "calm_swing"

    def _parse(x):
        if isinstance(x, str):
            try:
                return json.loads(x)
            except Exception:
                return None
        return x if isinstance(x, dict) else None

    def _comp_series(df, field):
        col = f"debug_info.components.{COMP}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        if "debug_info.components" in df.columns:
            vals = []
            for x in df["debug_info.components"].values:
                d = _parse(x)
                v = np.nan
                if d is not None:
                    c = d.get(COMP)
                    if isinstance(c, dict) and c.get(field) is not None:
                        try:
                            v = float(c.get(field))
                        except Exception:
                            v = np.nan
                    elif f"{COMP}.{field}" in d:
                        try:
                            v = float(d[f"{COMP}.{field}"])
                        except Exception:
                            v = np.nan
                vals.append(v)
            return pd.Series(vals, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _comp_series(df, "last_history_value")
            active = fc != 0
            n_active += int(active.sum())
            # Situation: the component's raw ratio R is defined and positive (the graded calm-swing measure),
            # expected side: long (the outcome is a rise).
            sit = raw.notna() & np.isfinite(raw) & (raw > 0)
            n_agree += int((active & sit & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars: the config never takes the plan's long position in its situation."
                           if n_active == 0 else
                           "Fewer than 90% of the bars with a nonzero forecast are long bars where the calm-swing "
                           "ratio R is defined and positive, as the Fidelity's situation and side require."),
            "reading": "The situation is taken as the component's raw ratio R being defined and positive, on the long side; the regime is left to the record's regime columns.",
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # normal 20-bar drift: mean of non-overlapping grid returns over all windows of the coin
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                per_window.append((r, fc[i], rt[i], ra[i]))
        if not all_rets:
            continue
        drift = float(np.mean(all_rets))
        for r, f, t_, a_ in per_window:
            if t_ == "rising" and a_ == "calm" and np.isfinite(f) and f != 0:
                xs.append(float(f))
                ys.append(r - drift)

    n_cases = len(xs)
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 30 cases"
    reading = ("Cases are the grid bars (positions 0, 20, 40, ... of each window) with regime_trend 'rising', "
               "regime_agitation 'calm', a nonzero forecast and a close 20 bars later in the same window; the drift is "
               "the coin's mean non-overlapping 20-bar grid return over all its windows; the slope and its t come from "
               "an ordinary least-squares fit with an intercept; the plan's 30-case minimum is treated as a minimum count.")

    slope = None
    tval = None
    if n_cases >= 3:
        x = np.asarray(xs)
        y = np.asarray(ys)
        if np.var(x) > 0:
            res = stats.linregress(x, y)
            slope = float(res.slope)
            if res.stderr is not None and np.isfinite(res.stderr) and res.stderr > 0:
                tval = float(res.slope / res.stderr)

    main = {
        "name": "slope of 20-bar forward return minus drift on forecast",
        "value": slope,
        "statistic": {"name": "OLS slope t", "value": tval} if tval is not None else None,
        "threshold": threshold,
    }

    if n_cases < 30:
        status = "not observable"
        decided = f"Only {n_cases} cases, below the plan's minimum of 30."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t cannot be computed (no spread in the forecast), so neither rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 on at least 30 cases (confirm rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 on at least 30 cases (reject rule)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": {"cases": int(n_cases)},
        "decided_by": decided,
        "reading": reading,
    }
