import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    RAW = "debug_info.components.lag_vs_group.last_history_value"
    MIN_CASES = 300
    MIN_DAYS = 100

    def _raw_from_prices(df):
        # coin's one-day log return minus the mean one-day log return of the coin and its other coins
        c = pd.to_numeric(df["close"], errors="coerce").astype(float)
        lr = [np.log(c / c.shift(1))]
        k = 1
        while f"other_close_{k}" in df.columns:
            oc = pd.to_numeric(df[f"other_close_{k}"], errors="coerce").astype(float)
            lr.append(np.log(oc / oc.shift(1)))
            k += 1
        mat = pd.concat(lr, axis=1)
        return lr[0] - mat.mean(axis=1, skipna=True)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            recomputed = _raw_from_prices(df)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").astype(float)
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: coin's day below the group's average (raw < 0); expected side: long (forecast > 0)
            agree = active & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "forecast-weighted mean drift-adjusted 2-bar return (positive-forecast grid bars)"
    threshold = "confirm: > 0 with t >= 2 and supporting check passing; reject: < 0 with t <= -2"
    sup_name = "mean drift-adjusted 2-bar return, top third minus bottom third of positive forecasts"
    reading_base = (
        "Grid = positions 0,2,4,... of each window, drift = the coin's mean 2-bar return on that grid over all its "
        "windows, t = weighted mean over its day-clustered standard error (per-day sums of weight x deviation from "
        "the weighted mean, D/(D-1) correction), thirds = the n//3 lowest and n//3 highest positive forecasts by rank "
        "with unweighted means, a day = the UTC calendar date of the case's bar, and the plan's 'fewer is "
        "inconclusive' minimum is reported as 'not observable' per the workflow."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"positive-forecast grid cases": None, "distinct days": None},
            "decided_by": (
                f"Only {agreement:.1%} of the active bars are long bars where the coin's one-day return is below the "
                "group's average, under the 90 % the plan's situation (a lagging day, expected rise) requires."
            ),
            "reading": "Situation = raw lag_vs_group value below 0, expected side long (forecast > 0).",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        # drift over all windows of the coin, on the non-overlapping grid
        all_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n - H, H):
                r = c[i + H] / c[i] - 1.0 if (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0) else np.nan
                if np.isfinite(r):
                    all_rets.append(r)
                    per_win.append((r, fc[i], ts.iloc[i]))
        if not all_rets:
            continue
        drift = float(np.mean(all_rets))
        for r, f, t in per_win:
            if np.isfinite(f) and f > 0:
                rows.append({"coin": coin, "adj": r - drift, "w": f, "day": t.strftime("%Y-%m-%d")})

    cases = pd.DataFrame(rows, columns=["coin", "adj", "w", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"positive-forecast grid cases": n_cases, "distinct days": n_days}

    value = None
    tstat = None
    if n_cases > 0 and cases["w"].sum() > 0:
        W = cases["w"].sum()
        value = float((cases["adj"] * cases["w"]).sum() / W)
        dev = cases["w"] * (cases["adj"] - value)
        S = dev.groupby(cases["day"]).sum().values
        D = len(S)
        if D > 1:
            var = (D / (D - 1)) * np.sum(S ** 2) / W ** 2
            se = np.sqrt(var)
            tstat = float(value / se) if se > 0 else None

    sup_value = None
    sup_pass = None
    if n_cases >= 3:
        srt = cases.sort_values("w", kind="mergesort").reset_index(drop=True)
        k = n_cases // 3
        bottom = srt["adj"].iloc[:k].mean()
        top = srt["adj"].iloc[n_cases - k:].mean()
        sup_value = float(top - bottom)
        sup_pass = bool(sup_value > 0)

    main = {
        "name": main_name,
        "value": value,
        "statistic": {"name": "t of the weighted mean, cases of each day summed", "value": tstat} if tstat is not None else None,
        "threshold": threshold,
    }
    sup = {"name": sup_name, "value": sup_value, "passed": sup_pass}
    sc = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (
            f"The plan's minimum of 300 positive-forecast grid cases over 100 distinct days is not reached "
            f"({n_cases} cases over {n_days} days)."
        )
    elif value is None or tstat is None:
        status = "inconclusive"
        decided = "The t-statistic could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The forecast-weighted mean drift-adjusted 2-bar return is above 0 with t >= 2 and the top third beats the bottom third."
    elif value < 0 and tstat <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean drift-adjusted 2-bar return is below 0 with t <= -2."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check (top third above bottom third) fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
