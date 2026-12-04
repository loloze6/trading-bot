import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    COMP = "scaled_fall"
    MIN_CASES = 30

    def _parse_comp(v):
        # returns last_history_value of COMP from a debug_info.components cell, or nan
        if v is None:
            return np.nan
        if isinstance(v, float) and np.isnan(v):
            return np.nan
        d = v
        if isinstance(v, str):
            try:
                d = json.loads(v)
            except Exception:
                return np.nan
        if isinstance(d, dict):
            c = d.get(COMP)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    return float(x)
                except Exception:
                    return np.nan
        return np.nan

    def _raw_values(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            raw = pd.to_numeric(df[col], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_parse_comp).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # where the component is not recorded, recompute its sign-carrying part from prices
        # (the day's return; dividing by a positive 30-day std does not change its sign)
        close = pd.to_numeric(df["close"], errors="coerce")
        day_ret = close / close.shift(1) - 1.0
        raw = raw.where(raw.notna(), day_ret)
        return raw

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
            active = fc.notna() & (fc != 0)
            situation = raw < 0  # a one-day fall
            agree = active & situation & (fc > 0)  # expected side: long (a rise)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "OLS slope of 3-bar forward return minus coin mean 3-bar return on forecast"
    threshold = "slope t >= 2 (with supporting check) confirms; t <= -2 rejects; at least 30 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are one-day-fall bars with a positive "
                          "(long) forecast, as the Fidelity's situation and side require.",
            "reading": "The situation is a negative raw scaled return (day's return below 0), recomputed from "
                       "closes where the component is not recorded; the expected side is long.",
        }

    # ---------- 2. criterion ----------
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
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if (trend[i] == "falling" and agit[i] == "agitated"
                        and np.isfinite(fc[i]) and fc[i] > 0 and not pd.isna(ts.iloc[i])):
                    coin_rows.append((ts.iloc[i].floor("D"), float(fc[i]), r))
        if len(coin_grid_rets) == 0:
            continue
        mu = float(np.mean(coin_grid_rets))
        for d, f, r in coin_rows:
            rows.append((d, f, r - mu))

    n_cases = len(rows)
    n_days = len(set(r[0] for r in rows)) if rows else 0

    slope = None
    t_stat = None
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        cd = pd.DataFrame(rows, columns=["day", "f", "y"])
        f = cd["f"].values
        y = cd["y"].values
        if f.sum() > 0:
            sup_val = float(np.sum(y * f) / np.sum(f))
            sup_pass = bool(sup_val > 0)
        if n_cases >= 3:
            xc = f - f.mean()
            sxx = float(np.sum(xc ** 2))
            if sxx > 0:
                b = float(np.sum(xc * y) / sxx)
                a = float(y.mean() - b * f.mean())
                e = y - a - b * f
                score = pd.Series(xc * e).groupby(cd["day"].values).sum().values
                G = len(score)
                if G > 1:
                    var_b = (G / (G - 1.0)) * float(np.sum(score ** 2)) / (sxx ** 2)
                    slope = b
                    if var_b > 0:
                        t_stat = float(b / np.sqrt(var_b))

    counts = {"cases": n_cases, "days": n_days, "active bars": n_active}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 30 cases (falling, agitated grid bars with a positive forecast) were found."
    elif t_stat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or one day only), which meets neither the confirm nor the reject rule."
    elif t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more, the forecast-weighted mean excess return is above 0, with at least 30 cases."
    elif t_stat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 30 cases."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None),
                            "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "slope t, clustered by day", "value": t_stat}
                                       if t_stat is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "forecast-weighted mean of 3-bar return minus coin mean 3-bar return > 0",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Each case is a falling-and-agitated grid bar (positions 0, 3, 6, ... of each window) with a positive forecast and a full "
                    "3-bar forward return inside its window. The coin's mean is taken over all its full 3-bar grid returns in all windows. "
                    "The slope is a one-variable least-squares fit with an intercept. 'Cases on the same day summed as one piece of evidence' "
                    "is read as a day-clustered standard error, with the G/(G-1) correction."),
    }
