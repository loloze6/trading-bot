import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    EPS = 1e-9
    MIN_DAYS = 30

    def _parse_cell(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _comp(df, cid, field):
        flat = "debug_info.components.%s.%s" % (cid, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse_cell(v)
                x = np.nan
                if isinstance(d, dict):
                    c = d.get(cid)
                    if isinstance(c, str):
                        c = _parse_cell(c)
                    if isinstance(c, dict):
                        try:
                            x = float(c.get(field))
                        except Exception:
                            x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        return out

    # ---------- prepare windows ----------
    prepared = {}
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            if "timestamp" in df.columns:
                df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
                df = df.sort_values("timestamp", kind="mergesort")
            df = df.reset_index(drop=True)
            df["close"] = pd.to_numeric(df["close"], errors="coerce")
            df["forecast"] = pd.to_numeric(df["forecast"], errors="coerce")
            prepared[(coin, win)] = df

    # ---------- situation check ----------
    n_active_eval = 0
    n_agree = 0
    n_active_total = 0
    for (coin, win), df in prepared.items():
        close = df["close"]
        if "bitfinex_usd_lending" in df.columns:
            rate = pd.to_numeric(df["bitfinex_usd_lending"], errors="coerce")
        else:
            rate = pd.Series(np.nan, index=df.index, dtype=float)
        rate_rec = _comp(df, "rate_level", "last_history_value")
        rate = rate.where(rate.notna(), rate_rec)
        past_mean = rate.abs().shift(1).rolling(90, min_periods=22).mean()
        z = 10.0 * rate / past_mean
        z = z.where(past_mean > 0)

        fall_px = close / close.shift(3) - 1.0
        fall_rec = _comp(df, "fall_depth", "last_history_value")
        fall = fall_px.where(fall_px.notna(), fall_rec)

        fc = df["forecast"]
        active = fc.notna() & (fc != 0)
        evaluable = z.notna() & fall.notna()
        situation = (z >= 10.0 - EPS) & (fall < 0)
        agree = active & evaluable & situation & (fc < 0)
        n_active_total += int(active.sum())
        n_active_eval += int((active & evaluable).sum())
        n_agree += int(agree.sum())

    if n_active_eval > 0:
        agreement = float(n_agree) / float(n_active_eval)
    else:
        agreement = 1.0
    passed = bool(agreement >= 0.90)

    reading_check = ("The situation is rebuilt per window from the recorded bitfinex_usd_lending rate (rate x 10 / mean of its "
                     "up to 90 previous absolute values, at least 22, >= 10) and the 3-bar close return < 0, side short; "
                     "active bars whose rate history is under 22 values inside the window are left out of the agreement")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {
                "name": "mean unusual 5-bar move of short cases (fall counted positive)",
                "value": None,
                "statistic": None,
                "threshold": "mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject",
            },
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active_eval), "active bars": int(n_active_total)},
            "decided_by": ("Only %.1f%% of the active bars are bars where the lending rate is at or above its 90-day mean "
                           "and the 3-day return is below 0 with a short forecast, under the 90%% required." % (100 * agreement)),
            "reading": reading_check + ".",
        }

    # ---------- coin normal drift over 5 bars (non-overlapping grid, all windows) ----------
    coin_rets = {}
    for (coin, win), df in prepared.items():
        close = df["close"].values
        n = len(close)
        for i in range(0, n, H):
            if i + H < n:
                c0, c1 = close[i], close[i + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    coin_rets.setdefault(coin, []).append(c1 / c0 - 1.0)
    drift = {c: float(np.mean(v)) for c, v in coin_rets.items() if len(v) > 0}

    # ---------- cases ----------
    cases = []  # (day, unusual, abs forecast)
    for (coin, win), df in prepared.items():
        if coin not in drift:
            continue
        close = df["close"].values
        fc = df["forecast"].values
        ts = df["timestamp"] if "timestamp" in df.columns else None
        n = len(close)
        for i in range(0, n, H):
            if i + H >= n:
                continue
            f = fc[i]
            if not (np.isfinite(f) and f < 0):
                continue
            c0, c1 = close[i], close[i + H]
            if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                continue
            if ts is None or pd.isna(ts.iloc[i]):
                continue
            r = c1 / c0 - 1.0
            unusual = -(r - drift[coin])
            day = ts.iloc[i].floor("D")
            cases.append((day, unusual, abs(float(f))))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)

    mean_u = None
    t_val = None
    if n_cases > 0:
        x = np.array([c[1] for c in cases], dtype=float)
        mean_u = float(np.mean(x))
        dev = pd.Series(x - mean_u, index=[c[0] for c in cases]).groupby(level=0).sum().values
        if n_days > 1:
            var_mean = (n_days / (n_days - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
            se = np.sqrt(var_mean)
            t_val = float(mean_u / se) if se > 0 else None

    diff = None
    if n_cases >= 2:
        a = np.array([c[2] for c in cases], dtype=float)
        x = np.array([c[1] for c in cases], dtype=float)
        med = float(np.median(a))
        big = x[a > med]
        small = x[a <= med]
        if len(big) > 0 and len(small) > 0:
            diff = float(np.mean(big) - np.mean(small))
    support_passed = None if diff is None else bool(diff > 0)

    # ---------- decision ----------
    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 independent case-days, all coins together (%d), so the data cannot show the idea." % n_days
    elif t_val is None or mean_u is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2:
        if support_passed:
            status = "confirmed"
            decided = "The mean unusual move is above 0 with t >= 2 and the larger-forecast half beats the smaller half."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule but the supporting difference is not above 0."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2: falls rebound when leverage is expensive."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2 (or its sign disagrees with the mean's)."

    reading = (reading_check + "; cases are bars with forecast < 0 at window positions 0, 5, 10, ... with a full 5-bar return "
               "inside the window, the drift is each coin's mean 5-bar return on that grid over all its windows, the t sums "
               "deviations per UTC day, and the larger-forecast half is |forecast| above the median, the smaller half at or below it.")

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "mean unusual 5-bar move of short cases (fall counted positive)",
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, cases summed per day", "value": float(t_val)},
            "threshold": "mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject",
        },
        "supporting_check": {
            "name": "mean unusual move, larger minus smaller |forecast| half",
            "value": diff,
            "passed": support_passed,
        },
        "counts": {"independent case-days": int(n_days), "cases": int(n_cases)},
        "decided_by": decided,
        "reading": reading,
    }
