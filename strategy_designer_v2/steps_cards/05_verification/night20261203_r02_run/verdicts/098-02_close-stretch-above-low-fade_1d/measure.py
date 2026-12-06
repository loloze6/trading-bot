import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.close_above_low.last_history_value"
    POST = "debug_info.components.close_above_low.post_pipeline_value"
    POS = "postRebalance_current_allocation"
    T_THR = 2.0
    MIN_COINDAYS = 300
    MIN_DAYS = 100

    # ---------- per coin: mean daily return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            r = c[1:] / c[:-1] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if allr.size else np.nan

    # ---------- situation check + sample building ----------
    n_active = 0
    n_agree = 0
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            low = pd.to_numeric(d["low"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = (pd.to_numeric(d[RAW], errors="coerce").to_numpy(dtype=float)
                   if RAW in d.columns else np.full(len(d), np.nan))
            post = (pd.to_numeric(d[POST], errors="coerce").to_numpy(dtype=float)
                    if POST in d.columns else np.full(len(d), np.nan))
            pos = (pd.to_numeric(d[POS], errors="coerce").to_numpy(dtype=float)
                   if POS in d.columns else np.full(len(d), np.nan))
            trend = d["regime_trend"].astype(str).to_numpy() if "regime_trend" in d.columns else np.array([""] * len(d))
            agit = d["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in d.columns else np.array([""] * len(d))
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            day = ts.dt.floor("D").astype("int64").to_numpy()

            # Situation: the close stands above the day's low (raw stretch > 0); side: short.
            stretch_raw = np.where(np.isfinite(raw), raw,
                                   np.where(np.isfinite(close) & np.isfinite(low),
                                            close - low, np.nan))
            active = np.isfinite(fc) & (fc != 0)
            situ = np.isfinite(stretch_raw) & (stretch_raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

            # Next-day return inside the window
            nxt = np.full(len(d), np.nan)
            if len(d) > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0
            cm = coin_mean.get(coin, np.nan)
            in_reg = (trend == "choppy") & (agit == "calm")
            for i in range(len(d)):
                if not in_reg[i] or not np.isfinite(post[i]) or not np.isfinite(nxt[i]) or not np.isfinite(cm):
                    continue
                rows.append((coin, day[i], -post[i], nxt[i] - cm, pos[i]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "OLS slope of next-day excess return on the stretch (in-regime coin-days)"
    thr_words = "confirm: slope < 0 with t <= -2 (and mean timing gain > 0); reject: slope > 0 with t >= +2; |t| < 2 inconclusive"
    reading = ("Situation taken as raw stretch > 0 (close above the low; prices used where the raw value is unrecorded) with a short "
               "forecast; in-regime means regime_trend 'choppy' and regime_agitation 'calm'; the slope's t is clustered by UTC day "
               "(day-summed score contributions, G/(G-1) correction); the timing gain is averaged over the same in-regime coin-days; "
               "the plan's minimum counts, if missed, give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"in-regime coin-days": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the active bars are short bars with the close above the day's low "
                           f"(agreement {agreement:.3f}): the config's forecast does not do what the Fidelity says."),
            "reading": reading,
        }

    s = pd.DataFrame(rows, columns=["coin", "day", "x", "y", "pos"])
    n = int(len(s))
    n_days = int(s["day"].nunique()) if n else 0
    counts = {"in-regime coin-days": n, "distinct days": n_days}

    slope = None
    t = None
    if n >= 3:
        x = s["x"].to_numpy(float)
        y = s["y"].to_numpy(float)
        xm, ym = x.mean(), y.mean()
        xc = x - xm
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - ym)) / sxx)
            a = ym - b * xm
            e = y - a - b * x
            sc = pd.Series(xc * e).groupby(s["day"].to_numpy()).sum().to_numpy()
            G = len(sc)
            if G > 1:
                var_b = (G / (G - 1)) * float(np.sum(sc ** 2)) / sxx ** 2
                if var_b > 0:
                    t = b / np.sqrt(var_b)
            slope = b

    tg = s["pos"] * s["y"] if n else pd.Series(dtype=float)
    tg = tg[np.isfinite(tg)]
    mean_tg = float(tg.mean()) if len(tg) else None
    check_pass = (mean_tg is not None) and (mean_tg > 0)

    main = {
        "name": main_name,
        "value": None if slope is None else float(slope),
        "statistic": None if t is None else {"name": "day-clustered OLS t", "value": float(t)},
        "threshold": thr_words,
    }
    support = {"name": "mean timing gain (position x next-day excess return)",
               "value": mean_tg, "passed": bool(check_pass) if mean_tg is not None else None}
    sit = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n < MIN_COINDAYS or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum count not reached: {n} in-regime coin-days (need 300) and {n_days} distinct days (need 100).")
    elif slope is None or t is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope < 0 and t <= -T_THR:
        if check_pass:
            status = "confirmed"
            decided = "Confirm rule met: the slope is negative with t <= -2 and the mean timing gain is above 0."
        else:
            status = "inconclusive"
            decided = "The slope is negative with t <= -2 but the supporting check fails (mean timing gain not above 0): inconclusive."
    elif slope > 0 and t >= T_THR:
        status = "rejected"
        decided = "Reject rule met: the slope is positive with t >= +2 (higher closes followed by larger rises than usual)."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: |t| < 2, the slope cannot be told from zero."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
