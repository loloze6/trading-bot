import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "gain20"
    MIN_POS = 30

    def _raw_component(df):
        """Raw value of gain20 (last_history_value) per bar, NaN where not recorded."""
        n = len(df)
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(n, np.nan)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].to_numpy()
            for i, v in enumerate(col):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        val = c.get("last_history_value")
                        try:
                            out[i] = float(val)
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
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            # where not recorded, recompute the 20-bar percent return from prices (inside the window)
            recomputed = np.full(len(df), np.nan)
            if len(df) > 20:
                recomputed[20:] = (close[20:] / close[:-20] - 1.0) * 100.0
            raw = np.where(np.isnan(raw), recomputed, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & np.isfinite(raw) & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = (agreement is not None) and (agreement >= 0.9)

    main_name = "t of the slope of drift-removed 5-bar forward return on forecast (in-regime grid, same-day cases pooled)"
    threshold = "t >= 2 (with supporting mean > 0) confirms; t <= -2 rejects; at least 30 grid cases with forecast > 0"
    reading = ("Situation = recorded raw 20-bar gain > 0 with forecast > 0 (prices used only where the raw value is missing); "
               "the coin's drift is the mean 5-bar return on the non-overlapping grid of all its windows (all bars); "
               "in-regime means regime_trend == 'choppy' and regime_agitation == 'agitated'; the regression uses all in-regime "
               "grid cases (forecast zero included) and 'same-day cases pooled' is read as a day-clustered standard error of the OLS slope.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases with forecast > 0 inside the regime": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are bars with a positive 20-day gain "
                           "and a long forecast, as the plan's Fidelity requires."
                           if agreement is not None else "No bar has a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    drift_parts = {}
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                all_rets.append(r)
                rows.append({
                    "coin": coin,
                    "day": ts.iloc[t].floor("D"),
                    "ret": r,
                    "fc": fc[t],
                    "inreg": (rt[t] == "choppy") and (ra[t] == "agitated"),
                })
        drift_parts[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    grid = pd.DataFrame(rows, columns=["coin", "day", "ret", "fc", "inreg"])
    if len(grid):
        grid["drift"] = grid["coin"].map(drift_parts)
        grid["ex"] = grid["ret"] - grid["drift"]
        samp = grid[grid["inreg"]].dropna(subset=["ex", "fc"])
    else:
        samp = grid

    pos = samp[samp["fc"] > 0] if len(samp) else samp
    n_pos = int(len(pos))
    n_days_pos = int(pos["day"].nunique()) if n_pos else 0
    sup_mean = float(pos["ex"].mean()) if n_pos else None
    sup_pass = (sup_mean is not None) and (sup_mean > 0)

    slope = None
    tval = None
    if len(samp) >= 3:
        x = samp["fc"].to_numpy(dtype=float)
        y = samp["ex"].to_numpy(dtype=float)
        xc = x - x.mean()
        sxx = float(np.sum(xc * xc))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            scores = pd.Series(xc * e).groupby(samp["day"].to_numpy()).sum().to_numpy()
            G = len(scores)
            if G > 1:
                var_b = float(np.sum(scores ** 2)) / (sxx ** 2) * G / (G - 1)
                if var_b > 0:
                    slope = b
                    tval = float(b / np.sqrt(var_b))
            if slope is None:
                slope = b

    counts = {
        "grid cases with forecast > 0 inside the regime": n_pos,
        "days of those cases": n_days_pos,
        "in-regime grid cases in the regression": int(len(samp)),
        "days in the regression": int(samp["day"].nunique()) if len(samp) else 0,
    }

    if n_pos < MIN_POS:
        status = "not observable"
        decided = f"Only {n_pos} grid cases with forecast > 0 inside the regime, fewer than the plan's minimum of 30."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast or too few days), so neither rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting mean is above 0, with at least 30 grid cases with forecast > 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 30 cases with forecast > 0."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting mean is 0 or less, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": tval,
            "statistic": ({"name": "OLS slope t, day-clustered", "value": tval} if tval is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean drift-removed 5-bar return over in-regime grid cases with forecast > 0",
            "value": sup_mean,
            "passed": (sup_pass if sup_mean is not None else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
