import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.range_in_swing.last_history_value"
    MIN_DAYS = 50

    def _prep(df):
        d = df.copy()
        d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
        d = d.sort_values("timestamp").reset_index(drop=True)
        return d

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = _prep(df)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            in_reg = (d["regime_trend"].astype(str) == "falling") & \
                     (d["regime_agitation"].astype(str) == "agitated")
            hi = pd.to_numeric(d["high"], errors="coerce")
            lo = pd.to_numeric(d["low"], errors="coerce")
            cl = pd.to_numeric(d["close"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            rec_rng = (hi - lo) / cl
            vol = cl.pct_change().rolling(20).std()
            recomputed = rec_rng / vol
            raw_use = raw.where(raw.notna(), recomputed)
            has_range = (raw_use.notna() & (raw_use > 0)) | (raw_use.isna() & (hi > lo))
            situation = in_reg & has_range
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "OLS slope of 10-bar forward return minus coin drift on recorded forecast, falling agitated grid bars"
    thr = "slope t >= 2 (with supporting check) confirms; t <= -2 rejects; between is inconclusive; at least 50 independent days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"independent days of regime grid cases": None},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are long bars inside the falling agitated regime with a measured day range, as the plan's Fidelity situation and long side require.",
            "reading": "Situation taken as: regime_trend falling and regime_agitation agitated with a positive day range (recorded raw value, or recomputed from prices where missing), on the long side.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = _prep(df)
            cl = pd.to_numeric(d["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy()
            tr = d["regime_trend"].astype(str).to_numpy()
            ag = d["regime_agitation"].astype(str).to_numpy()
            ts = d["timestamp"]
            n = len(d)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = cl[p], cl[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if tr[p] == "falling" and ag[p] == "agitated" and np.isfinite(fc[p]):
                    coin_rows.append((coin, ts.iloc[p].normalize(), float(fc[p]), r))
        if len(coin_rets) == 0:
            continue
        drift = float(np.mean(coin_rets))
        for (c, day, f, r) in coin_rows:
            rows.append({"coin": c, "day": day, "x": f, "y": r - drift})

    samp = pd.DataFrame(rows, columns=["coin", "day", "x", "y"])
    n_cases = int(len(samp))
    n_days = int(samp["day"].nunique()) if n_cases else 0
    counts = {"independent days of regime grid cases": n_days, "regime grid cases": n_cases}

    slope = None
    t = None
    if n_cases >= 3:
        x = samp["x"].to_numpy(float)
        y = samp["y"].to_numpy(float)
        xm = x.mean()
        sxx = float(((x - xm) ** 2).sum())
        if sxx > 0:
            b = float(((x - xm) * (y - y.mean())).sum() / sxx)
            a = y.mean() - b * xm
            e = y - a - b * x
            sc = pd.Series((x - xm) * e).groupby(samp["day"].to_numpy()).sum().to_numpy()
            G = len(sc)
            if G > 1:
                var = (G / (G - 1)) * float((sc ** 2).sum()) / sxx ** 2
                if var > 0:
                    slope = b
                    t = b / np.sqrt(var)
            else:
                slope = b

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = float(samp["x"].median())
        above = samp[samp["x"] > med]
        if len(above) > 0:
            sup_val = float(above["y"].mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"The plan's minimum of 50 independent days of regime grid cases is not reached ({n_days} days)."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no spread in the forecast or a single day), so it meets neither the confirm nor the reject rule."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting check passes."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": (float(slope) if slope is not None else None),
            "statistic": ({"name": "slope t, day-clustered (cases on the same day summed)", "value": float(t)} if t is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean 10-bar excess return over drift, grid cases with forecast above the regime-grid median",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": "Drift is each coin's mean 10-bar return over the grid positions of all its windows, the sample and the median are the falling agitated grid bars (read from regime_trend/regime_agitation), the slope t uses day-summed score contributions with a G/(G-1) correction, and the plan's 50-day minimum, when unmet, gives 'not observable' as the workflow requires.",
    }
