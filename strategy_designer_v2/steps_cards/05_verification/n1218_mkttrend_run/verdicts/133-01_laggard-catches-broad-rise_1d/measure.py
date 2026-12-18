import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    MIN_DAYS = 30
    col_gap = "debug_info.components.lag.last_history_value"
    col_br = "debug_info.components.breadth_s.last_history_value"
    col_mkt = "debug_info.components.mkt_s.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            active = fc != 0
            if not active.any():
                continue
            gap = pd.to_numeric(df[col_gap], errors="coerce").values if col_gap in df.columns else np.full(len(df), np.nan)
            br = pd.to_numeric(df[col_br], errors="coerce").values if col_br in df.columns else np.full(len(df), np.nan)
            mk = pd.to_numeric(df[col_mkt], errors="coerce").values if col_mkt in df.columns else np.full(len(df), np.nan)
            with np.errstate(invalid="ignore"):
                situ = (br > 0) & (mk > 0) & (gap < 0)
            situ = np.where(np.isnan(gap) | np.isnan(br) | np.isnan(mk), False, situ)
            ok = situ & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((ok & active).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean 5-bar excess return over the coin's mean 5-bar return, on grid bars with forecast > 0"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    sc_name = "mean excess of cases with forecast above the cases' median >= mean excess of the remaining cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars where breadth > 0, "
                           "the market's 3-day move > 0 and the coin's 3-day move against the market < 0."),
            "reading": "The situation is checked on the recorded raw values of the strategy components lag, "
                       "breadth_s and mkt_s (same classes and periods as the detector's); a bar missing them counts as outside the situation.",
        }

    # ---------- 2. Criterion ----------
    rows = []  # (day, excess, forecast)
    for coin, wins in bars.items():
        # coin's mean 5-bar return over all its windows (non-overlapping grid)
        all_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f > 0:
                    per_win.append((ts.iloc[i].floor("D"), r, float(f)))
        if not all_rets:
            continue
        drift = float(np.mean(all_rets))
        for d, r, f in per_win:
            rows.append((d, r - drift, f))

    n_cases = len(rows)
    days = pd.Series([r[0] for r in rows]) if rows else pd.Series([], dtype="datetime64[ns, UTC]")
    n_days = int(days.nunique()) if n_cases else 0
    counts = {"distinct case days": n_days, "cases": n_cases}

    mean_ex = None
    tval = None
    sc_val = None
    sc_pass = None
    if n_cases > 0:
        ex = np.array([r[1] for r in rows], dtype=float)
        fcs = np.array([r[2] for r in rows], dtype=float)
        mean_ex = float(ex.mean())
        dev = pd.Series(ex - mean_ex).groupby(days.values).sum().values
        G = len(dev)
        if G > 1:
            se = np.sqrt(np.sum(dev ** 2) * G / (G - 1)) / n_cases
            tval = float(mean_ex / se) if se > 0 else None
        med = float(np.median(fcs))
        hi = ex[fcs > med]
        lo = ex[fcs <= med]
        if len(hi) > 0 and len(lo) > 0:
            sc_val = float(hi.mean() - lo.mean())
            sc_pass = bool(sc_val >= 0)
        else:
            sc_pass = False

    reading = ("Cases are grid bars (positions 0,5,10,... of each window) with forecast > 0 and a close 5 bars later in the same window; "
               "the coin's mean 5-bar return is taken on the same grid over all its windows; the t uses deviations summed per UTC day; "
               "'above the median' is strictly above, the rest are the remaining cases; the plan's 'fewer than 30 distinct case days' "
               "minimum is reported as 'not observable' as the workflow requires.")

    main = {"name": main_name, "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": tval} if tval is not None else None),
            "threshold": threshold}
    sc = {"name": sc_name, "value": sc_val, "passed": sc_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case days, fewer than the plan's minimum of 30."
    elif tval is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and tval >= 2 and sc_pass:
        status = "confirmed"
        decided = "The mean excess is above 0 with t >= 2 and the supporting check passes."
    elif mean_ex < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean excess is below 0 with t <= -2."
    elif tval >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sc,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
