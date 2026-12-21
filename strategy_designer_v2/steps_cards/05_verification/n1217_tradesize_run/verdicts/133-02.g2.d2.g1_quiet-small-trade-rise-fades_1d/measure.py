import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 10
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30
    T_CONF = 2.0
    T_REJ = -2.0
    SIZE_COL = "debug_info.components.shortfall.last_history_value"

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    n_uncomputable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float)
            fc = df["forecast"].astype(float).fillna(0.0)
            # rise: 3-day close-to-close return > 0
            rise = close / close.shift(3) - 1.0
            # size: recorded raw value of AverageTradeSizeComponent(3, 30); fallback recomputed
            vol = df["volume"].astype(float)
            tc = df["trade_count"].astype(float) if "trade_count" in df.columns else pd.Series(np.nan, index=df.index)
            ats3 = vol.rolling(3).sum() / tc.rolling(3).sum()
            ats30 = vol.rolling(30).sum() / tc.rolling(30).sum()
            size_calc = ats3 / ats30 - 1.0
            if SIZE_COL in df.columns:
                size = df[SIZE_COL].astype(float).where(df[SIZE_COL].notna(), size_calc)
            else:
                size = size_calc
            # count: trade count against its prior 30-day mean, <= 0 for 3 bars in a row
            prior_mean = tc.shift(1).rolling(30).mean()
            cnt = tc / prior_mean - 1.0
            cnt_ok = (cnt <= 0) & cnt.notna()
            cnt_known = cnt.notna() & cnt.shift(1).notna() & cnt.shift(2).notna()
            cnt3 = cnt_ok & cnt_ok.shift(1, fill_value=False) & cnt_ok.shift(2, fill_value=False)

            active = fc != 0
            for i in np.where(active.values)[0]:
                if pd.isna(rise.iloc[i]) or pd.isna(size.iloc[i]) or not cnt_known.iloc[i]:
                    n_uncomputable += 1
                    continue
                n_active += 1
                situ = (rise.iloc[i] > 0) and (size.iloc[i] < 0) and bool(cnt3.iloc[i])
                if situ and fc.iloc[i] < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean short-side excess return over 10 bars (sign flipped, minus coin's normal 10-bar drift)"
    threshold = "t >= 2 confirms (with larger-shortfall half falling at least as much); t <= -2 rejects"
    reading = ("Situation check uses the recorded shortfall raw value (recomputed from volume/trade_count where missing), "
               "a trade-count ratio against the prior 30-bar mean, and leaves out of its denominator active bars whose "
               "history inside the window is too short to compute it; a short bet is a rise in short forecast size of "
               "at least 2 from its lowest size since the last bet (from 0 after a flat or long), the first bet in each "
               "10-bar grid cell from each window's first row is the case, the day-clustered t uses deviations summed "
               "per UTC day with a G/(G-1) correction, and the median split puts cases with |forecast| above the median "
               "in the larger half (at or below in the smaller, switching to at-or-above when none is above).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active_bars_checked": int(n_active), "active_bars_uncomputable": int(n_uncomputable)},
            "decided_by": ("Fewer than 90% of active bars are short bars of the plan's situation (3-day rise, 3-day "
                           "trade size below its 30-day norm, trade count at or under its prior 30-day mean 3 bars running)."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    cases = []  # (day, excess, absfc)
    for coin, wins in bars.items():
        # normal drift: mean 10-bar return on non-overlapping grid across all windows of the coin
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).values
            n = len(close)
            for p in range(0, n - HORIZON, HORIZON):
                if close[p] > 0 and np.isfinite(close[p]) and np.isfinite(close[p + HORIZON]):
                    grid_rets.append(close[p + HORIZON] / close[p] - 1.0)
            prepared.append(df)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for df in prepared:
            close = df["close"].astype(float).values
            fc = df["forecast"].astype(float).fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            ref = 0.0
            prev = 0.0
            taken_cells = set()
            for i in range(n):
                f = fc[i]
                bet = False
                if f >= 0:
                    ref = 0.0
                else:
                    mag = -f
                    if prev >= 0:
                        ref = 0.0
                    if mag - ref >= BAND - 1e-12:
                        bet = True
                        ref = mag
                    else:
                        ref = min(ref, mag)
                prev = f
                if not bet:
                    continue
                cell = i // HORIZON
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if i + HORIZON >= n:
                    continue
                c0, c1 = close[i], close[i + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                ret = c1 / c0 - 1.0
                excess = -(ret - drift)
                cases.append((ts.iloc[i].normalize(), excess, abs(f)))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct_days": int(n_days)}

    mean_val = None
    tstat = None
    if n_cases > 0:
        x = np.array([c[1] for c in cases], dtype=float)
        mean_val = float(np.mean(x))
        if n_days >= 2:
            dev = pd.Series(x - mean_val, index=[c[0] for c in cases]).groupby(level=0).sum().values
            G = len(dev)
            var = (G / (G - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            if var > 0:
                tstat = float(mean_val / np.sqrt(var))

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        a = np.array([c[2] for c in cases], dtype=float)
        x = np.array([c[1] for c in cases], dtype=float)
        med = float(np.median(a))
        big = a > med
        small = ~big
        if big.sum() == 0 or small.sum() == 0:
            big = a >= med
            small = ~big
        if big.sum() > 0 and small.sum() > 0:
            sup_val = float(x[big].mean() - x[small].mean())
            sup_pass = bool(sup_val >= 0)

    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}
    stat = {"name": "t of the mean, cases of one day summed", "value": tstat} if tstat is not None else None
    supporting = {"name": "excess fall of larger-shortfall half minus smaller half", "value": sup_val, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Minimum not reached: {n_cases} cases on {n_days} distinct days, fewer than 30 cases on 30 distinct days."
    elif tstat is None:
        status = "inconclusive"
        decided = "The t-statistic could not be computed (zero variance), so neither confirm nor reject rule is met."
    elif tstat >= T_CONF:
        if sup_pass:
            status = "confirmed"
            decided = "t >= 2 and the larger-shortfall half falls at least as much as the smaller half: confirm rule met."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the larger-shortfall half falls less than the smaller half (or the split failed): inconclusive."
    elif tstat <= T_REJ:
        status = "rejected"
        decided = "t <= -2: these quiet rises keep rising beyond drift, reject rule met."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2: inconclusive."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": mean_val, "statistic": stat, "threshold": threshold},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
