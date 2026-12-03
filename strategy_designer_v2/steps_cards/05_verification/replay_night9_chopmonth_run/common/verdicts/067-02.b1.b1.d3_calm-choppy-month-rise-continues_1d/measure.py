import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    COMP = "month_move"
    PERIOD = 30

    def _to_dt(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            mx = np.nanmax(v.values) if len(v) else 0
            unit = "ms" if mx > 1e12 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def _comp_raw(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").values.astype(float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].values):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            out[i] = float(x)
                        except (TypeError, ValueError):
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
            f = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            raw = _comp_raw(df)
            # fallback: recompute the 30-bar percent return from closes inside the window
            rec = np.full(len(df), np.nan)
            if len(df) > PERIOD:
                rec[PERIOD:] = (close[PERIOD:] - close[:-PERIOD]) / close[:-PERIOD] * 100.0
            raw = np.where(np.isnan(raw), rec, raw)
            for i in range(len(df)):
                if np.isnan(f[i]) or f[i] == 0:
                    continue
                if np.isnan(raw[i]):
                    continue
                n_active += 1
                if np.sign(raw[i]) != 0 and np.sign(raw[i]) == np.sign(f[i]):
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 7-bar excess return on forecast (non-overlapping grid, choppy calm)"
    thr = "slope t >= 2 confirms (with both sides passing), t <= -2 rejects; at least 100 cases on 60 days, 30 per side"
    reading = ("Criterion cases are grid bars with non-zero forecast that the record's regime columns mark choppy and calm "
               "(the plan's profile added by code), the coin's mean 7-bar return is over all its grid bars in all windows, "
               "the slope's t uses day-clustered standard errors, and the plan's fewer-than-100/30-per-side/60-day minimums "
               "are treated as 'not observable'; the situation check uses the recorded raw 30-bar return (recomputed from "
               "closes where missing) and leaves out active bars where neither is available.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of active bars have a forecast whose sign matches the sign of the 30-bar "
                           "return (long after a monthly rise, short after a monthly fall)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    coin_all = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            f = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = _to_dt(df["timestamp"])
            rt = df["regime_trend"].astype(str).str.lower().values if "regime_trend" in df.columns else None
            ra = df["regime_agitation"].astype(str).str.lower().values if "regime_agitation" in df.columns else None
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                if np.isnan(f[i]) or f[i] == 0:
                    continue
                if rt is None or ra is None or rt[i] != "choppy" or ra[i] != "calm":
                    continue
                day = ts.iloc[i]
                if pd.isna(day):
                    continue
                rows.append((coin, r, float(f[i]), day.floor("D").value))
        coin_all[coin] = float(np.mean(allr)) if len(allr) else np.nan

    if rows:
        d = pd.DataFrame(rows, columns=["coin", "r", "f", "day"])
        d["ex"] = d["r"] - d["coin"].map(coin_all)
        d = d.dropna(subset=["ex", "f"])
    else:
        d = pd.DataFrame(columns=["coin", "r", "f", "day", "ex"])

    n_cases = int(len(d))
    n_days = int(d["day"].nunique()) if n_cases else 0
    n_long = int((d["f"] > 0).sum()) if n_cases else 0
    n_short = int((d["f"] < 0).sum()) if n_cases else 0
    mean_long = float(d.loc[d["f"] > 0, "ex"].mean()) if n_long else None
    mean_short = float(d.loc[d["f"] < 0, "ex"].mean()) if n_short else None
    long_ok = bool(mean_long is not None and mean_long > 0)
    short_ok = bool(mean_short is not None and mean_short < 0)
    check_pass = long_ok and short_ok

    slope, tval = None, None
    if n_cases >= 3 and d["f"].nunique() > 1 and n_days >= 2:
        X = np.column_stack([np.ones(n_cases), d["f"].values.astype(float)])
        y = d["ex"].values.astype(float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in d.groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = n_days
        k = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k))
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    counts = {"cases": n_cases, "days": n_days, "long cases": n_long, "short cases": n_short}
    supporting = {
        "name": "mean excess 7-bar return >0 on long cases and <0 on short cases",
        "value": {"long_mean_excess": mean_long, "short_mean_excess": mean_short} and None,
        "passed": check_pass,
    }
    supporting["value"] = mean_long if mean_long is not None else None
    supporting["name"] = ("mean excess 7-bar return on long cases (value; short mean = %s) must be >0 / <0"
                          % (("%.6f" % mean_short) if mean_short is not None else "none"))

    if n_cases < 100 or n_days < 60 or n_long < 30 or n_short < 30:
        status = "not observable"
        decided = ("A minimum count is not reached (needs at least 100 cases on at least 60 days and 30 per side): "
                   "%d cases on %d days, %d long, %d short." % (n_cases, n_days, n_long, n_short))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and check_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more with enough cases and days, and both sides pass the check."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less with at least 100 cases on at least 60 days."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but one side fails the supporting check."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, day-clustered", "value": tval} if tval is not None else None),
            "threshold": thr,
        },
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
