import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_CASES = 100
    MIN_DAYS = 30
    VR_COL = "debug_info.components.wd_vol.last_history_value"

    def is_month_end(ts):
        d = ts.dt.tz_convert("UTC").dt.normalize() if ts.dt.tz is not None else ts.dt.normalize()
        nxt = d + pd.Timedelta(days=1)
        return (nxt.dt.month != d.dt.month).to_numpy()

    def recompute_vr(df):
        ts = pd.to_datetime(df["timestamp"], utc=True).dt.normalize()
        vol = pd.Series(df["volume"].to_numpy(dtype=float), index=ts)
        vol = vol[~vol.index.duplicated(keep="last")]
        out = np.full(len(df), np.nan)
        for i, d in enumerate(ts):
            prior = [d - pd.Timedelta(days=7 * k) for k in range(1, 13)]
            vals = vol.reindex(prior).to_numpy()
            if np.all(np.isfinite(vals)):
                m = vals.mean()
                if m > 0:
                    out[i] = float(df["volume"].iloc[i]) / m
        return out

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    cases = []  # (coin, day, forecast, excess)

    for coin, wins in bars.items():
        prepared = {}
        drift_rets = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            close = df["close"].to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            me = is_month_end(ts)
            prepared[w] = (df, ts, close, fc, me)
            # non-overlapping 3-bar stretches for the coin's normal drift
            for p in range(0, len(close) - H, H):
                if close[p] > 0 and np.isfinite(close[p]) and np.isfinite(close[p + H]):
                    drift_rets.append(close[p + H] / close[p] - 1.0)

        drift = float(np.mean(drift_rets)) if drift_rets else np.nan

        for w, (df, ts, close, fc, me) in prepared.items():
            # raw volume ratio: recorded where active, recomputed from prices elsewhere
            if VR_COL in df.columns:
                vr = pd.to_numeric(df[VR_COL], errors="coerce").to_numpy(dtype=float)
            else:
                vr = np.full(len(df), np.nan)
            active = fc != 0
            need = active & ~np.isfinite(vr)
            if need.any():
                rv = recompute_vr(df)
                vr = np.where(np.isfinite(vr), vr, rv)
            situ = me & np.isfinite(vr) & (vr >= 1.0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

            # ---------- cases: long bets (rise of >= band from lowest level since last bet) ----------
            ref = 0.0
            seen_cells = set()
            for i in range(len(fc)):
                f = fc[i]
                bet = False
                if f <= 0:
                    ref = 0.0
                else:
                    if f - ref >= BAND:
                        bet = True
                        ref = f
                    else:
                        ref = min(ref, f)
                if not (bet and me[i]):
                    continue
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= len(close) or not np.isfinite(drift):
                    continue
                if not (close[i] > 0 and np.isfinite(close[i + H])):
                    continue
                r = close[i + H] / close[i] - 1.0
                cases.append((str(coin), ts.iloc[i].normalize(), float(f), r - drift))

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90

    main_name = "mean excess 3-bar return after month-end high-volume bets (minus coin's normal 3-bar drift)"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and upper-minus-lower > 0; reject: mean < 0 with t <= -2"
    reading = ("Month-end is the bar whose UTC date is the calendar month's last day, the situation needs the raw "
               "same-weekday volume ratio >= 1 (the veto's threshold) with a positive forecast; a case is a long bet "
               "(forecast rise >= 2 from its lowest level since the last bet, from 0 after flat) on a month-end bar, "
               "once per 3-bar grid cell; the t clusters cases by UTC day with a D/(D-1) correction; the upper half is "
               "forecast > median and the lower half forecast <= median; unmet minimum counts give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} bars with a non-zero forecast are long on a "
                           "month's last day with volume at or above its same-weekday 12-week usual, below the 90% needed."),
            "reading": reading,
        }

    n_cases = len(cases)
    days = sorted(set(c[1] for c in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_ex = None
    t_val = None
    diff = None
    if n_cases > 0:
        ex = np.array([c[3] for c in cases])
        mean_ex = float(ex.mean())
        dev = pd.Series(ex - mean_ex, index=[c[1] for c in cases])
        S = dev.groupby(level=0).sum().to_numpy()
        D = len(S)
        if D > 1:
            var = (D / (D - 1.0)) * np.sum(S ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_val = float(mean_ex / se) if se > 0 else None
        fcs = np.array([c[2] for c in cases])
        med = np.median(fcs)
        up = ex[fcs > med]
        lo = ex[fcs <= med]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())

    sup_pass = None if diff is None else bool(diff > 0)
    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed together", "value": t_val},
        "threshold": threshold,
    }
    sup = {"name": "upper-half minus lower-half mean excess return (split at median forecast)",
           "value": diff, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of {MIN_CASES} cases on {MIN_DAYS} distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_val is None:
        status = "inconclusive"
        decided = "No t could be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean excess 3-bar return is above 0 with t >= 2 and the upper-minus-lower difference is above 0."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean excess 3-bar return is below 0 with t <= -2."
    elif mean_ex > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "A confirming t whose upper-minus-lower difference is 0 or below is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
