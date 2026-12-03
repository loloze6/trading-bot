import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    COL_RAW = "debug_info.components.range_widening.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float)
            rng = (d["high"].astype(float) - d["low"].astype(float)).abs()
            ret20 = close / close.shift(20) - 1.0
            recomputed = rng.rolling(3, min_periods=3).mean() / rng.rolling(20, min_periods=20).mean() - 1.0
            if COL_RAW in d.columns:
                raw = pd.to_numeric(d[COL_RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            checkable = active & ret20.notna() & raw.notna()
            situ = (ret20 > 0) & (raw > 0) & (fc > 0)
            n_active += int(checkable.sum())
            n_agree += int((checkable & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Situation = 20-day close return > 0 and raw 3/20 mean-range ratio minus 1 > 0 (standardise only scales, so sign is kept), "
               "on the long side; bars whose 20-day return cannot be computed inside the window are left out of the check; "
               "regime sample = grid bars whose detector column `regime` is 'trending'; coin mean 3-day return = mean over all grid bars of all its windows; "
               "OLS with intercept, pooled over coins; the plan's minimum counts are reported as 'not observable' per the workflow.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("Fewer than 90% of active bars have a positive 20-day return and a widening range "
                           "(ratio above 1) with a long forecast, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H])) or close[i] == 0:
                    continue
                r = close[i + H] / close[i] - 1.0
                f = pd.to_numeric(pd.Series([d["forecast"].iloc[i]]), errors="coerce").iloc[0]
                reg = d["regime"].iloc[i] if "regime" in d.columns else None
                coin_rows.append((coin, r, f, reg))
        if not coin_rows:
            continue
        mean_r = float(np.mean([x[1] for x in coin_rows]))
        for coin_, r, f, reg in coin_rows:
            rows.append({"coin": coin_, "ex": r - mean_r, "f": f, "regime": reg})

    tab = pd.DataFrame(rows, columns=["coin", "ex", "f", "regime"])
    samp = tab[(tab["regime"] == "trending")].dropna(subset=["ex", "f"])
    n_reg = int(len(samp))
    pos = samp[samp["f"] > 0]
    n_pos = int(len(pos))

    slope = None
    t = None
    if n_reg >= 3 and samp["f"].std(ddof=1) > 0:
        res = stats.linregress(samp["f"].values.astype(float), samp["ex"].values.astype(float))
        slope = float(res.slope)
        t = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    wmean = None
    check_pass = None
    if n_pos > 0 and pos["f"].sum() > 0:
        wmean = float((pos["ex"] * pos["f"]).sum() / pos["f"].sum())
        check_pass = bool(wmean > 0)

    counts = {"grid bars in the regime": n_reg, "grid bars in the regime with forecast > 0": n_pos}

    if n_reg < 100 or n_pos < 30:
        status = "not observable"
        decided_by = (f"Minimum counts not reached: {n_reg} grid bars in the regime (need 100) and "
                      f"{n_pos} with forecast > 0 (need 30).")
    elif t is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed (no variation in the forecast), so neither confirm nor reject applies."
    elif t >= 2 and check_pass:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the forecast-weighted mean excess 3-day return is above 0."
    elif t <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": "slope of excess 3-day forward return on forecast, regime grid bars pooled",
            "value": slope,
            "statistic": None if t is None else {"name": "OLS slope t", "value": t},
            "threshold": "confirm if t >= 2 (with check), reject if t <= -2",
        },
        "supporting_check": {
            "name": "forecast-weighted mean excess 3-day return on grid bars with forecast > 0",
            "value": wmean,
            "passed": check_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
