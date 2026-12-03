import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    MIN_CASES = 100
    MIN_EXTREME = 20
    T_CONF = 2.0
    T_REJ = -2.0

    COL_RAW = "debug_info.components.stretch.last_history_value"
    COL_X = "debug_info.components.stretch.post_pipeline_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)

            # Fallback distance from prices, in percent, inside the window only.
            sma = close.rolling(20, min_periods=20).mean()
            dist_px = (close / sma - 1.0) * 100.0
            denom = dist_px.abs().shift(1).rolling(60, min_periods=20).mean()
            x_px = (dist_px * 10.0 / denom).clip(-20, 20)
            x_px = x_px.where(denom > 0).clip(lower=0.0)

            raw = pd.to_numeric(df[COL_RAW], errors="coerce") if COL_RAW in df else pd.Series(np.nan, index=df.index)
            xrec = pd.to_numeric(df[COL_X], errors="coerce") if COL_X in df else pd.Series(np.nan, index=df.index)

            dist = raw.where(raw.notna(), dist_px)
            x = xrec.where(xrec.notna(), x_px)

            active = fc != 0
            above = dist > 0
            exp_long = above & (x > 0) & (x < 15.0)
            exp_short = above & (x > 15.0)
            agree = active & ((exp_long & (fc > 0)) | (exp_short & (fc < 0)))
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean signed 5-day excess return (sign of forecast x (return - coin's normal 5-day drift)), regime bars with nonzero forecast"
    thr = "confirm: t >= 2 with at least 100 cases and the giveback check passing; reject: t <= -2 with at least 100 cases"
    sup_name = "mean 5-day excess return of negative-forecast (extreme) cases below 0, with at least 20 such cases"
    reading = ("Expected side from the Fidelity: long where the close is above its 20-day SMA and the standardised distance x is below 1.5 times usual (x<15), "
               "short above it (x read from the stretch component's post-pipeline value, rebuilt from prices where not recorded); "
               "the normal drift is the coin's mean 5-day return on the non-overlapping grid of all its windows; the day-pooled t sums the deviations per UTC day "
               "with a D/(D-1) correction; the 100-case minimum applies always, the 20-extreme-case minimum only where the plan's rule uses it (main t >= 2).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "agreeing bars": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are bars where the close is above its 20-day average with the forecast "
                           "long below 1.5x the usual distance and short beyond it, so the config does not do what the plan's situation and side say."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        coin_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if rt[i] == "rising" and ra[i] == "calm" and fc[i] != 0:
                    coin_rows.append((ts.iloc[i].strftime("%Y-%m-%d"), float(np.sign(fc[i])), r))
        if coin_rets:
            drift = float(np.mean(coin_rets))
            for d, s, r in coin_rows:
                rows.append({"day": d, "sign": s, "ex": r - drift})

    res = pd.DataFrame(rows, columns=["day", "sign", "ex"])
    n_cases = int(len(res))
    ext = res[res["sign"] < 0]
    n_ext = int(len(ext))
    n_days = int(res["day"].nunique()) if n_cases else 0

    mean_v = None
    t_v = None
    if n_cases > 0:
        v = res["sign"] * res["ex"]
        mean_v = float(v.mean())
        dev = (v - mean_v).groupby(res["day"]).sum()
        D = len(dev)
        if D > 1:
            var = float((dev ** 2).sum()) / (n_cases ** 2) * D / (D - 1)
            se = np.sqrt(var)
            t_v = float(mean_v / se) if se > 0 else None

    ext_mean = float(ext["ex"].mean()) if n_ext > 0 else None
    sup_pass = (n_ext >= MIN_EXTREME) and (ext_mean is not None) and (ext_mean < 0)

    counts = {"cases": n_cases, "extreme cases": n_ext, "days of cases": n_days}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Fewer than 100 cases ({n_cases}): the plan's minimum count is not reached."
    elif t_v is None:
        status = "inconclusive"
        decided = "The day-pooled t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_v <= T_REJ:
        status = "rejected"
        decided = "Main measure t <= -2 with at least 100 cases: the stretch-shaped positions lose against holding."
    elif t_v >= T_CONF:
        if n_ext < MIN_EXTREME:
            status = "not observable"
            decided = f"Main t >= 2 but fewer than 20 extreme cases ({n_ext}): the minimum count for the giveback check is not reached."
        elif sup_pass:
            status = "confirmed"
            decided = "Main measure t >= 2 with at least 100 cases, and at least 20 extreme cases with a negative mean excess return."
        else:
            status = "inconclusive"
            decided = "Main measure t >= 2 but the extreme cases' mean excess return is not below 0, so the hump is unproven."
    else:
        status = "inconclusive"
        decided = "-2 < t < 2 with at least 100 cases: neither the confirm nor the reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_v,
            "statistic": ({"name": "t of the mean, cases of one day pooled", "value": t_v} if t_v is not None else None),
            "threshold": thr,
        },
        "supporting_check": {"name": sup_name, "value": ext_mean, "passed": bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
