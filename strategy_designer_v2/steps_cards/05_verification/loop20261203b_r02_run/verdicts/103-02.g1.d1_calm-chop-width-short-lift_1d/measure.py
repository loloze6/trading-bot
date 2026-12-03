import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    RAW = "debug_info.components.range_excess.last_history_value"

    # ---------- 1. Situation check (does the test match its plan?) ----------
    # Situation: the day's range is wider than its 20-day mean range (raw expansion > 0), any close direction.
    # Side: long (outcome "rises").
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # fallback where the component is not recorded: recompute from prices, inside the window
            rng = pd.to_numeric(d["high"], errors="coerce") - pd.to_numeric(d["low"], errors="coerce")
            raw_re = rng / rng.rolling(20, min_periods=20).mean() - 1.0
            raw = raw.where(raw.notna(), raw_re)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            ok = active & (raw > 0) & (fc > 0)
            n_agree += int(ok.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "forecast-weighted mean 2-bar excess return of in-regime positive-forecast grid cells"
    main_thr = "t >= 2 confirms (with supporting check > 0); t <= -2 rejects; otherwise inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"positive-forecast grid cells in the regime": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a day wider than "
                           "its 20-day mean range (raw range excess > 0), as the plan's situation requires."),
            "reading": "none",
        }

    # ---------- 2. Grid cells ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            tr = d["regime_trend"].astype(str).values
            ag = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append({
                    "coin": coin,
                    "ret": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "day": ts.iloc[i].strftime("%Y-%m-%d"),
                    "inreg": (tr[i] == "choppy") and (ag[i] == "calm"),
                })
    cells = pd.DataFrame(rows, columns=["coin", "ret", "fc", "day", "inreg"])

    if len(cells) > 0:
        coin_mean = cells.groupby("coin")["ret"].mean()
        cells["exc"] = cells["ret"] - cells["coin"].map(coin_mean)
    else:
        cells["exc"] = []

    reg = cells[cells["inreg"] & cells["fc"].notna()]
    pos = reg[reg["fc"] > 0]
    zero = reg[reg["fc"] == 0]

    n_pos = int(len(pos))
    n_days = int(pos["day"].nunique()) if n_pos else 0
    counts = {"positive-forecast grid cells in the regime": n_pos,
              "distinct days of those cells": n_days}

    # ---------- main measure ----------
    value = None
    tstat = None
    if n_pos > 0:
        f = pos["fc"].values.astype(float)
        x = pos["exc"].values.astype(float)
        sf = f.sum()
        value = float((f * x).sum() / sf)
        dev = pd.Series(f * (x - value)).groupby(pos["day"].values).sum().values
        D = len(dev)
        if D >= 2:
            var = (dev ** 2).sum() / sf ** 2 * D / (D - 1)
            if var > 0:
                tstat = float(value / np.sqrt(var))

    # ---------- supporting check ----------
    sup_val = None
    sup_pass = None
    if n_pos > 0 and len(zero) > 0:
        k = int(np.ceil(n_pos / 3.0))
        top = pos.sort_values("fc", ascending=False, kind="mergesort").iloc[:k]
        sup_val = float(top["exc"].mean() - zero["exc"].mean())
        sup_pass = bool(sup_val > 0)
    elif n_pos > 0:
        sup_pass = False

    reading = ("Active bars are those with forecast != 0 and the situation is a recorded raw range excess > 0 "
               "(recomputed from high-low over a 20-bar mean including the bar only where not recorded); grid cells "
               "start at positions 0,2,4,... of each window and need a close 2 bars later in the same window; the "
               "coin's mean 2-bar return is over all its grid cells in all windows; the t of the forecast-weighted "
               "mean sums the weighted deviations f*(x-mean) per UTC day of the cell's bar (clustered SE with D/(D-1)); "
               "the top third is the ceil(n/3) in-regime positive-forecast cells with the largest forecast, compared "
               "with the in-regime cells whose forecast is exactly 0; a missing minimum count gives 'not observable'.")

    stat = {"name": "t of the forecast-weighted mean, cases of one day taken together", "value": tstat} \
        if tstat is not None else None

    if n_pos < 30 or n_days < 20:
        status = "not observable"
        decided = (f"The plan's minimum of 30 positive-forecast in-regime grid cells on at least 20 distinct days "
                   f"is not reached ({n_pos} cells on {n_days} days).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main measure's t is 2 or more and the top-third minus zero-forecast difference is above 0."
    elif tstat <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The main measure's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {"name": main_name, "value": value, "statistic": stat, "threshold": main_thr},
        "supporting_check": {"name": "top-third positive-forecast minus zero-forecast mean excess return (in regime)",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
