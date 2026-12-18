import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 6
    BAND = 2.0
    RATIO_MIN = 1.5
    EPS = 1e-9
    RAW = "debug_info.components.heavy_vol.last_history_value"
    MIN_DAYS = 100

    def to_ts(s):
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if s.abs().max() > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    n_undetermined = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float).to_numpy()
            vol = d["volume"].astype(float).to_numpy()
            fc = d["forecast"].astype(float).fillna(0.0).to_numpy()
            prev_close = np.r_[np.nan, close[:-1]]
            rising = close > prev_close
            # volume ratio: raw recorded log ratio where present, else recomputed (30 prior bars, current excluded)
            vs = pd.Series(vol)
            recomputed = (vs / vs.shift(1).rolling(30, min_periods=30).mean()).to_numpy()
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").to_numpy()
                ratio = np.where(np.isfinite(raw), np.exp(raw), recomputed)
            else:
                ratio = recomputed
            active = fc != 0
            determinable = np.isfinite(prev_close) & np.isfinite(ratio)
            situation = rising & (ratio >= RATIO_MIN - EPS)
            on_side = fc > 0  # expected side: long (outcome is a rise)
            sel = active & determinable
            n_undetermined += int((active & ~determinable).sum())
            n_active += int(sel.sum())
            n_agree += int((sel & situation & on_side).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)
    reading = ("Active bars whose situation cannot be computed (no previous close or no 30-bar volume history in the "
               "window) are left out of the check; the day of a case is the UTC date of its bar's timestamp; the slope's "
               "t is the ordinary OLS t of excess return on the raw log volume ratio; the 100-day minimum count makes "
               "the status 'not observable' when not reached; the reject rule is checked before the confirm rule.")

    main_name = "mean excess 6-bar return of signal bars over the coin's normal drift (before costs)"
    main_thr = "confirm: mean > 0 with day-clustered t >= 2 (and slope t >= 2); reject: t <= -2"
    sup_name = "OLS slope of excess 6-bar return on raw log volume ratio"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars undetermined": n_undetermined},
            "decided_by": ("No active bars to check." if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long on a rising bar with volume "
                           "at least 1.5 times the prior 30-bar mean, the situation the Fidelity names."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float).to_numpy()
            fc = d["forecast"].astype(float).fillna(0.0).to_numpy()
            ts = to_ts(d["timestamp"])
            raw = (pd.to_numeric(d[RAW], errors="coerce").to_numpy() if RAW in d.columns
                   else np.full(len(d), np.nan))
            n = len(d)
            # coin's normal drift: non-overlapping grid 0, H, 2H...
            for i in range(0, n - H, H):
                if close[i] > 0 and np.isfinite(close[i + H]):
                    grid_rets.append(close[i + H] / close[i] - 1.0)
            # signals: rise of forecast on its (long) side of at least BAND from its lowest level since last bet
            low = 0.0
            taken = set()
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND - EPS:
                    low = f
                    cell = i // H
                    if cell not in taken:
                        taken.add(cell)
                        if i + H < n and close[i] > 0:
                            r = close[i + H] / close[i] - 1.0
                            coin_cases.append((r, raw[i], ts.iloc[i].date()))
                else:
                    low = min(low, f)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for r, x, day in coin_cases:
            if np.isfinite(r):
                rows.append((r - drift, x, day))

    n_cases = len(rows)
    days = sorted(set(r[2] for r in rows))
    n_days = len(days)
    counts = {"distinct days with cases": n_days, "cases": n_cases}

    mean_ex = None
    t_main = None
    if n_cases >= 2:
        ex = np.array([r[0] for r in rows], dtype=float)
        mean_ex = float(ex.mean())
        dev = pd.Series(ex - mean_ex).groupby([r[2] for r in rows]).sum().to_numpy()
        D = len(dev)
        if D > 1:
            var = (D / (D - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_main = float(mean_ex / se) if se > 0 else None

    slope = None
    t_slope = None
    xs = np.array([r[1] for r in rows], dtype=float) if rows else np.array([])
    ys = np.array([r[0] for r in rows], dtype=float) if rows else np.array([])
    m = np.isfinite(xs) & np.isfinite(ys)
    if m.sum() >= 3 and np.ptp(xs[m]) > 0:
        lr = stats.linregress(xs[m], ys[m])
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    counts["cases with raw volume ratio"] = int(m.sum())

    sup_passed = None if t_slope is None else bool(t_slope >= 2)

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, below the plan's minimum of 100."
    elif (t_main is not None and t_main <= -2) or (t_slope is not None and t_slope <= -2):
        status = "rejected"
        decided = "Reject rule met: the mean excess 6-bar return has t <= -2, or the volume slope has t <= -2."
    elif (mean_ex is not None and mean_ex > 0 and t_main is not None and t_main >= 2
          and t_slope is not None and t_slope >= 2):
        status = "confirmed"
        decided = "Confirm rule met: mean excess 6-bar return positive with t >= 2 and volume slope t >= 2."
    else:
        status = "inconclusive"
        decided = ("Neither rule met: the main t is between -2 and 2, or the main t >= 2 with a volume slope t "
                   "between -2 and 2.")

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": (None if t_main is None else
                          {"name": "t of the mean, cases of one day taken together", "value": t_main}),
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name + " (t)", "value": t_slope, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
