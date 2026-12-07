import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.push.last_history_value"

    def _ts(df):
        return pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): a 3-day rise in 30-day swing units (raw value > 0), graded from zero; side long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            # fallback recomputation of the raw component where it is not recorded
            rec = close.pct_change(3) / close.pct_change().rolling(30, min_periods=30).std()
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), rec)
            else:
                raw = rec
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = bool(agreement >= 0.90)
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (
                f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars after a 3-day rise "
                "in 30-day swing units, below the 90% the plan's situation requires."
            ),
            "reading": "The situation is a positive raw volatility-scaled 3-day return (the dead zone only damps), "
                       "on the long side; the regime is left out of this check.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        all_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = _ts(df)
            rt = df["regime_trend"].astype(str).str.strip().str.lower().to_numpy()
            ra = df["regime_agitation"].astype(str).str.strip().str.lower().to_numpy()
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if rt[i] == "rising" and ra[i] == "agitated" and np.isfinite(fc[i]) and fc[i] > 0:
                    day = ts.iloc[i]
                    coin_rows.append((coin, fc[i], r, None if pd.isna(day) else day.strftime("%Y-%m-%d")))
        if not all_rets:
            continue
        mu = float(np.mean(all_rets))
        for c, f, r, d in coin_rows:
            rows.append({"coin": c, "f": f, "x": r - mu, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "f", "x", "day"]).dropna()
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    reading = ("Cases are the grid bars (positions 0,5,10,... of each window) in a rising and agitated regime with forecast > 0; "
               "the coin's mean 5-day return is the mean over that same grid on all its windows; the t is a day-clustered "
               "standard error of the forecast-weighted mean (weighted deviations summed per day, G/(G-1) correction); "
               "the halves are the lower and upper floor(n/2) cases ranked by forecast, compared by unweighted mean excess "
               "return; fewer than 30 cases or 30 days gives 'not observable'.")

    threshold = "confirm: > 0 with t >= 2 (and check passes); reject: < 0 with t <= -2"
    mm_name = "forecast-weighted mean excess 5-day return"

    if n_cases < 30 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "upper-half minus lower-half mean excess return", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"The plan needs at least 30 cases on at least 30 distinct days; the record has {n_cases} cases on {n_days} days.",
            "reading": reading,
        }

    f = cases["f"].to_numpy(dtype=float)
    x = cases["x"].to_numpy(dtype=float)
    W = f.sum()
    m = float((f * x).sum() / W)
    dev = pd.Series(f * (x - m)).groupby(cases["day"].to_numpy()).sum().to_numpy()
    G = len(dev)
    var = (G / (G - 1)) * float((dev ** 2).sum()) / (W ** 2) if G > 1 else np.nan
    se = np.sqrt(var) if np.isfinite(var) else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else float("nan")

    srt = cases.sort_values("f", kind="mergesort").reset_index(drop=True)
    k = n_cases // 2
    lower = srt["x"].iloc[:k]
    upper = srt["x"].iloc[n_cases - k:]
    diff = float(upper.mean() - lower.mean()) if k > 0 else float("nan")
    check_pass = bool(np.isfinite(diff) and diff > 0)

    if np.isfinite(t) and m > 0 and t >= 2:
        if check_pass:
            status = "confirmed"
            decided = "The forecast-weighted mean excess return is above 0 with t >= 2 and the upper half beats the lower half: the confirm rule."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule but the upper-half minus lower-half check fails: inconclusive by the plan."
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return is below 0 with t <= -2: the reject rule."
    else:
        status = "inconclusive"
        decided = "The t of the forecast-weighted mean excess return lies between -2 and 2: the inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": mm_name,
            "value": m,
            "statistic": {"name": "t of the weighted mean, same-day cases taken together",
                          "value": t if np.isfinite(t) else None},
            "threshold": threshold,
        },
        "supporting_check": {"name": "upper-half minus lower-half mean excess return",
                             "value": diff if np.isfinite(diff) else None, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
