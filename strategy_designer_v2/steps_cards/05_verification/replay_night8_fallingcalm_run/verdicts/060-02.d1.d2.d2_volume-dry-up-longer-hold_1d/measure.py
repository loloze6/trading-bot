import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    RAW = "debug_info.components.vol_growth.last_history_value"
    REG_THR = -10.0  # ret20 in percent, as the regime detector's PriceEvolutionComponent

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(len(df), np.nan))
            regime = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                n_active += 1
                # situation: 20-day return below -10 %
                if i >= H and close[i - H] > 0:
                    ret20 = (close[i] / close[i - H] - 1.0) * 100.0
                    in_sit = ret20 < REG_THR
                else:
                    # 20 bars back lie in the unrecorded warm-up: use the detector's decision on ret20
                    in_sit = regime[i] == "mean_reversion"
                # side: long on volume growth (raw log ratio > 0), short on dry-up (< 0)
                r = raw[i]
                if np.isnan(r) or r == 0:
                    side_ok = False
                else:
                    side_ok = np.sign(fc[i]) == np.sign(r)
                if in_sit and side_ok:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean of forecast/10 x (20-bar forward return minus coin's mean 20-bar return) on grid cases"
    threshold = "mean > 0 with t >= 2 (confirm) or mean < 0 with t <= -2 (reject), from at least 30 cases"
    reading = ("Situation is ret20 = close[t]/close[t-20]-1 < -10% within the window (falling back to the detector's "
               "'mean_reversion' slot where the 20 bars back are in the unrecorded warm-up) and the expected side is "
               "the sign of the raw volume log ratio; grid cases are positions 0,20,40,... of each window with a "
               "non-zero forecast and a forward close inside the window; the coin's mean 20-bar return is the mean "
               "over the same grid of all its windows; t is the mean over its day-clustered standard error "
               "(deviations summed per day, with a D/(D-1) correction); fewer than 30 cases is 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "grid cases with a non-zero forecast": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are bars where the 20-day return "
                           "is below -10 % with the forecast's sign equal to the sign of the volume log ratio "
                           "(long on growth, short on dry-up)."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # coin mean 20-bar return over all windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = df["close"].astype(float).values
            for i in range(0, len(close) - H, H):
                if close[i] > 0 and np.isfinite(close[i]) and np.isfinite(close[i + H]):
                    rets.append(close[i + H] / close[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    vals = []
    days = []
    for coin, wins in bars.items():
        cm = coin_mean.get(coin, np.nan)
        if not np.isfinite(cm):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    continue
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                if not (close[i] > 0 and np.isfinite(close[i + H])):
                    continue
                fwd = close[i + H] / close[i] - 1.0
                vals.append(f / 10.0 * (fwd - cm))
                days.append(ts.iloc[i].floor("D"))

    n = len(vals)
    vals_arr = np.array(vals, dtype=float)
    mean = float(vals_arr.mean()) if n > 0 else None
    t = None
    n_days = 0
    if n > 0:
        s = pd.Series(vals_arr - mean).groupby(pd.Series(days)).sum()
        n_days = int(len(s))
        if n_days > 1:
            var = (n_days / (n_days - 1.0)) * float((s.values ** 2).sum()) / (n ** 2)
            se = np.sqrt(var)
            t = float(mean / se) if se > 0 else None

    counts = {"grid cases with a non-zero forecast": int(n), "days of the cases": int(n_days),
              "active bars": int(n_active)}
    stat = {"name": "t of the mean, cases of one day pooled", "value": t} if t is not None else None

    if n < 30:
        status = "not observable"
        decided = f"Only {n} grid cases with a non-zero forecast, fewer than the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed (no spread across days), so neither confirm nor reject is met."
    elif mean > 0 and t >= 2:
        status = "confirmed"
        decided = "Confirm: the mean is above 0 with t >= 2, from at least 30 cases."
    elif mean < 0 and t <= -2:
        status = "rejected"
        decided = "Reject: the mean is below 0 with t <= -2, from at least 30 cases."
    else:
        status = "inconclusive"
        decided = "Inconclusive: t lies between -2 and 2 (or the sign of the mean disagrees with t's threshold), from at least 30 cases."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean, "statistic": stat, "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
