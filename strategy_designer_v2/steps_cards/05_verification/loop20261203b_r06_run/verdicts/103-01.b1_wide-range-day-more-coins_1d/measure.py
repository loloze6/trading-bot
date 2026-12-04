import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "wide_day"
    MIN_POS = 30

    def _raw_from_components(df):
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x)
                    except (TypeError, ValueError):
                        pass
        return out

    def _raw_recomputed(df):
        rng = (df["high"].astype(float) - df["low"].astype(float))
        mean20 = rng.rolling(20, min_periods=20).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            r = (rng / mean20 - 1.0).to_numpy(dtype=float)
        r[~np.isfinite(r)] = np.nan
        return r

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_from_components(df)
            rec = _raw_recomputed(df)
            raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            situ = np.isfinite(raw) & (raw > 0)
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed_sit = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 5-bar excess return (over coin's holding mean) on forecast, in-regime grid bars"
    main_thr = "confirm if slope t >= 2 (with >= 30 grid cases forecast > 0 and check passing); reject if t <= -2 (with >= 30 cases)"
    sup_name = "mean excess 5-bar return on in-regime grid bars with forecast > 0 and close below prior close"

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           f"Only {agreement:.1%} of bars with a non-zero forecast are long bars where the day's range exceeds its 20-day mean range (range ratio - 1 > 0), below the 90% required."),
            "reading": "Situation taken as the wide_day raw value (day range / 20-day mean range - 1) above 0 with a positive forecast; regime not part of the check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                r = close[t + H] / close[t] - 1.0
                coin_rets.append(r)
                in_reg = (tr[t] == "rising") and (ag[t] == "agitated")
                down = bool(t >= 1 and np.isfinite(close[t - 1]) and close[t] < close[t - 1])
                coin_rows.append((r, fc[t], in_reg, down))
        if not coin_rets:
            continue
        hold = float(np.mean(coin_rets))
        for r, f, in_reg, down in coin_rows:
            if in_reg and np.isfinite(f):
                rows.append((r - hold, f, down))

    if rows:
        ex = np.array([x[0] for x in rows], dtype=float)
        fcv = np.array([x[1] for x in rows], dtype=float)
        dn = np.array([x[2] for x in rows], dtype=bool)
    else:
        ex = np.array([]); fcv = np.array([]); dn = np.array([], dtype=bool)

    pos = fcv > 0
    n_pos = int(pos.sum())
    n_grid = int(len(ex))

    slope = None
    t_slope = None
    if n_grid >= 3 and np.ptp(fcv) > 0:
        res = stats.linregress(fcv, ex)
        slope = float(res.slope)
        if res.stderr is not None and np.isfinite(res.stderr) and res.stderr > 0:
            t_slope = float(res.slope / res.stderr)

    sel = pos & dn
    n_down = int(sel.sum())
    sup_val = float(np.mean(ex[sel])) if n_down > 0 else None
    sup_pass = bool(sup_val is not None and sup_val > 0)

    counts = {
        "grid cases with forecast > 0": n_pos,
        "in-regime grid bars": n_grid,
        "wide down-day grid cases (forecast > 0, close < prior close)": n_down,
    }

    if n_pos < MIN_POS:
        status = "not observable"
        decided = f"Only {n_pos} in-regime grid cases with forecast > 0, fewer than the plan's minimum of 30."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither confirm nor reject rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = f"Slope t = {t_slope:.2f} >= 2 with {n_pos} grid cases forecast > 0 (>= 30) and the wide-down-day excess return above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = f"Slope t = {t_slope:.2f} <= -2 with {n_pos} grid cases forecast > 0 (>= 30)."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = f"Slope t = {t_slope:.2f} >= 2 but the supporting check fails (wide-down-day mean excess not above 0), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = f"Slope t = {t_slope:.2f} lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Grid = rows 0,5,10,... of each window with a full 5-bar forward return in the window; holding mean = coin's mean 5-bar return on that grid over all its windows and all regimes; "
                    "regression pooled over all coins with an intercept on in-regime (rising & agitated) grid bars including forecast 0; a grid bar at a window's first row has no prior close and is not a down day."),
    }
