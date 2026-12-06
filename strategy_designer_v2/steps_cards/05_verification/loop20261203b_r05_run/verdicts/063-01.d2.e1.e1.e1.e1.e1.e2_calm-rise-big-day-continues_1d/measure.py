import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.scaled_rise.last_history_value"

    # ---------- 1. Situation check: a one-day rise (raw swing-scaled return > 0), long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # where the raw value is not recorded, its sign is the sign of the day's return (inside the window)
            day_ret = close / close.shift(1) - 1.0
            raw_filled = raw.where(raw.notna(), day_ret)
            active = fc.notna() & (fc != 0)
            situ = raw_filled.notna() & (raw_filled > 0)
            agree = active & situ & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True  # nothing active to contradict the plan; the minimum count decides below

    main_name = "OLS slope of excess 5-bar forward return on forecast, in-regime 5-bar grid bars"
    main_threshold = "slope t >= 2 (with supporting check > 0) confirms; slope t <= -2 rejects; otherwise inconclusive"
    check_name = "mean excess 5-bar return, top third minus bottom third by forecast (forecast > 0)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": "Fewer than 90% of bars with a nonzero forecast are one-day rises (positive swing-scaled return) with a long forecast, as the plan's Fidelity requires.",
            "reading": "The situation is a positive raw swing-scaled one-day return (sign of the day's return where the raw value is not recorded), expected side long.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                coin_rows.append((coin, str(w), p, r, fc[p], rt[p], ra[p]))
        if not coin_grid_rets:
            continue
        drift = float(np.mean(coin_grid_rets))
        for (c, w, p, r, f, t_, a_) in coin_rows:
            rows.append({"coin": c, "window": w, "pos": p, "excess": r - drift,
                         "forecast": f, "trend": t_, "agit": a_})

    d = pd.DataFrame(rows, columns=["coin", "window", "pos", "excess", "forecast", "trend", "agit"])
    if len(d):
        d = d[(d["trend"] == "rising") & (d["agit"] == "calm")]
        d = d[d["excess"].notna() & d["forecast"].notna()]
    n_regime = int(len(d))
    pos = d[d["forecast"] > 0] if n_regime else d
    n_pos = int(len(pos))

    slope = None
    t_slope = None
    if n_regime >= 3 and d["forecast"].nunique() > 1:
        lr = stats.linregress(d["forecast"].astype(float).values, d["excess"].astype(float).values)
        slope = float(lr.slope)
        if lr.stderr and np.isfinite(lr.stderr) and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    check_val = None
    if n_pos >= 3:
        ps = pos.sort_values(["forecast", "coin", "window", "pos"], kind="mergesort").reset_index(drop=True)
        k = n_pos // 3
        if k > 0:
            check_val = float(ps["excess"].iloc[-k:].mean() - ps["excess"].iloc[:k].mean())
    check_passed = None if check_val is None else bool(check_val > 0)

    counts = {"in-regime grid bars": n_regime, "in-regime grid bars with forecast > 0": n_pos}

    if n_pos < 100:
        status = "not observable"
        decided = f"The plan's minimum of 100 in-regime grid bars with forecast > 0 is not reached ({n_pos})."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and check_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-minus-bottom-third check is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger swing-scaled rises are followed by smaller excess returns."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": main_threshold,
        },
        "supporting_check": {"name": check_name, "value": check_val, "passed": check_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": ("The regression uses all in-regime grid bars (forecast 0 included) with the coin's drift as the mean of its "
                    "non-overlapping 5-bar grid returns over all windows; thirds are the floor(n/3) lowest and highest forecasts "
                    "after a stable sort by forecast; a shortfall of the 100-case minimum is reported as not observable."),
    }
