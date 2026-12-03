import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "fall_x_excess_range"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_values(df):
        if FLAT_COL in df.columns:
            return pd.to_numeric(df[FLAT_COL], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].tolist()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        out[i] = np.nan
        return out

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    coin_frames = {}
    for coin, wins in bars.items():
        frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            high = pd.to_numeric(df["high"], errors="coerce").to_numpy(dtype=float)
            low = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            prev = np.r_[np.nan, close[:-1]]
            fall_pct = (prev - close) / prev * 100.0
            range_pct = (high - low) / prev * 100.0
            # price-based situation: a down day whose range exceeds the closing loss
            price_sit = (fall_pct > 0) & (range_pct > fall_pct)
            has_prev = ~np.isnan(prev)
            has_raw = ~np.isnan(raw)
            sit = np.zeros(len(df), dtype=bool)
            # raw value available: product > 0, and a down day when the prior close is in the window
            sit_raw = (raw > 0) & (~has_prev | (close < prev))
            sit[has_raw] = sit_raw[has_raw]
            sit[~has_raw] = price_sit[~has_raw] & has_prev[~has_raw]
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())

            nxt = np.r_[close[1:], np.nan]
            ret1 = nxt / close - 1.0
            ts = pd.to_datetime(df["timestamp"], utc=True)
            frames.append(pd.DataFrame({
                "coin": coin,
                "window": w,
                "ts": ts.values,
                "day": ts.dt.floor("D").values,
                "forecast": fc,
                "ret": ret1,
                "trend": df["regime_trend"].astype(str).values,
                "agit": df["regime_agitation"].astype(str).values,
            }))
        if frames:
            coin_frames[coin] = pd.concat(frames, ignore_index=True)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "forecast-weighted mean next-day excess return (vs coin's mean daily return), in-regime bars with forecast > 0"
    threshold = "confirm: > 0 with t >= 2 and check passing; reject: < 0 with t <= -2"
    reading = ("Situation = recorded raw product > 0 on a down day (price-based fall with range beyond the loss where no raw value); "
               "coin mean = mean of all 1-bar returns over all its windows; t = forecast-weighted mean over its "
               "day-clustered standard error (per day sum of forecast x (excess - mean), ratio-estimator SE); "
               "check = unweighted mean of the top floor(n/2) cases by forecast minus the bottom floor(n/2); "
               "fewer than 30 days with a case is treated as a minimum count, hence 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of bars with a non-zero forecast are long bars on a down day whose range exceeds "
                           "its closing loss, below the 90%% the plan's situation requires." % (100 * agreement)),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    cases = []
    for coin, cf in coin_frames.items():
        mu = cf["ret"].dropna().mean()
        sel = cf[(cf["trend"] == "falling") & (cf["agit"] == "agitated") &
                 (cf["forecast"] > 0) & cf["ret"].notna()].copy()
        if len(sel) == 0 or not np.isfinite(mu):
            continue
        sel["ex"] = sel["ret"] - mu
        cases.append(sel)
    if cases:
        C = pd.concat(cases, ignore_index=True).sort_values(["ts", "coin"], kind="mergesort").reset_index(drop=True)
    else:
        C = pd.DataFrame(columns=["coin", "ts", "day", "forecast", "ex"])

    n_cases = int(len(C))
    n_days = int(C["day"].nunique()) if n_cases else 0
    counts = {"days with forecast > 0 (in regime)": n_days, "cases": n_cases}

    m = None
    t = None
    if n_cases > 0:
        f = C["forecast"].to_numpy(float)
        x = C["ex"].to_numpy(float)
        W = f.sum()
        m = float((f * x).sum() / W)
        C["_e"] = f * (x - m)
        e_day = C.groupby("day")["_e"].sum().to_numpy(float)
        G = len(e_day)
        if G > 1:
            se = np.sqrt(G / (G - 1.0) * np.sum(e_day ** 2)) / W
            t = float(m / se) if se > 0 else None

    diff = None
    chk = None
    if n_cases >= 2:
        order = C.sort_values("forecast", kind="mergesort")
        h = n_cases // 2
        bottom = order["ex"].iloc[:h]
        top = order["ex"].iloc[n_cases - h:]
        diff = float(top.mean() - bottom.mean())
        chk = bool(diff > 0)

    main = {"name": main_name, "value": m,
            "statistic": ({"name": "t of the weighted mean, cases summed per day", "value": t} if t is not None else None),
            "threshold": threshold}
    support = {"name": "top half minus bottom half by forecast, mean next-day excess return",
               "value": diff, "passed": chk}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 days with forecast > 0 in the falling agitated regime (%d), the plan's minimum." % n_days
    elif m is None or t is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif m > 0 and t >= 2 and chk:
        status = "confirmed"
        decided = "The forecast-weighted mean excess return is > 0 with t >= 2 and the top half beats the bottom half."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return is < 0 with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails (or the mean is not > 0), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
