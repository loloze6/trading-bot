import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"
    H = 2
    MIN_CASES = 30

    def _get_raw(df):
        """Raw value of the scaled_fall component (last_history_value), NaN where not recorded."""
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        if "debug_info.components" not in df.columns:
            return pd.Series(np.nan, index=df.index)
        out = []
        for v in df["debug_info.components"].values:
            val = np.nan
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
                        val = float(x) if x is not None else np.nan
                    except Exception:
                        val = np.nan
            out.append(val)
        return pd.Series(out, index=df.index, dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = _get_raw(df)
            # situation: a day's fall (raw scaled fall > 0); where the raw value is
            # not recorded, the fall is read from the closes inside the window
            price_fall = close < close.shift(1)
            situ = np.where(raw.notna(), raw > 0, price_fall.fillna(False))
            situ = pd.Series(situ, index=df.index).astype(bool)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    main_name = "t of slope of excess 2-bar return on forecast (in-regime grid bars)"
    threshold = "confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are down days (raw scaled fall > 0) with a positive (long) forecast, as the plan's situation and side require.",
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            idx = np.arange(0, n, H)
            idx = idx[idx + H < n]
            if len(idx) == 0:
                continue
            r = close[idx + H] / close[idx] - 1.0
            g = pd.DataFrame({
                "ret": r,
                "fc": pd.to_numeric(df["forecast"], errors="coerce").values[idx],
                "trend": df["regime_trend"].astype(str).str.lower().values[idx],
                "agit": df["regime_agitation"].astype(str).str.lower().values[idx],
                "day": pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").values[idx],
            })
            coin_grid.append(g)
        if not coin_grid:
            continue
        cg = pd.concat(coin_grid, ignore_index=True)
        cg = cg[np.isfinite(cg["ret"])]
        mean_ret = cg["ret"].mean()  # coin's mean 2-bar return over all its windows
        cg = cg.assign(excess=cg["ret"] - mean_ret, coin=coin)
        rows.append(cg)

    if rows:
        allg = pd.concat(rows, ignore_index=True)
    else:
        allg = pd.DataFrame(columns=["ret", "fc", "trend", "agit", "day", "excess", "coin"])

    reg = allg[(allg["trend"] == "falling") & (allg["agit"] == "agitated")]
    reg = reg[np.isfinite(reg["excess"].astype(float)) & np.isfinite(reg["fc"].astype(float))]

    pos = reg[reg["fc"] > 0]
    n_pos = int(len(pos))
    n_days_pos = int(pos["day"].nunique()) if n_pos else 0

    # supporting check: forecast-weighted mean excess over grid bars with forecast > 0
    wmean = None
    if n_pos > 0 and pos["fc"].sum() > 0:
        wmean = float((pos["excess"] * pos["fc"]).sum() / pos["fc"].sum())

    # slope and its day-clustered t
    slope = None
    tstat = None
    if len(reg) >= 3:
        x = reg["fc"].astype(float).values
        y = reg["excess"].astype(float).values
        xm = x - x.mean()
        sxx = float((xm ** 2).sum())
        if sxx > 0:
            b = float((xm * y).sum() / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            sc = pd.Series(xm * e).groupby(reg["day"].values).sum().values
            var = float((sc ** 2).sum()) / sxx ** 2
            if var > 0:
                slope = b
                tstat = float(b / np.sqrt(var))

    counts = {
        "grid cases with forecast > 0": n_pos,
        "days of those cases": n_days_pos,
        "in-regime grid bars": int(len(reg)),
    }
    sup_pass = None if wmean is None else bool(wmean > 0)

    if n_pos < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_pos} grid cases with forecast > 0, fewer than the plan's minimum of 30."
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast or residuals)."
    elif tstat >= 2 and wmean is not None and wmean > 0:
        status = "confirmed"
        decided = "The slope's t is >= 2 and the forecast-weighted mean excess return is > 0."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope's t is <= -2."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The slope's t is >= 2 but the forecast-weighted mean excess return is not positive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement),
                            "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": None if tstat is None else float(tstat),
            "statistic": None if tstat is None else {"name": "OLS slope t, day-clustered", "value": float(tstat)},
            "threshold": threshold,
        },
        "supporting_check": {"name": "forecast-weighted mean excess 2-bar return (forecast > 0)",
                             "value": wmean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": "The coin's mean 2-bar return is taken over all its grid bars in all windows (any regime), the regression uses every in-regime grid bar including forecast 0, and 'cases summed per day' is read as a day-clustered sandwich standard error (each day's x-deviation-times-residual products summed, no small-sample correction); the plan's minimum of 30 cases, when not met, gives 'not observable'.",
    }
