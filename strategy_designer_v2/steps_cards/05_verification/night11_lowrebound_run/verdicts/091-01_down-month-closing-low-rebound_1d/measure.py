import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    LH = "debug_info.components.low_prox.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            ret30 = close / close.shift(30) - 1.0
            regime_mr = (df["regime"].astype(str) == "mean_reversion")
            # Where the 30-day return can be computed inside the window, use it;
            # otherwise (first 30 bars) fall back to the recorded regime decision.
            neg = np.where(ret30.notna(), ret30 < 0, regime_mr)
            if LH in df.columns:
                lh = pd.to_numeric(df[LH], errors="coerce")
            else:
                lh = pd.Series(np.nan, index=df.index)
            prox_ok = lh.notna() & (lh > 0)
            situation = pd.Series(neg, index=df.index).astype(bool) & prox_ok
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with a negative "
                           "30-day return and a recorded positive low proximity, so the config does not do what "
                           "the plan's Fidelity says." if n_active > 0 else
                           "The record has no bar with a non-zero forecast, so the situation cannot be checked."),
            "reading": ("The 30-day return is recomputed from closes as close[t]/close[t-30]-1 inside each window, "
                        "with the recorded regime used on the first 30 bars of a window."),
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            n = len(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            lh = (pd.to_numeric(df[LH], errors="coerce").values if LH in df.columns
                  else np.full(n, np.nan))
            reg = df["regime"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                coin_rets.append(r)
                if reg[i] == "mean_reversion":
                    coin_rows.append({
                        "coin": coin, "ret": r, "fc": fc[i], "lh": lh[i],
                        "day": ts.iloc[i].normalize(),
                    })
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for rr in coin_rows:
            rr["excess"] = rr["ret"] - mu
            rows.append(rr)

    d = pd.DataFrame(rows, columns=["coin", "ret", "fc", "lh", "day", "excess"])
    d = d.dropna(subset=["fc", "excess"])
    n_cases = int(len(d))
    newlow_mask = d["lh"].notna() & np.isclose(d["lh"].astype(float), 1.0, atol=1e-9)
    other_mask = d["lh"].notna() & ~newlow_mask
    n_new = int(newlow_mask.sum())
    n_days = int(d["day"].nunique()) if n_cases else 0

    slope = None
    t = None
    if n_cases >= 3 and d["fc"].var() > 0:
        x = d["fc"].values.astype(float)
        y = d["excess"].values.astype(float)
        xm = x.mean()
        sxx = float(((x - xm) ** 2).sum())
        b = float(((x - xm) * (y - y.mean())).sum() / sxx)
        a = y.mean() - b * xm
        e = y - a - b * x
        s = pd.Series((x - xm) * e).groupby(d["day"].values).sum().values
        G = len(s)
        var_b = float((s ** 2).sum()) / sxx ** 2
        if G > 1:
            var_b *= G / (G - 1)
        slope = b
        t = float(b / np.sqrt(var_b)) if var_b > 0 else None

    diff = None
    if n_new > 0 and other_mask.sum() > 0:
        diff = float(d.loc[newlow_mask, "excess"].mean() - d.loc[other_mask, "excess"].mean())
    sup_pass = None if diff is None else bool(diff > 0)

    counts = {"in-regime grid cases": n_cases, "new-low cases": n_new, "days": n_days}
    reading = ("The 30-day return is recomputed from closes inside each window (recorded regime on a window's first "
               "30 bars); the coin's mean 5-day return is taken over all its non-overlapping grid cases of all "
               "windows; the slope's t is a day-clustered (cases of a day summed) OLS t with a G/(G-1) correction; "
               "new-low cases are those whose raw low_prox equals 1 within 1e-9; the plan's 'fewer cases' rule is "
               "reported as not observable.")

    main = {
        "name": "slope of excess 5-day return on forecast, in-regime grid cases",
        "value": slope,
        "statistic": None if t is None else {"name": "OLS slope t, cases of a day summed", "value": t},
        "threshold": "confirm: slope > 0 with t >= 2 and new-low difference > 0; reject: slope < 0 with t <= -2",
    }
    sup = {"name": "mean excess 5-day return, new-low minus other in-regime cases",
           "value": diff, "passed": sup_pass}

    if n_cases < 150 or n_new < 20:
        status = "not observable"
        decided = ("Fewer than 150 in-regime grid cases." if n_cases < 150
                   else "Fewer than 20 new-low cases among the in-regime grid cases.")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the new-low difference is above 0."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the new-low difference is not above 0."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
