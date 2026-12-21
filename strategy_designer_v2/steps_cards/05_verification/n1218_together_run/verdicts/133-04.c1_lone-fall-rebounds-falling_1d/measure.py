import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    FALL_COL = "debug_info.components.fall_depth.last_history_value"
    NET_COL = "debug_info.components.lone_breadth.last_history_value"

    def _to_days(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            unit = "ms" if s.dropna().abs().median() > 1e11 else "s"
            dt = pd.to_datetime(s, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.strftime("%Y-%m-%d").values

    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")

            # coin's 3-day return from prices, inside the window
            r3 = close / close.shift(3) - 1.0
            # fallback on bars without 3 bars of window history: recorded raw component
            if FALL_COL in df.columns:
                rec_fall = pd.to_numeric(df[FALL_COL], errors="coerce")
                r3 = r3.where(r3.notna(), rec_fall)

            # share of the other coins down over 3 days, from their closes
            other_cols = [c for c in df.columns if c.startswith("other_close_")]
            down_cnt = pd.Series(0.0, index=df.index)
            valid_cnt = pd.Series(0.0, index=df.index)
            for c in other_cols:
                oc = pd.to_numeric(df[c], errors="coerce")
                orr = oc / oc.shift(3) - 1.0
                valid = orr.notna()
                valid_cnt += valid.astype(float)
                down_cnt += ((orr < 0) & valid).astype(float)
            down_share = (down_cnt / valid_cnt).where(valid_cnt > 0)
            # fallback: recorded net breadth (up - down); down share <= 0.5 <=> net >= 0 (no flat coins)
            if NET_COL in df.columns:
                net = pd.to_numeric(df[NET_COL], errors="coerce")
                fb = pd.Series(np.where(net.notna(), np.where(net >= 0, 0.0, 1.0), np.nan),
                               index=df.index)
                down_share = down_share.where(down_share.notna(), fb)

            situation = (r3 < 0) & (down_share <= 0.5)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)
    situation_check = {"agreement": agreement, "passed": passed}

    main_name = "mean excess 5-day return after forecast > 0 (vs holding), before costs"
    main_thr = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading = ("Cases are grid bars (positions 0,5,10,... of each window) with forecast > 0 and a close 5 bars later "
               "in the same window, holding is the coin's mean non-overlapping 5-bar return over all its windows, "
               "the day-clustered t uses per-day summed deviations with a D/(D-1) correction, the other coins' down "
               "share is over those with a valid 3-day return (recorded raw values fill the first 3 bars of a window), "
               "and the plan's 30-case/30-day minimum is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Only {:.1%} of the bars with a non-zero forecast are long bars where the coin's 3-day "
                           "return is below 0 and at most half the other coins fell over 3 days (90% needed)."
                           .format(agreement)),
            "reading": reading,
        }

    # ---------------- criterion ----------------
    rows = []
    for coin, wins in bars.items():
        hold_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            days = _to_days(df["timestamp"])
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                hold_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((r, float(fc[i]), days[i]))
        if not hold_rets:
            continue
        mu = float(np.mean(hold_rets))
        for r, f, d in coin_cases:
            rows.append((r - mu, f, d, coin))

    n_cases = len(rows)
    n_days = len(set(r[2] for r in rows)) if rows else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = None
    t_val = None
    slope = None
    if n_cases > 0:
        x = np.array([r[0] for r in rows], dtype=float)
        f = np.array([r[1] for r in rows], dtype=float)
        dd = np.array([r[2] for r in rows])
        mean_ex = float(x.mean())
        dev = pd.Series(x - mean_ex).groupby(dd).sum().values
        D = len(dev)
        if D > 1:
            var = (D / (D - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
            if var > 0:
                t_val = float(mean_ex / np.sqrt(var))
        if n_cases > 1 and np.var(f) > 0:
            fm = f - f.mean()
            slope = float(np.sum(fm * (x - mean_ex)) / np.sum(fm ** 2))

    slope_pass = None if slope is None else bool(slope > 0)
    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed", "value": t_val},
        "threshold": main_thr,
    }
    supp = {"name": "OLS slope of excess 5-day return on forecast > 0", "value": slope, "passed": slope_pass}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = ("The plan's minimum of 30 cases on at least 30 distinct days is not reached "
                   "({} cases on {} days).".format(n_cases, n_days))
    elif t_val is not None and mean_ex > 0 and t_val >= 2 and slope_pass is True:
        status = "confirmed"
        decided = "The mean excess 5-day return is positive with t >= 2 and the slope on the forecast is above 0."
    elif t_val is not None and mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean excess 5-day return is negative with t <= -2."
    else:
        status = "inconclusive"
        if t_val is not None and mean_ex > 0 and t_val >= 2:
            decided = "The mean excess 5-day return has t >= 2 but the slope on the forecast is not above 0."
        else:
            decided = "The t of the mean excess 5-day return lies between -2 and 2 (neither confirm nor reject)."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
