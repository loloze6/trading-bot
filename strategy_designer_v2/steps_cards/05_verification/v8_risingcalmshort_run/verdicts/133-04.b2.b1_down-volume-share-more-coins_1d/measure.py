import numpy as np
import pandas as pd


def _component_series(df, comp_id, field="last_history_value"):
    """Read a recorded component's value, from a flattened column or from the dict column."""
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    if "debug_info.components" in df.columns:
        out = []
        for v in df["debug_info.components"].values:
            val = np.nan
            if isinstance(v, dict):
                c = v.get(comp_id)
                if isinstance(c, dict):
                    x = c.get(field)
                    try:
                        val = float(x) if x is not None else np.nan
                    except (TypeError, ValueError):
                        val = np.nan
            out.append(val)
        return pd.Series(out, index=df.index, dtype=float)
    return pd.Series(np.nan, index=df.index, dtype=float)


def measure(bars):
    H = 5
    RET_PERIOD = 10
    MIN_DAYS = 30

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_unjudgeable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            ret10 = close / close.shift(RET_PERIOD) - 1.0  # inside the window only
            share = _component_series(df, "down_share", "last_history_value")
            active = fc != 0
            for i in np.where(active.values)[0]:
                r = ret10.iloc[i]
                if pd.isna(r):
                    n_active_unjudgeable += 1
                    continue
                n_active += 1
                s = share.iloc[i]
                in_situation = (r > 0) and pd.notna(s) and (s > 0)
                on_side = fc.iloc[i] < 0
                if in_situation and on_side:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("The situation is checked as: the 10-bar return computed from closes inside the window above 0 and the "
               "recorded down-day volume share above 0, with a negative forecast; active bars in a window's first 10 rows "
               "(no 10-bar return inside the window) are left out of the check; cases are grid bars with a forecast below 0 "
               "and a full 5-bar return inside the window, the coin's mean 5-bar return is taken on the same grid over all "
               "its windows, the weighted mean's t uses per-day summed weighted deviations, the supporting check uses "
               "unweighted group means, and independent days are distinct UTC dates with a case.")

    main_name = "|forecast|-weighted mean excess 5-bar fall (sign flipped), before costs"
    threshold = "t >= 2 (confirm) or t <= -2 (reject) over at least 30 independent days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": (f"Only {0 if agreement is None else agreement:.3f} of active bars are short bars with a positive "
                           "10-day return and a recorded down-day volume share, below the 90 % required."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        coin_all_r = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_all_r.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    coin_rows.append({"coin": coin, "day": ts.iloc[i].strftime("%Y-%m-%d"),
                                      "f": float(f), "r": float(r)})
        if coin_all_r and coin_rows:
            drift = float(np.mean(coin_all_r))
            for row in coin_rows:
                row["fall"] = -(row["r"] - drift)
                rows.append(row)

    cases = pd.DataFrame(rows)
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    value = None
    t = None
    if n_cases > 0:
        wts = cases["f"].abs().values
        x = cases["fall"].values
        sw = wts.sum()
        if sw > 0:
            m = float((wts * x).sum() / sw)
            value = m
            dev = wts * (x - m) / sw
            per_day = pd.Series(dev).groupby(cases["day"].values).sum().values
            G = len(per_day)
            if G > 1:
                var = (G / (G - 1)) * float((per_day ** 2).sum())
                se = np.sqrt(var)
                if se > 0:
                    t = float(m / se)

    support = None
    if n_cases > 0:
        med = float(cases["f"].median())
        below = cases.loc[cases["f"] < med, "fall"]
        above = cases.loc[cases["f"] >= med, "fall"]
        if len(below) > 0 and len(above) > 0:
            support = float(below.mean() - above.mean())
    support_passed = None if support is None else bool(support > 0)

    counts = {"independent days with a case": n_days, "cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than 30 independent days with a case ({n_days})."
    elif value is not None and t is not None and value > 0 and t >= 2:
        if support_passed:
            status = "confirmed"
            decided = "The weighted mean excess fall is positive with t >= 2 over at least 30 days and the supporting check is above 0."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the supporting check is not above 0."
    elif value is not None and t is not None and value < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean excess fall is negative with t <= -2 over at least 30 days."
    else:
        status = "inconclusive"
        decided = "t is between -2 and 2 (or not computable)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": value,
                         "statistic": ({"name": "t of the weighted mean, cases of one day summed", "value": t}
                                       if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess fall below median forecast minus at/above median",
                             "value": support, "passed": support_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
