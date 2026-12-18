import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    RAW = "debug_info.components.lead.last_history_value"

    def _ts(df):
        return pd.to_datetime(df["timestamp"], utc=True)

    def _fallback_lead(df):
        # The coin's 30-bar log move minus the equal-weight mean of the 30-bar log moves
        # of the run's coins (the coin and its other coins), within the window only.
        c = pd.to_numeric(df["close"], errors="coerce")
        moves = [np.log(c / c.shift(30))]
        k = 1
        while f"other_close_{k}" in df.columns:
            oc = pd.to_numeric(df[f"other_close_{k}"], errors="coerce")
            moves.append(np.log(oc / oc.shift(30)))
            k += 1
        mkt = pd.concat(moves, axis=1).mean(axis=1, skipna=True)
        return moves[0] - mkt

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if raw.isna().any():
                raw = raw.fillna(_fallback_lead(df))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "mean gain (forecast/10) x (7-bar return minus the coin's normal 7-bar drift) on short cases"
    main_thr = "confirm: mean > 0 with day-clustered t >= 2 (and supporting difference < 0); reject: mean < 0 with t <= -2"
    sup_name = "top third minus bottom third by |forecast| of mean excess 7-bar return"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} bars with a non-zero forecast are bars where the "
                           "coin leads the market (raw lead > 0) with a short forecast, below the 90% required."),
            "reading": "The situation is the raw lead component above 0 (recomputed from the coin's and other coins' closes where not recorded), the expected side short.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = _ts(df)
            n = len(df)
            for p in range(0, n - H, H):
                if not (np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0):
                    continue
                r = c[p + H] / c[p] - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[p]) and fc[p] < 0:
                    coin_cases.append((fc[p], r, ts.iloc[p].normalize()))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for f, r, d in coin_cases:
            rows.append({"coin": coin, "forecast": f, "excess": r - drift,
                         "gain": (f / 10.0) * (r - drift), "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "forecast", "excess", "gain", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct days with short cases": n_days, "cases across all coins": n_cases}

    mean_gain = None
    t_val = None
    if n_cases > 0:
        mean_gain = float(cases["gain"].mean())
        dev = cases["gain"] - mean_gain
        per_day = dev.groupby(cases["day"]).sum().to_numpy()
        G = len(per_day)
        if G > 1:
            se = np.sqrt((G / (G - 1)) * np.sum(per_day ** 2)) / n_cases
            if se > 0:
                t_val = float(mean_gain / se)

    diff = None
    if n_cases >= 3:
        s = cases.assign(absf=cases["forecast"].abs()).sort_values("absf", kind="mergesort")
        parts = np.array_split(s["excess"].to_numpy(), 3)
        if len(parts[0]) > 0 and len(parts[-1]) > 0:
            diff = float(np.mean(parts[-1]) - np.mean(parts[0]))
    sup_passed = None if diff is None else bool(diff < 0)

    reading = ("Cases are grid bars 0,7,14,... of each window with forecast < 0 and a close 7 bars later in the same window; "
               "the drift is the coin's mean 7-bar return over all its grid bars in all windows; the t uses day-summed "
               "deviations with a G/(G-1) correction; thirds are cut by sorting |forecast| (stable) into three near-equal "
               "groups, excess return unsigned; the plan's minimum counts, when unmet, give 'not observable'.")

    main = {"name": main_name, "value": mean_gain,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed", "value": t_val},
            "threshold": main_thr}
    sup = {"name": sup_name, "value": diff, "passed": sup_passed}
    sc = {"agreement": agreement, "passed": True}

    if n_days < 30 or n_cases < 100:
        missing = []
        if n_days < 30:
            missing.append(f"{n_days} distinct days with short cases (< 30)")
        if n_cases < 100:
            missing.append(f"{n_cases} cases across all coins (< 100)")
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": "The plan's minimum counts are not reached: " + "; ".join(missing) + ".",
                "reading": reading}

    if t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_gain > 0 and t_val >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "Mean gain > 0 with t >= 2 and the top-minus-bottom third difference < 0: the confirm rule."
        else:
            status = "inconclusive"
            decided = "Mean gain > 0 with t >= 2 but the supporting check fails (difference not below 0): inconclusive by the plan's rule."
    elif mean_gain < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean gain < 0 with t <= -2: the reject rule."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2: inconclusive by the plan's rule."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": decided, "reading": reading}
