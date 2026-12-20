import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    FALL_Z = -2.0
    VOL_N = 20
    DONCH_N = 4
    MIN_CASES = 30
    EPS = 1e-9

    def wkey(w):
        try:
            return int(str(w).lstrip("w"))
        except Exception:
            return 10 ** 9

    # ---------- 1. situation check ----------
    n_active = 0
    n_checkable = 0
    n_agree = 0
    n_situation = 0
    n_side = 0

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").astype(float)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            r = (c / c.shift(1) - 1.0)

            # fall z-score of the day's return, several common vol conventions
            sd_inc1 = r.rolling(VOL_N, min_periods=VOL_N).std(ddof=1)
            sd_inc0 = r.rolling(VOL_N, min_periods=VOL_N).std(ddof=0)
            sd_exc1 = r.shift(1).rolling(VOL_N, min_periods=VOL_N).std(ddof=1)
            sd_exc0 = r.shift(1).rolling(VOL_N, min_periods=VOL_N).std(ddof=0)
            zs = [r / sd for sd in (sd_inc1, sd_inc0, sd_exc1, sd_exc0)]
            z_l = [z.shift(2) for z in zs]  # lag 2: the fall two bars ago
            zmat = np.vstack([z.values for z in z_l])
            computable_fall = np.any(np.isfinite(zmat), axis=0)
            with np.errstate(invalid="ignore"):
                fall_hit = np.any(np.where(np.isfinite(zmat), zmat <= FALL_Z + EPS, False), axis=0)

            # position of close in range of closes t-3..t
            hi = c.rolling(DONCH_N, min_periods=DONCH_N).max()
            lo = c.rolling(DONCH_N, min_periods=DONCH_N).min()
            rng = hi - lo
            pos = ((c - lo) / rng.replace(0, np.nan)).values
            exp_side = np.sign(0.5 - pos)

            for i in range(len(df)):
                if f[i] == 0 or not np.isfinite(f[i]):
                    continue
                n_active += 1
                if not computable_fall[i] or not np.isfinite(pos[i]):
                    continue
                n_checkable += 1
                sit = bool(fall_hit[i])
                side_ok = exp_side[i] != 0 and np.sign(f[i]) == exp_side[i]
                n_situation += int(sit)
                n_side += int(side_ok)
                if sit and side_ok:
                    n_agree += 1

    check_reading = ("situation check uses only active bars where the 20-day vol and the 4-close range can be "
                     "computed inside the window, and counts a fall if any common vol convention (fall day in or out "
                     "of the 20 returns, ddof 0 or 1) gives z <= -2; expected side is long when the close sits below "
                     "half of the t-3..t close range, short above")

    main_name = "slope of 10-bar excess return on forecast"
    threshold = "slope t >= 2 with supporting check to confirm; t <= -2 to reject; at least 30 independent cases"

    if n_checkable > 0:
        agreement = n_agree / n_checkable
        if agreement < 0.9:
            what = []
            if n_situation / n_checkable < 0.9:
                what.append(f"only {n_situation / n_checkable:.1%} of active bars follow a >=2-sd fall two bars earlier")
            if n_side / n_checkable < 0.9:
                what.append(f"only {n_side / n_checkable:.1%} of active bars take the side of the recovered share "
                            f"(long under half, short over half)")
            return {
                "status": "mismatch",
                "situation_check": {"agreement": float(agreement), "passed": False},
                "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
                "supporting_check": None,
                "counts": {"active bars": int(n_active), "checkable active bars": int(n_checkable)},
                "decided_by": "The config's active bars disagree with the plan's situation: " + "; ".join(what) + ".",
                "reading": check_reading,
            }
        sit_check = {"agreement": float(agreement), "passed": True}
    else:
        sit_check = {"agreement": None, "passed": True if n_active == 0 else False}

    # ---------- 2. criterion ----------
    case_f = []
    case_x = []
    for coin, wins in bars.items():
        # coin's mean 10-bar return over all windows (non-overlapping grid)
        grid_rets = []
        per_win = []
        for w in sorted(wins.keys(), key=wkey):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
            per_win.append(df)
        if not grid_rets:
            continue
        coin_mean = float(np.mean(grid_rets))

        rows = []
        for df in per_win:
            ts = pd.to_datetime(df["timestamp"], utc=True)
            c = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            for i in range(len(df)):
                if f[i] == 0 or not np.isfinite(f[i]):
                    continue
                ret = np.nan
                if i + H < len(df) and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0:
                    ret = c[i + H] / c[i] - 1.0
                rows.append((ts.iloc[i], f[i], ret))
        rows.sort(key=lambda x: x[0])
        prev = None
        for t, fv, ret in rows:
            if prev is not None and (t - prev) / pd.Timedelta(days=1) < H - EPS:
                continue
            prev = t
            if np.isfinite(ret):
                case_f.append(fv)
                case_x.append(ret - coin_mean)

    case_f = np.asarray(case_f, float)
    case_x = np.asarray(case_x, float)
    n = len(case_f)

    slope = None
    tval = None
    if n >= 3 and np.std(case_f) > 0:
        res = stats.linregress(case_f, case_x)
        slope = float(res.slope)
        tval = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    pos_mask = case_f > 0
    n_pos = int(pos_mask.sum())
    sup_val = float(np.mean(case_x[pos_mask])) if n_pos > 0 else None
    sup_pass = (sup_val is not None and sup_val > 0)

    counts = {"independent cases": int(n), "cases with forecast > 0": n_pos}

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} independent cases across the coins, under the plan's minimum of 30."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so neither rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and feeble rebounds' mean 10-bar excess return is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: weaker rebounds are followed by smaller 10-day returns."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    reading = (check_reading + "; a case is dropped when it falls fewer than 10 days after the coin's previous "
               "counted case (overlapping 10-bar returns), cases without a close 10 bars later in their window are "
               "left out, the slope is OLS of excess return on forecast with its standard-error t, and a supporting "
               "check with no positive-forecast case fails.")

    return {
        "status": status,
        "situation_check": sit_check,
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean 10-bar excess return of cases with forecast > 0 above 0",
            "value": sup_val,
            "passed": bool(sup_pass),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
