import json
import numpy as np
import pandas as pd
from scipy import stats


def _component_raw(df, comp_id):
    """Return the raw value (last_history_value) of a strategy component, NaN where not recorded."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    if "debug_info.components" in df.columns:
        out = []
        for v in df["debug_info.components"].tolist():
            val = np.nan
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        val = float(x) if x is not None else np.nan
                    except Exception:
                        val = np.nan
            out.append(val)
        return pd.Series(out, index=df.index, dtype=float)
    return pd.Series(np.nan, index=df.index, dtype=float)


def measure(bars):
    H = 10
    MIN_CASES = 30

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    n_active_uncheckable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            # ret20: regime detector component, not recorded -> recomputed from closes inside the window
            ret20 = close / close.shift(20) - 1.0
            fall5 = _component_raw(df, "fall5_swings")
            active = fc != 0
            checkable = active & ret20.notna()
            n_active_uncheckable += int((active & ret20.isna()).sum())
            situ = (ret20 < 0) & (fall5 < 0)
            agree = checkable & situ & (fc < 0)
            n_active += int(checkable.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading_sc = ("the situation is a 20-day return below 0 (recomputed as close[t]/close[t-20]-1 inside the window) "
                  "and a negative raw fall5_swings value, on the short side; active bars in a window's first 20 rows, "
                  f"where the 20-day return cannot be computed ({n_active_uncheckable} bars), are left out of the agreement")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("fewer than 90 % of the active bars are bars with a 20-day fall and a 5-day fall in swing "
                           "units carrying a short forecast" if agreement is not None
                           else "no active bar could be checked against the plan's situation"),
            "reading": reading_sc + ".",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((fc[i], r))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for f, r in coin_cases:
            xs.append(f)
            ys.append(r - mu)

    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    n_cases = int(len(xs))

    slope = None
    slope_t = None
    if n_cases >= 3 and np.std(xs) > 0:
        lr = stats.linregress(xs, ys)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            slope_t = float(lr.slope / lr.stderr)

    short = -ys
    short_mean = float(np.mean(short)) if n_cases > 0 else None
    short_t = None
    if n_cases >= 2:
        sd = float(np.std(short, ddof=1))
        if sd > 0:
            short_t = float(short_mean / (sd / np.sqrt(n_cases)))
    check_passed = (short_mean > 0) if short_mean is not None else None

    main = {
        "name": "slope of excess 10-day return on the forecast (grid bars with forecast < 0)",
        "value": slope,
        "statistic": {"name": "OLS slope t", "value": slope_t} if slope_t is not None else None,
        "threshold": "confirm: slope t >= 2 with the supporting check passing and at least 30 cases; "
                     "reject: slope t <= -2 or short-direction mean excess return t <= -2",
    }
    supporting = {
        "name": "mean short-direction excess 10-day return > 0",
        "value": short_mean,
        "passed": check_passed,
    }
    counts = {"cases": n_cases}

    reading = (reading_sc + "; the coin's mean 10-day return is the mean of its non-overlapping grid returns over all "
               "its windows, the slope t is the OLS slope over its standard error with an intercept, and the short "
               "mean's t is the ordinary t of the mean.")

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"fewer than 30 cases ({n_cases}) on the 10-bar grid with a forecast below 0."
    elif slope_t is None:
        status = "inconclusive"
        decided = "the slope t could not be computed (no spread in the forecast), so neither confirm nor reject applies."
    elif slope_t <= -2 or (short_t is not None and short_t <= -2):
        status = "rejected"
        if slope_t <= -2:
            decided = "slope t <= -2: larger falls in swing units are followed by relatively higher returns."
        else:
            decided = "the short-direction mean excess return has t <= -2."
    elif slope_t >= 2 and check_passed:
        status = "confirmed"
        decided = "slope t >= 2, the short-direction mean excess return is above 0, with at least 30 cases."
    elif slope_t >= 2:
        status = "inconclusive"
        decided = "slope t >= 2 but the supporting check fails (short-direction mean excess return not above 0)."
    else:
        status = "inconclusive"
        decided = "slope t between -2 and 2 and no reject rule met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
