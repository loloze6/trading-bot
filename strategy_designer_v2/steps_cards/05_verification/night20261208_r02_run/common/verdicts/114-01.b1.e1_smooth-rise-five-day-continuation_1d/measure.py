import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.smooth_rise.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
            close = pd.to_numeric(d["close"], errors="coerce")
            ret28 = close / close.shift(28) - 1.0  # fallback where raw is missing (inside the window only)
            active = fc.notna() & (fc != 0)
            # situation: the coin has risen over 28 days (raw = return x efficiency ratio > 0)
            sit = pd.Series(False, index=d.index)
            has_raw = raw.notna()
            sit[has_raw] = raw[has_raw] > 0
            fb = (~has_raw) & ret28.notna()
            sit[fb] = ret28[fb] > 0
            agree = active & sit & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    sit_check = {"agreement": agreement, "passed": passed}

    main_name = "pooled slope of next-5-bar return (minus coin mean 5-bar return) on forecast"
    threshold = "slope t >= 2 (with supporting check) confirms; t <= -2 rejects; otherwise inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": sit_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the coin rose over "
                           "28 days (positive return x efficiency ratio), as the plan's situation requires."
                           if n_active > 0 else "The forecast is never non-zero, so the situation is never traded."),
            "reading": "The situation is read from the raw component value being positive (fallback: 28-day close return inside the window), expected side long.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_rows.append({"coin": coin, "ret": c1 / c0 - 1.0, "fc": fc[i],
                                  "day": ts.iloc[i].strftime("%Y-%m-%d")})
        if coin_rows:
            cdf = pd.DataFrame(coin_rows)
            cdf["y"] = cdf["ret"] - cdf["ret"].mean()  # coin's mean 5-bar return over all its windows
            rows.append(cdf)

    if rows:
        data = pd.concat(rows, ignore_index=True)
    else:
        data = pd.DataFrame(columns=["coin", "ret", "fc", "day", "y"])
    data = data.dropna(subset=["fc", "y"])

    pos = data[data["fc"] > 0]
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique()) if n_pos else 0
    counts = {"grid cases with forecast > 0": n_pos,
              "distinct days of grid cases with forecast > 0": n_pos_days,
              "grid cases (all)": int(len(data)),
              "distinct days (all grid cases)": int(data["day"].nunique()) if len(data) else 0}

    # slope and day-clustered t
    slope = None
    tval = None
    if len(data) >= 3:
        x = data["fc"].values.astype(float)
        y = data["y"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * y) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            sc = pd.Series(xc * e).groupby(data["day"].values).sum().values
            G = len(sc)
            var_b = float(np.sum(sc ** 2) / sxx ** 2)
            if G > 1:
                var_b *= G / (G - 1)
            slope = b
            tval = float(b / np.sqrt(var_b)) if var_b > 0 else None

    sup_val = float(pos["y"].mean()) if n_pos else None
    sup_pass = bool(sup_val > 0) if sup_val is not None else None

    reading = ("Grid = rows 0,5,10,... of each window with a full 5-bar return inside it; the coin mean is the mean of its "
               "grid 5-bar returns over all its windows; the slope comes from OLS with an intercept on all grid cases "
               "(forecast 0 included), with its t from day-clustered standard errors (G/(G-1) correction); "
               "the plan's minimum counts, if not met, give 'not observable'.")

    base = {
        "situation_check": sit_check,
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "slope t, cases of one day clustered", "value": tval}
                                       if tval is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean demeaned next-5-bar return on grid cases with forecast > 0 is above 0",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_pos < 300 or n_pos_days < 150:
        base["status"] = "not observable"
        base["decided_by"] = (f"The minimum of 300 grid cases with forecast > 0 on at least 150 distinct days is not reached "
                              f"({n_pos} cases on {n_pos_days} days).")
        return base

    if tval is None:
        base["status"] = "inconclusive"
        base["decided_by"] = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
        return base

    if tval >= 2:
        if sup_pass:
            base["status"] = "confirmed"
            base["decided_by"] = "The slope's t is 2 or more and the supporting check passes."
        else:
            base["status"] = "inconclusive"
            base["decided_by"] = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    elif tval <= -2:
        base["status"] = "rejected"
        base["decided_by"] = "The slope's t is -2 or less."
    else:
        base["status"] = "inconclusive"
        base["decided_by"] = "The slope's t lies between -2 and 2."
    return base
