import json
import numpy as np
import pandas as pd


COMP_ID = "fall_in_range"
H = 3


def _raw_component(df, comp_id=COMP_ID):
    """Return a float Series with the component's last_history_value (NaN where not recorded)."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    out = pd.Series(np.nan, index=df.index, dtype=float)
    if "debug_info.components" not in df.columns:
        return out
    vals = []
    for v in df["debug_info.components"].tolist():
        x = np.nan
        try:
            if isinstance(v, str):
                v = json.loads(v)
            if isinstance(v, dict):
                c = v.get(comp_id)
                if isinstance(c, str):
                    c = json.loads(c)
                if isinstance(c, dict):
                    lv = c.get("last_history_value")
                    if lv is not None:
                        x = float(lv)
        except Exception:
            x = np.nan
        vals.append(x)
    return pd.Series(vals, index=df.index, dtype=float)


def measure(bars):
    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = _raw_component(df)
            prev = close.shift(1)
            down_price = close < prev  # False where prev missing (first row of window)
            first_row = prev.isna()
            # down day: raw component > 0, and price closed down (first row: raw value alone decides)
            down = (raw > 0) & (down_price | first_row)
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & down & (f > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Down day = recorded raw fall_in_range > 0 with close below the previous close in the same window "
               "(first row: raw value alone); cases = forecast > 0 with regime_trend 'choppy' and regime_agitation "
               "'agitated' on grid rows 0,3,6,... with a full 3-bar forward return in the window; holding = the coin's "
               "mean 3-bar return on the same grid over all its windows; t = forecast-weighted mean over its "
               "day-clustered standard error (weighted deviations summed per UTC day, G/(G-1) correction); median "
               "split: upper = forecast strictly above the median, lower = at or below; fewer than 30 cases or 30 "
               "distinct days is reported as 'not observable' per the workflow's minimum-count rule.")

    main_name = "forecast-weighted mean excess 3-bar return over holding"
    threshold = "confirm: positive with t >= 2 (and upper-minus-lower > 0); reject: negative with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long on a down day with a positive "
                           "fall-in-range value, as the Fidelity's situation and long side require."
                           if n_active > 0 else "No bar has a non-zero forecast, so the situation cannot be matched."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        hold_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                hold_rets.append(r)
                if np.isfinite(f[i]) and f[i] > 0 and rt[i] == "choppy" and ra[i] == "agitated":
                    coin_cases.append((ts.iloc[i].floor("D"), float(f[i]), r))
        if len(hold_rets) == 0:
            continue
        hm = float(np.mean(hold_rets))
        for d, fi, r in coin_cases:
            rows.append({"coin": coin, "day": d, "f": fi, "ex": r - hm})

    n_cases = len(rows)
    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "ex"])
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": int(n_cases), "distinct days": n_days}

    m = None
    t = None
    if n_cases > 0 and cases["f"].sum() > 0:
        wsum = cases["f"].sum()
        m = float((cases["f"] * cases["ex"]).sum() / wsum)
        cases["dev"] = cases["f"] * (cases["ex"] - m)
        per_day = cases.groupby("day")["dev"].sum().values
        G = len(per_day)
        if G > 1:
            var = (per_day ** 2).sum() / (wsum ** 2) * G / (G - 1)
            se = float(np.sqrt(var))
            t = float(m / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = cases["f"].median()
        up = cases.loc[cases["f"] > med, "ex"]
        lo = cases.loc[cases["f"] <= med, "ex"]
        if len(up) > 0 and len(lo) > 0:
            sup_val = float(up.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {"name": main_name, "value": m,
            "statistic": ({"name": "t of weighted mean, same-day cases pooled", "value": t} if t is not None else None),
            "threshold": threshold}
    support = {"name": "upper-half minus lower-half mean excess return (median forecast split)",
               "value": sup_val, "passed": sup_pass}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = (f"The minimum of 30 cases on 30 distinct days is not reached ({n_cases} cases on {n_days} days).")
    elif m is None or t is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, so neither confirm nor reject is met."
    elif m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The forecast-weighted mean excess return is positive with t >= 2 and the upper-minus-lower difference is above 0."
    elif m > 0 and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check (upper-minus-lower difference above 0) fails, which the plan calls inconclusive."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
