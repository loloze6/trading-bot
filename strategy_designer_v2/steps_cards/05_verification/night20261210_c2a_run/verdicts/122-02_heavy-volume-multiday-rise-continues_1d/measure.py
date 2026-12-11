import json
import numpy as np
import pandas as pd
from scipy import stats


COMP = "vol5_vs_30"
H = 5


def _component_raw(df, comp_id=COMP, field="last_history_value"):
    """Raw value of a strategy component; NaN where it was not recorded."""
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        col = df["debug_info.components"].tolist()
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, dict):
                    val = c.get(field)
                    try:
                        out[i] = float(val) if val is not None else np.nan
                    except Exception:
                        out[i] = np.nan
    return pd.Series(out, index=df.index)


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    per_coin = {}
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _component_raw(df)
            close_lag = close.shift(H)
            fwd = close.shift(-H) / close - 1.0
            per_coin.setdefault(coin, []).append((w, df, close, close_lag, fc, raw, fwd))

            active = fc.notna() & (fc != 0)
            computable = close_lag.notna() & close.notna()
            act = active & computable
            situ = (close > close_lag) & (raw > 0) & (fc > 0)
            n_active += int(act.sum())
            n_agree += int((act & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation check: the situation is close[t] > close[t-5] inside the window with the raw log "
               "5-vs-30 volume ratio above 0 on the long side, active bars whose close 5 bars earlier is not in "
               "the window are left out; criterion: grid cases at positions 0,5,10,... of each window need "
               "close[t-5] in the same window, the coin's mean 5-bar return is the mean of its non-overlapping "
               "grid 5-bar returns over all its windows, the slope t is the OLS t of excess return on forecast, "
               "and the plan's minimum counts, when unmet, give 'not observable'.")

    main_name = "OLS slope of excess 5-bar return on forecast (situation cases, 5-bar grid)"
    threshold = "slope t >= 2 with supporting check to confirm; slope t <= -2 to reject"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90 % of the active bars are bars where the close is above its close of 5 bars "
                           "earlier with the 5-day volume above its prior 30-day average and a long forecast"
                           if n_active > 0 else "No active bar could be checked against the plan's situation"),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, items in per_coin.items():
        # coin's mean 5-bar return over all windows (non-overlapping grid)
        all_rets = []
        for (w, df, close, close_lag, fc, raw, fwd) in items:
            grid = np.arange(0, len(df), H)
            r = fwd.iloc[grid].dropna()
            all_rets.extend(r.tolist())
        if len(all_rets) == 0:
            continue
        coin_mean = float(np.mean(all_rets))
        for (w, df, close, close_lag, fc, raw, fwd) in items:
            grid = np.arange(0, len(df), H)
            rt = df["regime_trend"].astype(str).iloc[grid].values
            c = close.iloc[grid].values
            cl = close_lag.iloc[grid].values
            rv = raw.iloc[grid].values
            f = fc.iloc[grid].values
            fr = fwd.iloc[grid].values
            for i in range(len(grid)):
                if rt[i] != "rising":
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(cl[i]) and c[i] > cl[i]):
                    continue
                if not np.isfinite(rv[i]):
                    continue
                if not (np.isfinite(fr[i]) and np.isfinite(f[i])):
                    continue
                xs.append(float(f[i]))
                ys.append(float(fr[i] - coin_mean))

    x = np.array(xs)
    y = np.array(ys)
    n_cases = int(len(x))
    n_pos = int((x > 0).sum()) if n_cases else 0
    counts = {"situation cases on the grid": n_cases, "cases with forecast > 0": n_pos}

    slope = None
    t_slope = None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    sup_val = float(np.mean(y[x > 0])) if n_pos > 0 else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    main = {"name": main_name, "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": threshold}
    supporting = {"name": "mean excess 5-bar return of cases with forecast > 0", "value": sup_val,
                  "passed": sup_pass}
    sc = {"agreement": float(agreement), "passed": True}

    if n_cases < 100 or n_pos < 30:
        status = "not observable"
        decided = (f"The plan's minimum counts are not reached: {n_cases} situation cases (needs 100) and "
                   f"{n_pos} with forecast > 0 (needs 30).")
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so neither rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the slope's t is 2 or more and the positive-forecast cases' mean excess return is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "Reject: the slope's t is -2 or less; heavier volume is followed by smaller 5-day rises."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
