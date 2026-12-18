import numpy as np
import pandas as pd


def measure(bars):
    COMP = "lag_vs_market"
    RAW = f"debug_info.components.{COMP}.last_history_value"
    POST = f"debug_info.components.{COMP}.post_pipeline_value"
    H = 7
    PERIOD = 30

    def _num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        return np.full(len(df), np.nan)

    # ---------- 1. Situation check ----------
    # Plan situation: the coin's 30-day return is below the other coins' average (raw component < 0); expected side long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = _num(df, "forecast")
            raw = _num(df, RAW)
            # Recompute the raw value from prices where it is missing:
            # the coin's 30-bar log move minus the mean 30-bar log move of all run coins.
            if np.isnan(raw).any():
                close = _num(df, "close")
                lr_self = np.log(close) - np.log(pd.Series(close).shift(PERIOD).to_numpy())
                moves = [lr_self]
                k = 1
                while f"other_close_{k}" in df.columns:
                    oc = _num(df, f"other_close_{k}")
                    moves.append(np.log(oc) - np.log(pd.Series(oc).shift(PERIOD).to_numpy()))
                    k += 1
                with np.errstate(all="ignore"):
                    mkt = np.nanmean(np.vstack(moves), axis=0)
                rec = lr_self - mkt
                raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            situ = np.isfinite(raw) & (raw < 0)
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean of (forecast/10) x (7-day return minus the coin's mean 7-day return) on the 7-bar grid"
    threshold = "confirm: above 0 with day-grouped t >= 2 and the check passing; reject: below 0 with day-grouped t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases with forecast > 0": None, "distinct days of those cases": None},
            "decided_by": ("fewer than 90 % of the bars with a non-zero forecast are long bars where the coin's 30-day "
                           "move lags the market's (raw component below 0)" if n_active > 0
                           else "the record has no bar with a non-zero forecast"),
            "reading": "none",
        }

    # ---------- 2. Grid cases ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = _num(df, "close")
            post = _num(df, POST)
            fc = _num(df, "forecast")
            post = np.where(np.isnan(post), fc, post)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                rows.append((coin, ts.iloc[i].normalize(), float(post[i]), c1 / c0 - 1.0))

    g = pd.DataFrame(rows, columns=["coin", "day", "f", "r"])
    if len(g):
        g["coin_mean"] = g.groupby("coin")["r"].transform("mean")
        g["ex"] = g["r"] - g["coin_mean"]
        g = g[np.isfinite(g["f"]) & np.isfinite(g["ex"])]

    pos = g[g["f"] > 0] if len(g) else g
    n_pos = int(len(pos))
    n_days = int(pos["day"].nunique()) if n_pos else 0
    counts = {"grid cases with forecast > 0": n_pos, "distinct days of those cases": n_days}

    # Main measure
    value, tval = None, None
    if len(g) > 1:
        x = (g["f"] / 10.0) * g["ex"]
        value = float(x.mean())
        dev = (x - value).groupby(g["day"]).sum()
        D = len(dev)
        if D > 1:
            se = np.sqrt(D / (D - 1) * float((dev ** 2).sum())) / len(x)
            tval = float(value / se) if se > 0 else None

    # Supporting check
    sup_val, sup_pass = None, None
    if n_pos >= 3:
        s = pos.sort_values("f", kind="mergesort")
        k = n_pos // 3
        sup_val = float(s["ex"].iloc[-k:].mean() - s["ex"].iloc[:k].mean())
        sup_pass = bool(sup_val > 0)

    reading = ("The mean is taken over all grid bars (forecast 0 contributing 0), the coin's mean 7-day return is the "
               "mean of its grid returns over all windows, the day-grouped t sums deviations per UTC day, and the thirds "
               "are the lowest and highest n//3 grid cases with forecast > 0 ranked by forecast.")

    result = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": value,
                         "statistic": ({"name": "day-grouped t", "value": tval} if tval is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "top-third minus bottom-third mean 7-day excess return (forecast > 0)",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_pos < 200 or n_days < 100:
        result["status"] = "not observable"
        result["decided_by"] = (f"minimum counts not reached: {n_pos} grid cases with forecast > 0 (need 200) on "
                                f"{n_days} distinct days (need 100).")
        return result

    if value is None or tval is None:
        result["status"] = "inconclusive"
        result["decided_by"] = "the day-grouped t could not be computed, so neither the confirm nor the reject rule is met."
        return result

    if value > 0 and tval >= 2:
        if sup_pass:
            result["status"] = "confirmed"
            result["decided_by"] = "the main measure is above 0 with a day-grouped t of 2 or more and the supporting check passes."
        else:
            result["status"] = "inconclusive"
            result["decided_by"] = "the main measure meets the confirm rule but the supporting check fails, which the plan calls inconclusive."
    elif value < 0 and tval <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "the main measure is below 0 with a day-grouped t of -2 or less."
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "the day-grouped t lies between -2 and 2, which the plan calls inconclusive."
    return result
