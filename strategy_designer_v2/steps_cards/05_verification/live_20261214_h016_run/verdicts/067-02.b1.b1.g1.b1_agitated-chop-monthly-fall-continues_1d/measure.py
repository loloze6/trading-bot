import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    COMP = "month_fall"
    flat_col = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_components(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        if flat_col in df.columns:
            raw = pd.to_numeric(df[flat_col], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
        # where not recorded, recompute the 30-bar return from this window's closes only
        close = pd.to_numeric(df["close"], errors="coerce")
        recomputed = close / close.shift(30) - 1.0
        return raw.where(raw.notna(), recomputed)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (f < 0)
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
            "main_measure": None,
            "supporting_check": None,
            "counts": {"independent case-days": None},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are short bars after a 30-day "
                           "close-to-close fall (raw 30-bar return below 0), as the Fidelity's situation and side require."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(f[t]) and f[t] < 0:
                    coin_cases.append((ts.iloc[t].normalize(), r, abs(f[t])))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for day, r, a in coin_cases:
            case_rows.append({"coin": coin, "day": day, "x": -(r - drift), "w": a})

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "x", "w"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    reading = ("Situation = raw 30-bar return (last_history_value of month_fall, recomputed from the window's closes "
               "where not recorded) below 0 with forecast below 0; drift = the coin's mean 7-bar return over all grid "
               "cells of all its windows; the t of the |forecast|-weighted mean uses a day-clustered standard error "
               "(per-day sums of w*(x-mean), with G/(G-1) correction, over the sum of weights); the deeper half is the "
               "cases with |forecast| strictly above the median, the shallower half the rest, each half's mean unweighted; "
               "the 30 case-days minimum is reported as 'not observable'.")

    main_name = "|forecast|-weighted mean 7-bar short-side excess return"
    threshold = "confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2"

    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "deeper minus shallower half mean short-side excess return",
                                 "value": None, "passed": None},
            "counts": {"independent case-days": 0, "cases": 0},
            "decided_by": "The plan's minimum of 30 independent case-days is not reached (0 cases).",
            "reading": reading,
        }

    x = cases["x"].values.astype(float)
    wts = cases["w"].values.astype(float)
    sw = wts.sum()
    m = float((x * wts).sum() / sw) if sw > 0 else float("nan")
    cases["dev"] = wts * (x - m)
    per_day = cases.groupby("day")["dev"].sum().values
    G = len(per_day)
    if G > 1 and sw > 0:
        var = (per_day ** 2).sum() / (sw ** 2) * (G / (G - 1.0))
        se = float(np.sqrt(var))
        tstat = float(m / se) if se > 0 else float("nan")
    else:
        tstat = float("nan")

    absf = cases["w"].values
    med = float(np.median(absf))
    deep = cases.loc[cases["w"] > med, "x"]
    shallow = cases.loc[cases["w"] <= med, "x"]
    if len(deep) > 0 and len(shallow) > 0:
        diff = float(deep.mean() - shallow.mean())
        check_pass = bool(diff > 0)
    else:
        diff = None
        check_pass = None

    counts = {"independent case-days": n_days, "cases": n_cases,
              "deeper-half cases": int(len(deep)), "shallower-half cases": int(len(shallow))}

    if n_days < 30:
        status = "not observable"
        decided = "The plan's minimum of 30 independent case-days is not reached (%d)." % n_days
    elif np.isfinite(tstat) and m > 0 and tstat >= 2:
        if check_pass:
            status = "confirmed"
            decided = ("Confirm rule: weighted mean short-side excess return above 0 with t >= 2, and the deeper half "
                       "beats the shallower half.")
        else:
            status = "inconclusive"
            decided = ("Inconclusive rule: the main measure confirms (mean > 0, t >= 2) but the supporting check fails "
                       "(deeper minus shallower not above 0).")
    elif np.isfinite(tstat) and m < 0 and tstat <= -2:
        status = "rejected"
        decided = "Reject rule: weighted mean short-side excess return below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t between -2 and 2 (neither the confirm nor the reject rule is met)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": m,
            "statistic": {"name": "t of the weighted mean, cases of one day taken together",
                          "value": tstat if np.isfinite(tstat) else None},
            "threshold": threshold,
        },
        "supporting_check": {"name": "deeper minus shallower half (median |forecast|) mean short-side excess return",
                             "value": diff, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
