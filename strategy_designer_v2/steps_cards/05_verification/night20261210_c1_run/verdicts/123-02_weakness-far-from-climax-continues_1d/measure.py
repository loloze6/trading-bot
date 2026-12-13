import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    FALL = 20
    RAW = "debug_info.components.fall_climax_age.last_history_value"

    # ---------- 1. Situation check ----------
    # Plan situation: the coin fell over 20 days. Expected side: short (outcome = a further fall).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(len(df), np.nan))
            n = len(df)
            # 20-day return from prices, inside the window only
            r20 = np.full(n, np.nan)
            if n > FALL:
                r20[FALL:] = close[FALL:] / close[:-FALL] - 1.0
            for i in range(n):
                if fc[i] == 0:
                    continue
                n_active += 1
                price_ok = np.isfinite(r20[i])
                raw_ok = np.isfinite(raw[i])
                if raw_ok and price_ok:
                    sit = (raw[i] > 0) and (r20[i] < 0)
                elif raw_ok:
                    sit = raw[i] > 0
                elif price_ok:
                    sit = r20[i] < 0
                else:
                    sit = False
                if sit and fc[i] < 0:
                    n_agree += 1

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "|forecast|-weighted mean short excess 10-bar gain (minus coin's mean 10-bar return, sign flipped)"
    thr = "confirm t >= 2 with supporting difference > 0; reject t <= -2; t by day-summed cases"
    reading_base = ("Situation = 20-day fall (raw component > 0, and 20-bar price return < 0 where computable inside the "
                    "window) on short side; 'independent grid cases' read as the number of grid cases with forecast < 0 "
                    "and a full 10-bar return inside the window; windows counted as distinct window labels with cases; "
                    "supporting halves are plain means of cases strictly above/below the median |forecast|, cases at the "
                    "median left out; coin mean 10-bar return from all its grid bars over all windows.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": (f"Only {agreement:.1%} of active bars are short bars of a 20-day fall, below the 90 % needed: "
                           "the config's forecast does not follow the plan's situation and side."),
            "reading": reading_base,
        }

    # ---------- 2. Criterion ----------
    # coin mean 10-bar return over all windows (grid samples)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(close)
            for i in range(0, n - H, H):
                r = close[i + H] / close[i] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []
    for coin, wins in bars.items():
        mu = coin_mean.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n - H, H):
                if not np.isfinite(fc[i]) or fc[i] >= 0:
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r) or pd.isna(ts.iloc[i]):
                    continue
                cases.append({
                    "coin": coin, "window": str(w), "day": ts.iloc[i].normalize(),
                    "x": -(r - mu), "w": abs(float(fc[i])),
                })

    n_cases = len(cases)
    n_windows = len(set(c["window"] for c in cases))
    n_days = len(set(c["day"] for c in cases))
    counts = {"independent grid cases": int(n_cases), "windows with cases": int(n_windows),
              "days with cases": int(n_days)}

    value = None
    t = None
    if n_cases > 0:
        cdf = pd.DataFrame(cases)
        W = cdf["w"].sum()
        if W > 0:
            value = float((cdf["w"] * cdf["x"]).sum() / W)
            dev = cdf["w"] * (cdf["x"] - value)
            per_day = dev.groupby(cdf["day"]).sum().values
            D = len(per_day)
            if D > 1:
                var = (per_day ** 2).sum() * D / (D - 1) / (W ** 2)
                se = np.sqrt(var)
                if se > 0:
                    t = float(value / se)

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        cdf = pd.DataFrame(cases)
        med = cdf["w"].median()
        hi = cdf.loc[cdf["w"] > med, "x"]
        lo = cdf.loc[cdf["w"] < med, "x"]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {"name": main_name, "value": value,
            "statistic": ({"name": "t of weighted mean, cases summed per day", "value": t} if t is not None else None),
            "threshold": thr}
    sup = {"name": "mean short excess gain, |forecast| above median minus below", "value": sup_val, "passed": sup_pass}

    if n_cases < 30:
        status = "not observable"
        decided = f"Fewer than 30 independent grid cases ({n_cases})."
    elif n_windows < 5:
        status = "not observable"
        decided = f"Cases from fewer than 5 windows ({n_windows})."
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed (no spread across days), so neither confirm nor reject is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Weighted mean short excess gain has t >= 2 and the stronger half beats the weaker half."
    elif t <= -2:
        status = "rejected"
        decided = "Weighted mean short excess gain has t <= -2: coins further from a climax rose more than their drift."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the stronger half is not above the weaker half."
    else:
        status = "inconclusive"
        decided = "t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
