import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.range_multiple.last_history_value"

    def raw_from_prices(df):
        rng = (df["high"].astype(float) - df["low"].astype(float))
        mean20 = rng.rolling(20, min_periods=20).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            v = rng / mean20 - 1.0
        v[(mean20 == 0) | mean20.isna()] = np.nan
        return v

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rec = raw_from_prices(df)
            raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope t of in-regime excess 3-bar return on forecast (non-overlapping grid)"
    thr = "confirm if t >= 2 and the wide-down-day check passes; reject if t <= -2; else inconclusive"
    check_name = "mean excess 3-bar return of grid cases with forecast > 0 and close below prior close (> 0)"
    reading = ("Situation read as raw range multiple > 0 (day wider than its 20-day mean range) on the long side, raw value recomputed "
               "from prices where not recorded; the coin's mean 3-bar return is the mean over every non-overlapping grid return of all "
               "its windows; the grid's first bar of a window has no prior close and is left out of the down-day check; all coins in "
               "the record are used; the plan's minimum counts lead to 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long on a day wider than its 20-day mean range "
                           "(raw range multiple > 0), so the forecast does not do what the plan's Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                prior = close[i - 1] if i >= 1 else np.nan
                down = bool(np.isfinite(prior) and np.isfinite(c0) and c0 < prior)
                has_prior = bool(np.isfinite(prior))
                coin_rows.append({
                    "coin": coin, "ret": r, "fc": fc[i],
                    "inreg": (rt[i] == "rising") and (ra[i] == "agitated"),
                    "down": down, "has_prior": has_prior,
                })
        if coin_rows:
            cmean = float(np.mean([x["ret"] for x in coin_rows]))
            for x in coin_rows:
                x["excess"] = x["ret"] - cmean
            rows.extend(coin_rows)

    d = pd.DataFrame(rows)
    if len(d) == 0:
        d = pd.DataFrame(columns=["coin", "ret", "fc", "inreg", "down", "has_prior", "excess"])
    reg = d[(d["inreg"] == True) & d["fc"].notna() & d["excess"].notna()].copy()
    reg["fc"] = reg["fc"].astype(float)
    n_reg = int(len(reg))
    n_pos = int((reg["fc"] > 0).sum())

    slope = None
    t = None
    if n_reg >= 3 and reg["fc"].nunique() > 1:
        lr = stats.linregress(reg["fc"].values, reg["excess"].values.astype(float))
        slope = float(lr.slope)
        if lr.stderr is not None and lr.stderr > 0:
            t = float(lr.slope / lr.stderr)

    wd = reg[(reg["fc"] > 0) & (reg["has_prior"] == True) & (reg["down"] == True)]
    n_wd = int(len(wd))
    wd_mean = float(wd["excess"].mean()) if n_wd > 0 else None
    check_pass = (wd_mean > 0) if wd_mean is not None else False

    counts = {
        "in-regime grid cases": n_reg,
        "in-regime grid cases with forecast > 0": n_pos,
        "wide down day cases": n_wd,
    }

    if n_reg < 100 or n_pos < 30:
        status = "not observable"
        decided = ("Minimum count not reached: fewer than 100 in-regime grid cases (%d) or fewer than 30 with forecast > 0 (%d)."
                   % (n_reg, n_pos))
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so it meets neither the confirm nor the reject rule."
    elif t >= 2 and check_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the wide down days' mean excess 3-bar return is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the wide down days' mean excess return is not above 0 (an up-day effect, not a range effect)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": check_name, "value": wd_mean,
                             "passed": (bool(check_pass) if wd_mean is not None else False)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
