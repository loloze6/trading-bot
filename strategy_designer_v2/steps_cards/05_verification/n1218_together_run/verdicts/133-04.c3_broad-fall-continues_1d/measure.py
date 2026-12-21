import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    FC = "debug_info.components.broad_fall.last_history_value"

    def other_close_cols(df):
        return [c for c in df.columns if c.startswith("other_close_")]

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_undetermined = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            own3 = close / close.shift(3) - 1.0
            # fall share: recorded raw value where present, else recomputed from the other coins' closes
            if FC in df.columns:
                share_rec = pd.to_numeric(df[FC], errors="coerce")
            else:
                share_rec = pd.Series(np.nan, index=df.index)
            ocols = other_close_cols(df)
            if ocols:
                oc = df[ocols].apply(pd.to_numeric, errors="coerce")
                r = oc / oc.shift(3) - 1.0
                valid = r.notna().sum(axis=1)
                fell = (r < 0).sum(axis=1)
                share_px = (fell / valid.replace(0, np.nan)).astype(float)
            else:
                share_px = pd.Series(np.nan, index=df.index)
            share = share_rec.where(share_rec.notna(), share_px)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            for i in np.where(active.values)[0]:
                o = own3.iloc[i]
                s = share.iloc[i]
                if pd.isna(o) or pd.isna(s):
                    n_active_undetermined += 1
                    continue
                n_active += 1
                if (o < 0) and (s > 0.5) and (fc.iloc[i] < 0):
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Active bars whose own 3-bar return cannot be computed inside the window (first 3 rows) or whose fall "
               "share is unknown are left out of the situation check; the fall share is the recorded broad_fall raw "
               "value (recomputed from other_close columns where missing); cases are grid bars (positions 0,5,10,... "
               "of each window) with forecast < 0 and a 5-bar return inside the window; drift is the coin's mean "
               "5-bar return on the same grid over all its windows; t is the mean over a day-clustered standard "
               "error (deviations summed per calendar day); the larger-share half is |forecast| strictly above the "
               "median, the smaller-share half at or below it; the plan's 30 case-day minimum maps to 'not observable'.")

    main_name = "mean unusual 5-day move in the short direction (return minus normal drift)"
    thr = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    sup_name = "mean unusual move, larger-|forecast| half minus smaller half"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active),
                       "active bars undetermined": int(n_active_undetermined)},
            "decided_by": ("Fewer than 90% of the active bars are bars where the coin's 3-day return is below 0 and "
                           "more than half the other coins fell over 3 days, with a short forecast."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_all = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                ret = c1 / c0 - 1.0
                grid_all.append(ret)
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    cases.append((ret, abs(f), ts.iloc[i].normalize()))
        if not grid_all:
            continue
        drift = float(np.mean(grid_all))
        for ret, af, day in cases:
            rows.append({"u": -(ret - drift), "absf": af, "day": day})

    cases_df = pd.DataFrame(rows, columns=["u", "absf", "day"])
    n_cases = int(len(cases_df))
    n_days = int(cases_df["day"].nunique()) if n_cases else 0
    counts = {"independent case-days": n_days, "cases": n_cases}

    mean_u = float(cases_df["u"].mean()) if n_cases else None
    t_u = None
    if n_cases and n_days >= 2:
        dev = cases_df["u"] - mean_u
        S = dev.groupby(cases_df["day"]).sum().values
        var = (n_days / (n_days - 1.0)) * float(np.sum(S ** 2)) / (n_cases ** 2)
        if var > 0:
            t_u = float(mean_u / np.sqrt(var))

    sup_val = None
    sup_pass = None
    if n_cases:
        med = float(cases_df["absf"].median())
        big = cases_df.loc[cases_df["absf"] > med, "u"]
        small = cases_df.loc[cases_df["absf"] <= med, "u"]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {"name": main_name, "value": mean_u,
            "statistic": ({"name": "t of the mean, day-clustered", "value": t_u} if t_u is not None else None),
            "threshold": thr}
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent case-days, below the plan's minimum of 30."
    elif mean_u is None or t_u is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed; neither rule is met."
    elif mean_u > 0 and t_u >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean unusual move above 0 with t >= 2 and the larger-share half falls more than the smaller-share half."
    elif mean_u < 0 and t_u <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2: the coin rises more than its drift after broad 3-day falls."
    else:
        status = "inconclusive"
        if mean_u > 0 and t_u >= 2:
            decided = "t >= 2 but the larger-share half does not fall more than the smaller-share half (supporting check fails)."
        else:
            decided = "t of the mean unusual move lies between -2 and 2 (or sign and t disagree): neither confirm nor reject."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
