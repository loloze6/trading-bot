import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.range_widening.last_history_value"
    MIN_DAYS = 30

    def recompute_raw(df):
        c = df["close"].astype(float)
        rel = (df["high"].astype(float) - df["low"].astype(float)) / c
        short = rel.rolling(10, min_periods=10).mean()
        long_ = rel.rolling(90, min_periods=90).mean()
        return short / long_ - 1.0

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rec = recompute_raw(df)
            raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "|forecast|-weighted mean short-side excess 10-bar return on regime grid bars"
    main_thr = "confirm: > 0 with t >= 2 and slope check passing; reject: < 0 with t <= -2"
    sup_name = "OLS slope of excess 10-bar return on |forecast| (t <= -1, negative)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the 10-day mean "
                           "relative range exceeds its 90-day mean (widening > 0), as the Fidelity's situation and "
                           "falling outcome require." if n_active > 0 else
                           "The forecast is never non-zero, so no bar shows the plan's situation on its short side."),
            "reading": "Situation taken as raw widening > 0 with a negative forecast (regime excluded from this check); raw value recomputed from prices where not recorded.",
        }

    # ---------- 2. criterion ----------
    # coin drift: mean 10-bar return on the non-overlapping grid over all windows
    drift = {}
    cases = []
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                all_rets.append(r)
                if tr[i] == "choppy" and ag[i] == "calm" and np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((coin, ts.iloc[i], r, abs(float(fc[i]))))
        drift[coin] = float(np.mean(all_rets)) if all_rets else np.nan
        cases.extend(coin_cases)

    rows = []
    for coin, day, r, wabs in cases:
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        ex = r - d
        rows.append({"day": day, "excess": ex, "short_excess": -ex, "w": wabs})
    cdf = pd.DataFrame(rows, columns=["day", "excess", "short_excess", "w"])

    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"independent cases (grid days) with forecast below 0": n_days, "cases (coin grid bars)": n_cases}

    reading = ("Grid of bars 0,10,20,... per window with a full 10-bar return inside the window; regime read as "
               "regime_trend=='choppy' and regime_agitation=='calm'; drift is each coin's mean grid 10-bar return over all "
               "its windows; the weighted mean's t pools each day's weighted deviations (n/(n-1) correction); the slope "
               "check is a plain OLS of unflipped excess return on |forecast|; fewer than 30 grid days is 'not observable'.")

    if n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_days} independent grid days with a forecast below 0, under the plan's minimum of 30.",
            "reading": reading,
        }

    w = cdf["w"].values
    x = cdf["short_excess"].values
    sw = w.sum()
    m = float((w * x).sum() / sw) if sw > 0 else np.nan
    dev = pd.Series(w * (x - m)).groupby(cdf["day"].values).sum().values
    nd = len(dev)
    var = (nd / (nd - 1)) * float((dev ** 2).sum()) / (sw ** 2) if nd > 1 and sw > 0 else np.nan
    se = np.sqrt(var) if np.isfinite(var) else np.nan
    t = float(m / se) if np.isfinite(se) and se > 0 else (np.nan)

    slope = None
    slope_t = None
    sup_pass = False
    if n_cases >= 3 and np.std(w) > 0:
        lr = stats.linregress(w, cdf["excess"].values)
        slope = float(lr.slope)
        slope_t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
        sup_pass = bool(slope < 0 and slope_t is not None and slope_t <= -1)

    if np.isfinite(t) and m > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The weighted mean short-side excess return is above 0 with t >= 2 and the slope is negative with t <= -1."
        else:
            status = "inconclusive"
            decided = "The weighted mean meets the confirm rule (> 0, t >= 2) but the slope check fails."
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean short-side excess return is below 0 with t <= -2: the coin rose beyond its drift after widening."
    else:
        status = "inconclusive"
        decided = "The weighted mean's t lies between -2 and 2 (or cannot be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": m if np.isfinite(m) else None,
            "statistic": {"name": "t of the weighted mean, cases of one day pooled",
                          "value": t if np.isfinite(t) else None},
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": slope_t, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
