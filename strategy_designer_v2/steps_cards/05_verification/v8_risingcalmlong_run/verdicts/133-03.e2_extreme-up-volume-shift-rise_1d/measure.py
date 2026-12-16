import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.upvol_shift.last_history_value"
    MIN_DAYS = 30
    reading = (
        "Situation check: a bar is of the plan's situation, on its side, when the recorded raw "
        "UpDayVolumeShareComponent change is > 0 and the forecast is > 0. An active bar with no "
        "recorded raw value counts as not agreeing. "
        "Criterion: 'all windows' drift is the coin's mean 5-bar return on the non-overlapping "
        "grid of all its windows. 'Top fifth' is forecast >= the 80th percentile of the positive "
        "forecasts on the grid, rising-calm bars with a 5-bar return, all coins pooled, with ties "
        "at the cut counted in. 'Other cases' are the grid rising-calm bars with forecast >= 0 and "
        "below that cut. The t is the day-clustered t: each day's deviations from the mean are "
        "summed, with a D/(D-1) small-sample factor. "
        "Minimum count: fewer than 30 independent top-fifth days gives 'not observable'."
    )

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            active = fc != 0
            n_active += int(active.sum())
            ok = active & (fc > 0) & np.isfinite(raw) & (raw > 0)
            n_agree += int(ok.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess 5-bar return of top-fifth forecast cases in rising calm regime"
    thr_text = "confirm t >= 2 with supporting difference > 0; reject t <= -2; at least 30 top-fifth days"

    if not passed:
        if agreement is None:
            why = "the forecast is never active, so the record shows no bet of the plan's situation"
        else:
            why = (f"only {agreement:.3f} of active bars are long bars with a positive 10-vs-20-day "
                   "up-day volume share change, below 0.9")
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_text},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": why,
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if tr[i] == "rising" and ag[i] == "calm" and np.isfinite(fc[i]):
                    day = ts.iloc[i].strftime("%Y-%m-%d") if pd.notna(ts.iloc[i]) else f"{coin}{w}{i}"
                    coin_rows.append((coin, day, float(fc[i]), r))
        if len(coin_rets) == 0:
            continue
        drift = float(np.mean(coin_rets))
        for (c, d, f, r) in coin_rows:
            rows.append({"coin": c, "day": d, "fc": f, "ex": r - drift})

    cases = pd.DataFrame(rows, columns=["coin", "day", "fc", "ex"])
    pos = cases[cases["fc"] > 0]

    def clustered_t(df):
        x = df["ex"].values
        n = len(x)
        if n < 2:
            return None, 0
        m = float(np.mean(x))
        dev = pd.Series(x - m).groupby(df["day"].values).sum().values
        D = len(dev)
        if D < 2:
            return None, D
        var = float(np.sum(dev ** 2)) / n ** 2 * D / (D - 1)
        if var <= 0:
            return None, D
        return m / np.sqrt(var), D

    if len(pos) == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_text},
            "supporting_check": {"name": "top-fifth minus other cases mean excess return", "value": None, "passed": None},
            "counts": {"top-fifth cases (independent days)": 0, "top-fifth cases": 0, "other cases": int(len(cases))},
            "decided_by": "No positive forecast on the rising calm grid, so fewer than 30 top-fifth days.",
            "reading": reading,
        }

    cut = float(np.quantile(pos["fc"].values, 0.8))
    top = cases[cases["fc"] >= cut]
    other = cases[(cases["fc"] >= 0) & (cases["fc"] < cut)]

    mean_top = float(top["ex"].mean()) if len(top) else None
    t_top, n_days = clustered_t(top) if len(top) else (None, 0)
    mean_other = float(other["ex"].mean()) if len(other) else None
    diff = (mean_top - mean_other) if (mean_top is not None and mean_other is not None) else None
    sup_pass = None if diff is None else bool(diff > 0)

    counts = {
        "top-fifth cases (independent days)": int(n_days),
        "top-fifth cases": int(len(top)),
        "other cases": int(len(other)),
    }

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than 30 top-fifth cases (independent days): {n_days}."
    elif t_top is None:
        status = "inconclusive"
        decided = "The t of the top-fifth mean could not be computed (no spread), so neither rule is met."
    elif t_top >= 2 and sup_pass:
        status = "confirmed"
        decided = "The top-fifth mean excess return has t >= 2 and the supporting difference is above 0."
    elif t_top <= -2:
        status = "rejected"
        decided = "The top-fifth mean excess return has t <= -2."
    elif t_top >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting difference is at or below 0 (or not measurable)."
    else:
        status = "inconclusive"
        decided = "The top-fifth mean excess return has a t between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_top,
            "statistic": None if t_top is None else {"name": "day-clustered t of the mean", "value": float(t_top)},
            "threshold": thr_text,
        },
        "supporting_check": {
            "name": "top-fifth minus other cases mean excess 5-bar return",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
