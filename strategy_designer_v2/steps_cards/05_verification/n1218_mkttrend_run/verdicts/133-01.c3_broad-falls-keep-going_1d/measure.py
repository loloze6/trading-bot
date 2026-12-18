import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    LHV = "debug_info.components.breadth.last_history_value"

    def to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            mx = float(np.nanmax(s.values)) if len(s) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            if mx > 1e14:
                unit = "ns"
            dt = pd.to_datetime(s, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.strftime("%Y-%m-%d").values

    def breadth3_from_prices(df):
        cols = ["close"] + [c for c in df.columns if c.startswith("other_close_")]
        px = df[cols].apply(pd.to_numeric, errors="coerce")
        prev = px.shift(1)
        valid = px.notna() & prev.notna()
        up = ((px > prev) & valid).sum(axis=1)
        dn = ((px < prev) & valid).sum(axis=1)
        n = valid.sum(axis=1)
        daily = (up - dn) / n.replace(0, np.nan)
        return daily.rolling(3, min_periods=3).mean()

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            b_price = breadth3_from_prices(df)
            if LHV in df.columns:
                lhv = pd.to_numeric(df[LHV], errors="coerce")
                b = lhv.where(lhv.notna(), b_price)
            else:
                b = b_price
            active = fc != 0
            n_active += int(active.sum())
            agree = active & (b < 0) & (fc < 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True  # nothing active to contradict the plan; cases will be absent

    main_name = "mean short-side unusual 5-day move (return minus coin's mean 5-day return, sign flipped)"
    threshold = "confirm: mean > 0 with t >= 2 over >= 30 distinct days; reject: t <= -2 over >= 30 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are short bars where the 3-day breadth of the run's coins is below 0, as the plan's Fidelity requires.",
            "reading": "Breadth taken from the recorded breadth component where present, else recomputed from the coin's and other coins' closes (up minus down over coins counted, mean of 3 bars).",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        cand = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            days = to_day(df["timestamp"])
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    cand.append((days[i], float(fc[i]), r))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for d, f, r in cand:
            rows.append({"coin": coin, "day": d, "forecast": f, "dev": -(r - drift)})

    cases = pd.DataFrame(rows, columns=["coin", "day", "forecast", "dev"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    value = float(cases["dev"].mean()) if n_cases else None
    t = None
    if n_days >= 2:
        ds = cases.groupby("day")["dev"].sum()
        sd = ds.std(ddof=1)
        if sd > 0:
            t = float(ds.mean() / (sd / np.sqrt(len(ds))))

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = cases["forecast"].median()
        deep = cases[cases["forecast"] <= med]["dev"]
        shallow = cases[cases["forecast"] > med]["dev"]
        if len(deep) > 0 and len(shallow) > 0:
            sup_val = float(deep.mean() - shallow.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct days of cases, below the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed (no spread across days), so neither rule is met."
    elif value is not None and value > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean short-side unusual move above 0 with t >= 2 over at least 30 days, and the deeper half exceeds the shallower half."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule but the deeper half does not exceed the shallower half, which the plan rules inconclusive."
    elif t <= -2:
        status = "rejected"
        decided = "Mean short-side unusual move has t <= -2 over at least 30 distinct days."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or the mean is not above 0), which the plan rules inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": value,
            "statistic": None if t is None else {"name": "t of the mean over day-summed deviations", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "deeper-half minus shallower-half mean short-side unusual move (split at median forecast)",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"distinct days": n_days, "cases": n_cases},
        "decided_by": decided,
        "reading": "Cases are grid bars (positions 0,5,10,... per window) with forecast < 0 and a full 5-bar return in the window; the coin's mean 5-day return is over all its grid bars in all windows; the deeper half is forecast <= median and the shallower half forecast > median; breadth for the situation check is the recorded component value where present, else recomputed from the closes.",
    }
