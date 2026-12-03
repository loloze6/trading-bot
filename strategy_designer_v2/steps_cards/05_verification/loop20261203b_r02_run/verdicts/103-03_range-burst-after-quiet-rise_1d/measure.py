import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.range_vs_prior5.last_history_value"

    # ---------- 1. Situation check: wide day (raw expansion value > 0) on the long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            rng = (pd.to_numeric(df["high"], errors="coerce") - pd.to_numeric(df["low"], errors="coerce"))
            prior_mean = rng.shift(1).rolling(5, min_periods=5).mean()
            x = rng / prior_mean
            recomputed = 5.0 * (x - 1.0) / (x + 5.0)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on days whose range "
                           "is wider than the mean range of the prior 5 days (raw expansion value > 0)."),
            "reading": "The situation is a raw MeanBarRangeRatio value above 0 (range wider than the prior 5-day mean) with a positive forecast; raw values missing in the record are recomputed from high-low within the window.",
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
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if rt[i] == "choppy" and ra[i] == "calm" and np.isfinite(fc[i]):
                    coin_rows.append((ts.iloc[i].normalize(), r, float(fc[i])))
        if len(all_rets) == 0:
            continue
        hold = float(np.mean(all_rets))
        for d, r, f in coin_rows:
            rows.append((d, r - hold, f))

    n_grid = len(rows)
    n_pos = sum(1 for _, _, f in rows if f > 0)
    counts = {"in-regime grid bars": n_grid, "grid bars with forecast > 0": n_pos}

    slope = None
    t_slope = None
    n_days = 0
    if n_grid >= 3:
        d = np.array([r[0] for r in rows])
        y = np.array([r[1] for r in rows], dtype=float)
        f = np.array([r[2] for r in rows], dtype=float)
        fbar = f.mean()
        fd = f - fbar
        sxx = float(np.sum(fd ** 2))
        if sxx > 0:
            b = float(np.sum(fd * (y - y.mean())) / sxx)
            a = y.mean() - b * fbar
            e = y - a - b * f
            s = pd.Series(fd * e).groupby(pd.Series(d)).sum()
            G = len(s)
            n_days = G
            if G > 1:
                var_b = (G / (G - 1.0)) * float(np.sum(s.values ** 2)) / sxx ** 2
                if var_b > 0:
                    slope = b
                    t_slope = b / np.sqrt(var_b)
            if slope is None:
                slope = b
    counts["days of in-regime grid bars"] = n_days

    pos_ex = [r[1] for r in rows if r[2] > 0]
    mean_pos = float(np.mean(pos_ex)) if len(pos_ex) > 0 else None
    check_pass = (mean_pos is not None) and (mean_pos > 0)

    main = {
        "name": "OLS slope of 5-bar excess return (vs holding) on forecast, in-regime grid bars",
        "value": None if slope is None else float(slope),
        "statistic": None if t_slope is None else {"name": "slope t, cases of one day summed (day-clustered)",
                                                   "value": float(t_slope)},
        "threshold": "t >= 2 with supporting check passing confirms; t <= -2 rejects; otherwise inconclusive",
    }
    supp = {"name": "mean 5-bar excess return on grid bars with forecast > 0",
            "value": mean_pos, "passed": (check_pass if mean_pos is not None else None)}

    reading = ("In-regime means regime_trend 'choppy' and regime_agitation 'calm' on the grid bar; grid bars without a "
               "5-bar forward return inside their window are left out of the measure and the counts; holding is the coin's "
               "mean 5-bar return on the non-overlapping grid of all its windows; the slope's t uses a day-clustered "
               "standard error (score deviations summed per calendar day, G/(G-1) correction); the plan's minimum counts "
               "(100 grid bars, 30 with forecast > 0) are applied as 'not observable'.")

    if n_grid < 100 or n_pos < 30:
        status = "not observable"
        decided_by = (f"Minimum count not reached: {n_grid} in-regime grid bars (need 100) and {n_pos} with forecast > 0 (need 30).")
    elif t_slope is None or not np.isfinite(t_slope):
        status = "inconclusive"
        decided_by = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and check_pass:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the mean excess return on forecast > 0 bars is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
