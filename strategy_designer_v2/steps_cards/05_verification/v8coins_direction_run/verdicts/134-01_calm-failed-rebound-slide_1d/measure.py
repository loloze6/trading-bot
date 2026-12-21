import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    FALL_THR = -2.0
    TOL = 1e-9

    # ---------- helpers ----------
    def to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            mx = float(np.nanmax(s.values)) if len(s) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            d = pd.to_datetime(s, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True, errors="coerce")
        return d.dt.floor("D")

    def recorded_slide(df):
        col = "debug_info.components.slide.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").values
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].values):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get("slide")
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x)
                    except Exception:
                        pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            r1 = close.pct_change()
            vol = r1.rolling(20, min_periods=20).std()
            fall_now = r1 / vol.replace(0, np.nan)
            fall_lag2 = fall_now.shift(2).values  # sharp_fall, lag 2
            slide_price = (close / close.shift(2) - 1.0).values
            slide_rec = recorded_slide(df)
            regime = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                fl = fall_lag2[i]
                if np.isfinite(fl):
                    fall_ok = fl <= FALL_THR + TOL
                else:
                    fall_ok = regime[i] == "mean_reversion"
                sl = slide_price[i]
                if not np.isfinite(sl):
                    sl = slide_rec[i]
                slide_ok = np.isfinite(sl) and sl < 0
                if fall_ok and slide_ok and f < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 10-bar excess return (minus coin's normal 10-bar drift) on forecast, mean_reversion bars"
    threshold = "confirm: slope > 0 with t >= 2 and mean excess of forecast<0 cases < 0; reject: slope < 0 with t <= -2"
    reading = ("Regime 'mean_reversion' is read from the record's detector column `regime` (which already carries the calm veto); "
               "independence is a greedy per-coin, per-window skip of any mean_reversion bar starting within 10 bars of the previously kept one; "
               "the normal drift is the coin's mean 10-bar return on the 0,10,20,... grid of all its windows; the slope t is cluster-robust (CR1) by UTC day; "
               "below the plan's minimum counts the status is 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the close two days back "
                           "fell by at least 2 usual daily moves and today's close sits below that fall day's close."
                           if n_active > 0 else "The record has no bar with a non-zero forecast, so the situation is never traded."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # normal drift: mean 10-bar return on the grid of all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                a, b = c[p], c[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            reg = df["regime"].astype(str).values
            dd = to_day(df["timestamp"]).values
            last_kept = -10 ** 9
            for i in range(len(df) - H):
                if reg[i] != "mean_reversion":
                    continue
                if i < last_kept + H:
                    continue
                a, b, f = c[i], c[i + H], fc[i]
                if not (np.isfinite(a) and np.isfinite(b) and np.isfinite(f) and a > 0):
                    continue
                last_kept = i
                xs.append(float(f))
                ys.append(b / a - 1.0 - drift)
                days.append(dd[i])

    x = np.asarray(xs, float)
    y = np.asarray(ys, float)
    n_mr = int(len(x))
    n_short = int(np.sum(x < 0))
    counts = {"independent bars with regime mean_reversion": n_mr,
              "of which forecast < 0": n_short}

    short_mean = float(np.mean(y[x < 0])) if n_short > 0 else None
    sup_pass = (short_mean < 0) if short_mean is not None else None
    supporting = {"name": "mean excess 10-bar return of forecast<0 cases", "value": short_mean,
                  "passed": sup_pass}

    if n_mr < 60 or n_short < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": f"The plan's minimum of 60 independent mean_reversion bars with at least 30 at forecast < 0 is not reached ({n_mr}, {n_short}).",
            "reading": reading,
        }

    slope, tval = None, None
    if np.var(x) > 0:
        X = np.column_stack([np.ones(n_mr), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        dser = pd.Series(pd.to_datetime(days)).astype("int64").values
        uniq = np.unique(dser)
        G = len(uniq)
        meat = np.zeros((2, 2))
        for g in uniq:
            m = dser == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
        k = 2
        corr = (G / (G - 1)) * ((n_mr - 1) / (n_mr - k)) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    if slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t cannot be computed (no variation in the forecast), which meets neither the confirm nor the reject rule."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the mean excess return of the short cases is below 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the mean excess return of the short cases is not below 0, so the confirming slope is inconclusive."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: deeper slides are followed by higher excess returns (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "slope t, clustered by day", "value": tval} if tval is not None else None),
                         "threshold": threshold},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
