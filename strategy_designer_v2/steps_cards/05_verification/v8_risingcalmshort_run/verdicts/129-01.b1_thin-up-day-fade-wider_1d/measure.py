import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_CASES = 50
    MIN_DAYS = 30
    COMP = "lightness"

    def _to_dt(s):
        if np.issubdtype(s.dtype, np.number):
            mx = float(np.nanmax(s.values)) if len(s) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def _lightness_raw(df):
        n = len(df)
        flat = [c for c in df.columns
                if COMP in str(c) and "last_history_value" in str(c)]
        if flat:
            return pd.to_numeric(df[flat[0]], errors="coerce").reset_index(drop=True)
        out = np.full(n, np.nan)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].reset_index(drop=True)
            for i in range(n):
                v = col.iloc[i]
                if isinstance(v, str):
                    try:
                        v = json.loads(v)
                    except Exception:
                        v = None
                if isinstance(v, dict):
                    c = v.get(COMP)
                    if isinstance(c, str):
                        try:
                            c = json.loads(c)
                        except Exception:
                            c = None
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            out[i] = float(x)
                        except Exception:
                            pass
        return pd.Series(out)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = []  # (coin, window, df)
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True).copy()
            df["close"] = pd.to_numeric(df["close"], errors="coerce")
            df["volume"] = pd.to_numeric(df["volume"], errors="coerce")
            df["forecast"] = pd.to_numeric(df["forecast"], errors="coerce")
            df["_ts"] = _to_dt(df["timestamp"])
            prepared.append((coin, win, df))

            prev_close = df["close"].shift(1)
            up = df["close"] > prev_close
            up_known = prev_close.notna() & df["close"].notna()
            light = _lightness_raw(df)
            prior_mean = df["volume"].rolling(30, min_periods=30).mean().shift(1)
            recomputed = np.log(df["volume"] / prior_mean)
            light = light.where(light.notna(), recomputed)
            thin = light < 0
            thin_known = light.notna()

            fc = df["forecast"]
            active = fc.notna() & (fc != 0)
            known = up_known & thin_known
            for i in np.where(active.values & known.values)[0]:
                n_active += 1
                if bool(up.iloc[i]) and bool(thin.iloc[i]) and fc.iloc[i] < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    reading = ("The situation is rebuilt as an up close (close above the window's prior close) with the recorded "
               "lightness raw value (log volume over the prior 30-bar mean) below 0, recomputed from volumes where "
               "not recorded, active bars whose situation cannot be evaluated (no prior bar in the window) left out; "
               "a case is a short bet (forecast rising on the short side by at least 2 points from its lowest level "
               "since the last bet), the first one per 5-bar grid cell of each window, needing a close 5 bars later in "
               "the same window; the drift is the coin's mean 5-bar return on the non-overlapping grid of all its "
               "windows; the main t uses day-clustered standard errors (deviations summed per UTC day, with a D/(D-1) "
               "correction); the supporting check is an OLS slope t.")

    main_name = "mean drift-adjusted short 5-bar return per case (before costs)"
    main_thr = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    sup_name = "OLS slope of drift-adjusted short return on |forecast|, t >= 1 and slope > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the active bars are up closes on volume below the prior 30-bar mean "
                           "with a short forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. drift per coin ----------
    drift = {}
    for coin, win, df in prepared:
        c = df["close"].values
        rets = []
        for p in range(0, len(c) - H, H):
            if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                rets.append(c[p + H] / c[p] - 1.0)
        drift.setdefault(coin, []).extend(rets)
    drift = {k: (float(np.mean(v)) if len(v) else np.nan) for k, v in drift.items()}

    # ---------- 3. cases ----------
    ys, sizes, days = [], [], []
    for coin, win, df in prepared:
        fc = df["forecast"].fillna(0.0).values
        c = df["close"].values
        n = len(df)
        bet = np.zeros(n, dtype=bool)
        ref = 0.0
        prev_side = 0
        for i in range(n):
            f = fc[i]
            side = -1 if f < 0 else (1 if f > 0 else 0)
            if side != -1:
                ref = 0.0
                prev_side = side
                continue
            m = -f
            if prev_side != -1:
                ref = 0.0
            if m - ref >= BAND:
                bet[i] = True
                ref = m
            else:
                ref = min(ref, m)
            prev_side = -1
        d = drift.get(coin, np.nan)
        for start in range(0, n, H):
            idx = np.where(bet[start:start + H])[0]
            if len(idx) == 0:
                continue
            t = start + int(idx[0])
            if t + H >= n:
                continue
            if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0 and np.isfinite(d)):
                continue
            r = c[t + H] / c[t] - 1.0
            ys.append(-(r - d))
            sizes.append(abs(fc[t]))
            days.append(df["_ts"].iloc[t].strftime("%Y-%m-%d"))

    n_cases = len(ys)
    n_days = len(set(days))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        which = []
        if n_cases < MIN_CASES:
            which.append(f"fewer than {MIN_CASES} cases ({n_cases})")
        if n_days < MIN_DAYS:
            which.append(f"cases on fewer than {MIN_DAYS} distinct days ({n_days})")
        mean_v = float(np.mean(ys)) if n_cases else None
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": mean_v, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum count is not reached: " + " and ".join(which) + ".",
            "reading": reading,
        }

    y = np.array(ys, dtype=float)
    x = np.array(sizes, dtype=float)
    mean = float(y.mean())
    dev = pd.Series(y - mean).groupby(pd.Series(days)).sum().values
    D = len(dev)
    var_mean = (D / (D - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2) if D > 1 else np.nan
    se = np.sqrt(var_mean) if np.isfinite(var_mean) else np.nan
    t_main = float(mean / se) if (np.isfinite(se) and se > 0) else 0.0

    slope_t = None
    slope = None
    if np.std(x) > 0 and n_cases > 2:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        slope_t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else 0.0
    check_pass = bool(slope is not None and slope > 0 and slope_t is not None and slope_t >= 1.0)

    if mean > 0 and t_main >= 2.0:
        if check_pass:
            status = "confirmed"
            decided = "The mean drift-adjusted short return is above 0 with t of 2 or more and the slope on |forecast| is positive with t of 1 or more."
        else:
            status = "inconclusive"
            decided = "The main t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    elif mean < 0 and t_main <= -2.0:
        status = "rejected"
        decided = "The mean drift-adjusted short return is below 0 with t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": {"name": "t of the mean, cases summed per day", "value": t_main},
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": slope_t, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
