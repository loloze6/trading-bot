import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    RAW = "debug_info.components.wide_low_close_excess.last_history_value"

    def recompute_raw(df):
        # P = (high - close) / 20-bar mean range; value = P / mean of prior 60 P - 1
        h = df["high"].astype(float)
        l = df["low"].astype(float)
        c = df["close"].astype(float)
        mean_range = (h - l).rolling(20, min_periods=20).mean()
        p = (h - c) / mean_range.replace(0, np.nan)
        usual = p.shift(1).rolling(60, min_periods=60).mean()
        return p / usual.replace(0, np.nan) - 1.0

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if raw.isna().any():
                rec = recompute_raw(df)
                raw = raw.where(raw.notna(), rec)
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (f > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "forecast-weighted mean excess 2-bar return (in-regime, forecast > 0)"
    threshold = "confirm: > 0 with t >= 2 and Spearman > 0; reject: < 0 with t <= -2; fewer than 30 distinct days: not observable"
    reading = ("Situation = raw component (P over its prior-60 mean, minus 1) > 0 with forecast > 0, raw recomputed from prices only where unrecorded; "
               "in-regime = regime_trend 'choppy' and regime_agitation 'calm'; the coin's mean 2-bar return is taken over the same non-overlapping grid of all its windows; "
               "the t is the weighted mean over a day-clustered standard error (per-case deviations w*(x - mean) summed per UTC day).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct days carrying cases": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the component's "
                           "product exceeds its 60-day usual level (raw value > 0), as the Fidelity's situation requires."
                           if n_active > 0 else "No bar carries a non-zero forecast, so the book never takes the plan's situation."),
            "reading": reading,
        }

    # ---------- criterion ----------
    cases = []
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                all_rets.append(r)
                if tr[i] == "choppy" and ag[i] == "calm" and np.isfinite(f[i]) and f[i] > 0:
                    coin_cases.append((ts.iloc[i].floor("D"), float(f[i]), r))
        if len(all_rets) == 0:
            continue
        mu = float(np.mean(all_rets))
        for d, fv, r in coin_cases:
            cases.append((d, fv, r - mu))

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "w", "x"])
        n_days = int(cdf["day"].nunique())
    else:
        cdf = None
        n_days = 0

    counts = {"distinct days carrying cases": n_days, "cases": n_cases}

    if n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "Spearman(forecast, excess 2-bar return) > 0", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Fewer than 30 distinct days carry cases ({n_days}), so the result is not observable.",
            "reading": reading,
        }

    w = cdf["w"].values
    x = cdf["x"].values
    sw = w.sum()
    m = float((w * x).sum() / sw)
    cdf["u"] = w * (x - m)
    U = cdf.groupby("day")["u"].sum().values
    D = len(U)
    var = (U ** 2).sum() / sw ** 2 * (D / (D - 1)) if D > 1 else np.nan
    se = float(np.sqrt(var)) if np.isfinite(var) else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else float("nan")

    rho = float("nan")
    if n_cases >= 3 and np.std(w) > 0 and np.std(x) > 0:
        rho = float(stats.spearmanr(w, x).correlation)
    rho_ok = bool(np.isfinite(rho) and rho > 0)

    if np.isfinite(t) and m > 0 and t >= 2:
        if rho_ok:
            status = "confirmed"
            decided = "The forecast-weighted mean excess 2-bar return is above 0 with t >= 2 and the rank correlation is above 0."
        else:
            status = "inconclusive"
            decided = "A t >= 2 with a rank correlation at or below 0 is inconclusive."
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess 2-bar return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": m,
            "statistic": {"name": "t of the weighted mean, one deviation per day", "value": t if np.isfinite(t) else None},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "Spearman(forecast, excess 2-bar return) > 0",
            "value": rho if np.isfinite(rho) else None,
            "passed": rho_ok,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
