import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 15
    COMP = "width"

    def _comp_raw(df):
        """Raw value of the 'width' component (last_history_value), NaN where not recorded."""
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    try:
                        out[i] = float(c.get("last_history_value"))
                    except (TypeError, ValueError):
                        pass
        return out

    def _width_from_prices(df):
        """Same quantity, rebuilt from the window's prices: range / close / std of last 20 returns."""
        close = pd.to_numeric(df["close"], errors="coerce")
        high = pd.to_numeric(df["high"], errors="coerce")
        low = pd.to_numeric(df["low"], errors="coerce")
        rng = (high - low) / close
        sd = close.pct_change().rolling(20, min_periods=20).std()
        w = rng / sd
        return w.replace([np.inf, -np.inf], np.nan).to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _comp_raw(df)
            rebuilt = _width_from_prices(df)
            width = np.where(np.isfinite(raw), raw, rebuilt)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            # situation: a day with a measurable (positive) width, graded with no threshold; side: short
            agree = active & np.isfinite(width) & (width > 0) & (fc < 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    main_name = "slope of 15-day forward excess return (minus coin's normal 15-day drift) on |forecast|"
    main_thr = "confirm: slope < 0 with day-clustered t <= -2 and supporting check passes; reject: slope > 0 with t >= +2"
    supp_name = "position-weighted mean 15-day short-side excess return"
    reading = ("Situation check counts an active bar as agreeing when the width component's raw value "
               "(recorded, else rebuilt from prices) is positive and the forecast is negative; the drift is the "
               "coin's mean 15-bar return on the non-overlapping grid of all its windows; the slope is OLS with "
               "intercept and its t uses standard errors clustered by calendar day (cases of one day pooled, "
               "G/(G-1) correction); 'position-weighted' uses |postRebalance_current_allocation| on the grid bar as "
               "the weight; the plan's 'fewer than 30 independent grid cases' is applied as the minimum count.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"independent grid cases": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with a positive "
                           "day width, the plan's situation on its short side."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        # normal 15-day drift over all windows of the coin
        all_rets = []
        coin_rows = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            if "postRebalance_current_allocation" in df.columns:
                pos = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").to_numpy(dtype=float)
            else:
                pos = np.full(len(df), np.nan)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if np.isfinite(fc[t]) and fc[t] < 0:
                    day = ts.iloc[t]
                    day = day.floor("D") if pd.notna(day) else None
                    coin_rows.append((r, abs(fc[t]), pos[t], day))
        if len(all_rets) == 0:
            continue
        drift = float(np.mean(all_rets))
        for r, a, p, day in coin_rows:
            rows.append({"excess": r - drift, "size": a, "pos": p, "day": day})

    cases = pd.DataFrame(rows, columns=["excess", "size", "pos", "day"])
    cases = cases.dropna(subset=["excess", "size", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    slope = None
    tstat = None
    if n_cases >= 3 and cases["size"].nunique() > 1 and n_days >= 2:
        y = cases["excess"].to_numpy(dtype=float)
        x = cases["size"].to_numpy(dtype=float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in cases.reset_index(drop=True).groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = n_days
        V = XtX_inv @ meat @ XtX_inv * (G / (G - 1.0))
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    supp_val = None
    supp_pass = None
    sub = cases.dropna(subset=["pos"])
    if len(sub):
        w = sub["pos"].abs().to_numpy(dtype=float)
        if w.sum() > 0:
            supp_val = float(np.sum(-sub["excess"].to_numpy(dtype=float) * w) / w.sum())
            supp_pass = bool(supp_val > 0)
        else:
            supp_pass = False
    else:
        supp_pass = False if n_cases else None

    counts = {"independent grid cases": n_cases, "days with cases": n_days}

    if n_cases < 30:
        status = "not observable"
        decided = f"Only {n_cases} independent grid cases, fewer than the plan's minimum of 30."
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope < 0 and tstat <= -2 and supp_pass:
        status = "confirmed"
        decided = "The slope is negative with t <= -2 and the position-weighted short-side excess is above 0."
    elif slope > 0 and tstat >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: wider days are followed by relatively higher prices."
    elif slope < 0 and tstat <= -2:
        status = "inconclusive"
        decided = "The slope is negative with t <= -2 but the supporting check fails (weighted short-side excess not above 0)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, clustered by day", "value": tstat} if tstat is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {"name": supp_name, "value": supp_val, "passed": supp_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
