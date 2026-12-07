import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    AGE = "debug_info.components.stretch_age.last_history_value"
    H = 5

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if AGE in df.columns:
                age = pd.to_numeric(df[AGE], errors="coerce").values
            else:
                age = np.full(len(df), np.nan)
            active = fc != 0
            situation = np.isfinite(age) & (age >= 1)  # inside a falling, agitated stretch (age counted 1, 2, 3, ...)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    if n_active == 0:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": 0},
            "decided_by": "The forecast is never non-zero, so the book never takes the long position the Fidelity's falling, agitated stretch calls for.",
            "reading": "The situation is a bar whose recorded raw stretch age is 1 or more, on the long side.",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars inside a falling, agitated stretch (raw age of 1 or more), as the Fidelity requires.",
            "reading": "The situation is a bar whose recorded raw stretch age is 1 or more, on the long side.",
        }

    # ---------------- 2. criterion ----------------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            in_reg = ((df["regime_trend"].astype(str) == "falling")
                      & (df["regime_agitation"].astype(str) == "agitated")).values
            # stretch ids: runs of consecutive regime bars within this window
            run_id = np.full(n, -1)
            rid = -1
            prev = False
            for i in range(n):
                if in_reg[i]:
                    if not prev:
                        rid += 1
                    run_id[i] = rid
                prev = in_reg[i]
            age = (pd.to_numeric(df[AGE], errors="coerce").values
                   if AGE in df.columns else np.full(n, np.nan))
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for t in range(0, n, H):
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if in_reg[t] and np.isfinite(age[t]):
                    coin_cases.append({
                        "coin": coin, "ret": r, "age": float(age[t]),
                        "day": ts.iloc[t].normalize(),
                        "stretch": f"{coin}|{w}|{run_id[t]}",
                    })
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for c in coin_cases:
            c["excess"] = c["ret"] - drift
            rows.append(c)

    reading = ("The situation is a bar whose recorded raw stretch age is 1 or more on the long side; the coin's mean 5-day return is taken on the same non-overlapping grid of all its windows; "
               "cases lacking a recorded raw age are left out; the slope's t is OLS with day-clustered errors (scores summed per day, factor G/(G-1)); "
               "a separate stretch is a run of consecutive falling-agitated bars within one coin's window; "
               "the plan's 'inconclusive' for too few cases is reported as 'not observable' as the workflow requires.")

    n_cases = len(rows)
    n_stretches = len(set(r["stretch"] for r in rows)) if rows else 0
    counts = {"grid cases": int(n_cases), "separate stretches": int(n_stretches)}
    threshold = "confirm: slope t >= +2 and old-minus-young Welch t >= +2; reject: either t <= -2"
    main_name = "slope of 5-day excess return on raw stretch age"

    if n_cases < 100 or n_stretches < 20:
        days = len(set(r["day"] for r in rows)) if rows else 0
        counts["days"] = int(days)
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "old minus young mean excess 5-day return (Welch t)", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 100 grid cases from at least 20 separate stretches is not reached.",
            "reading": reading,
        }

    d = pd.DataFrame(rows)
    x = d["age"].values.astype(float)
    y = d["excess"].values.astype(float)
    xm, ym = x.mean(), y.mean()
    sxx = float(np.sum((x - xm) ** 2))
    slope = None
    t_slope = None
    if sxx > 0:
        slope = float(np.sum((x - xm) * (y - ym)) / sxx)
        a = ym - slope * xm
        e = y - a - slope * x
        d["score"] = (x - xm) * e
        g = d.groupby("day")["score"].sum().values
        G = len(g)
        if G > 1:
            var_b = (G / (G - 1)) * float(np.sum(g ** 2)) / sxx ** 2
            t_slope = float(slope / np.sqrt(var_b)) if var_b > 0 else None
    n_days = int(d["day"].nunique())
    counts["days"] = n_days

    med = float(np.median(x))
    old = y[x > med]
    young = y[x <= med]
    diff = None
    t_w = None
    if len(old) >= 2 and len(young) >= 2:
        diff = float(old.mean() - young.mean())
        tw = stats.ttest_ind(old, young, equal_var=False).statistic
        t_w = float(tw) if np.isfinite(tw) else None
    counts["old cases"] = int(len(old))
    counts["young cases"] = int(len(young))

    sup_passed = None if t_w is None else bool(t_w >= 2)

    if (t_slope is not None and t_slope <= -2) or (t_w is not None and t_w <= -2):
        status = "rejected"
        decided_by = "Reject rule met: the slope's t is -2 or less, or the old-minus-young Welch t is -2 or less."
    elif t_slope is not None and t_slope >= 2 and t_w is not None and t_w >= 2:
        status = "confirmed"
        decided_by = "Confirm rule met: the slope's t is +2 or more and the old-minus-young Welch t is +2 or more."
    else:
        status = "inconclusive"
        decided_by = "Neither rule met: the t values do not both reach +2 and neither falls to -2 or less."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "slope t (day-clustered)", "value": t_slope},
            "threshold": threshold,
        },
        "supporting_check": {"name": "old minus young mean excess 5-day return (Welch t)",
                             "value": t_w, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
