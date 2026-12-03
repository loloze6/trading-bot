import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    LHV = "debug_info.components.close_near_high.last_history_value"
    MIN_CASES, MIN_DAYS = 200, 100

    # ---------- 1. Situation check (close location in the day's range, short side) ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            hi = pd.to_numeric(d["high"], errors="coerce")
            lo = pd.to_numeric(d["low"], errors="coerce")
            cl = pd.to_numeric(d["close"], errors="coerce")
            rng = hi - lo
            loc_px = np.where(rng > 0, (cl - lo) / rng.where(rng > 0, np.nan), 0.5)
            loc_px = pd.Series(loc_px, index=d.index)
            if LHV in d.columns:
                raw = pd.to_numeric(d[LHV], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            raw_f = raw.where(raw.notna(), loc_px)
            active = fc.notna() & (fc != 0)
            consistent = (raw_f - loc_px).abs() <= 1e-3
            situ = consistent & (raw_f > 0)  # a close above the day's low: short expected
            agree = active & situ & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "clustered-by-day t of the slope of 2-bar excess return on short size (-forecast), rising calm"
    threshold = "confirm: slope < 0 with t <= -2 and top-fifth mean excess < 0; reject: slope > 0 with t >= +2"
    reading = ("Situation bars are those whose recorded raw close location (recomputed from prices where missing) "
               "matches (close-low)/(high-low) and is above 0, active on the short side; the coin's mean 2-day return "
               "is taken over the non-overlapping grid of all its windows (all regimes); the slope's t uses OLS with "
               "score contributions summed per day (CR1 factor G/(G-1)); grid cases in rising calm with forecast 0 "
               "are kept as short size 0; the top fifth is the floor(n/5) cases with the largest short "
               "(stable sort, ties by record order).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent grid cases in rising calm": None, "distinct days": None},
            "decided_by": ("Fewer than 90 % of active bars are short positions on days closing above their low with "
                           "the recorded close location matching the prices (agreement %s)." %
                           (None if agreement is None else round(agreement, 4))),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            cl = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            tr = d["regime_trend"].astype(str).values
            ag = d["regime_agitation"].astype(str).values
            n = len(d)
            for t in range(0, n - H, H):
                c0, c2 = cl[t], cl[t + H]
                if not (np.isfinite(c0) and np.isfinite(c2)) or c0 == 0:
                    continue
                coin_rows.append({
                    "coin": coin, "ret": c2 / c0 - 1.0, "fc": fc[t],
                    "day": ts.iloc[t].normalize(),
                    "rc": (tr[t] == "rising") and (ag[t] == "calm"),
                })
        if not coin_rows:
            continue
        cdf = pd.DataFrame(coin_rows)
        mu = cdf["ret"].mean()
        cdf["exc"] = cdf["ret"] - mu
        rows.append(cdf)

    if rows:
        all_df = pd.concat(rows, ignore_index=True)
        cases = all_df[all_df["rc"] & all_df["fc"].notna() & all_df["exc"].notna()].copy()
    else:
        cases = pd.DataFrame(columns=["coin", "ret", "fc", "day", "rc", "exc"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"independent grid cases in rising calm": n_cases, "distinct days": n_days}

    slope = None
    tstat = None
    top_mean = None
    if n_cases >= 3:
        x = (-cases["fc"].astype(float)).values
        y = cases["exc"].astype(float).values
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * y) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            sc = pd.Series(xc * e).groupby(cases["day"].values).sum().values
            G = len(sc)
            var = float(np.sum(sc ** 2)) / sxx ** 2
            if G > 1:
                var *= G / (G - 1)
            slope = b
            tstat = b / np.sqrt(var) if var > 0 else None
        k = n_cases // 5
        if k > 0:
            order = np.argsort(-x, kind="stable")
            top_mean = float(np.mean(y[order[:k]]))

    check_pass = None if top_mean is None else bool(top_mean < 0)

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("Minimum not reached: %d grid cases in rising calm (need 200) on %d distinct days (need 100)."
                   % (n_cases, n_days))
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the short's size), so neither rule is met."
    elif slope < 0 and tstat <= -2 and check_pass:
        status = "confirmed"
        decided = "The slope is negative with t <= -2 and the top fifth's mean excess 2-day return is below 0."
    elif slope > 0 and tstat >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: returns rise with the close's nearness to the high."
    elif slope < 0 and tstat <= -2:
        status = "inconclusive"
        decided = "t <= -2 but the top fifth's mean excess 2-day return is at or above 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": None if tstat is None else float(tstat),
            "statistic": None if tstat is None else {"name": "slope t, cases of a day summed", "value": float(tstat)},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "top-fifth-by-short mean excess 2-day return < 0",
            "value": top_mean,
            "passed": check_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
