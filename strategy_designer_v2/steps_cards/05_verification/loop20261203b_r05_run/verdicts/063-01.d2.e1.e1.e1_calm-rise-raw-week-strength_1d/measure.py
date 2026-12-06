import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.week_rise_in_swings.last_history_value"
    H = 5
    T_CONF = 2.0
    T_REJ = -2.0
    MIN_CASES = 40
    MIN_DAYS = 30

    # ---------- 1. Situation check ----------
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
            # Where the component is not recorded, its sign is the sign of the
            # 5-bar return (inside the window only).
            ret5_past = close / close.shift(H) - 1.0
            raw_sign_src = raw.where(raw.notna(), ret5_past)
            active = fc.notna() & (fc != 0)
            situation = raw_sign_src > 0
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {
                "name": "slope of next-5-bar excess return on forecast",
                "value": None,
                "statistic": None,
                "threshold": "t >= 2 confirms (with check), t <= -2 rejects",
            },
            "supporting_check": None,
            "counts": {"grid cells": None, "distinct days": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are bars where the past "
                          "5-day scaled rise is positive with a long (positive) forecast.",
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets_all = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets_all.append(r)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(fc[i]) and fc[i] > 0:
                    coin_rows.append((float(fc[i]), r, ts.iloc[i].strftime("%Y-%m-%d")))
        if len(grid_rets_all) == 0:
            continue
        drift = float(np.mean(grid_rets_all))
        for f, r, d in coin_rows:
            rows.append((f, r - drift, d))

    n_cases = len(rows)
    days = sorted(set(r[2] for r in rows))
    n_days = len(days)
    counts = {"grid cells": n_cases, "distinct days": n_days}

    reading = ("Normal drift is the coin's mean 5-bar return on the same non-overlapping grid over all its windows; "
               "the slope's t uses day-clustered standard errors (x-deviation times residual summed per UTC day, no "
               "small-sample factor); thirds are split by sorted forecast with near-equal sizes (numpy array_split).")

    slope = None
    t = None
    check_val = None
    check_pass = None
    if n_cases >= 3:
        x = np.array([r[0] for r in rows], dtype=float)
        y = np.array([r[1] for r in rows], dtype=float)
        d = np.array([r[2] for r in rows])
        xm = x - x.mean()
        sxx = float(np.sum(xm ** 2))
        if sxx > 0:
            slope = float(np.sum(xm * (y - y.mean())) / sxx)
            intercept = y.mean() - slope * x.mean()
            e = y - intercept - slope * x
            s = pd.Series(xm * e).groupby(d).sum().values
            se = float(np.sqrt(np.sum(s ** 2)) / sxx)
            t = float(slope / se) if se > 0 else None
        order = np.argsort(x, kind="mergesort")
        parts = np.array_split(order, 3)
        if all(len(p) > 0 for p in parts):
            bottom = float(np.mean(y[parts[0]]))
            top = float(np.mean(y[parts[2]]))
            check_val = top
            check_pass = bool(top > 0 and top > bottom)

    main = {
        "name": "slope of next-5-bar excess return on forecast",
        "value": slope,
        "statistic": {"name": "slope t (day-clustered)", "value": t} if t is not None else None,
        "threshold": "t >= 2 with check passing confirms; t <= -2 rejects; otherwise inconclusive",
    }
    supp = {"name": "top-third mean excess return (>0 and > bottom third)",
            "value": check_val, "passed": check_pass}
    sc = {"agreement": float(agreement) if agreement is not None else None, "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum sample not reached: {n_cases} grid cells (need 40) and "
                   f"{n_days} distinct days (need 30).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or zero standard error)."
    elif t >= T_CONF and check_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top third's mean excess return is above 0 and above the bottom third's."
    elif t <= T_REJ:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t >= T_CONF:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t is strictly between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
