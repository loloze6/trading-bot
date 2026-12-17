import numpy as np
import pandas as pd


def measure(bars):
    LHV = "debug_info.components.lag.last_history_value"
    HORIZON = 1
    MIN_DAYS = 300

    def to_day(ts):
        if pd.api.types.is_numeric_dtype(ts):
            t = pd.to_datetime(ts, unit="ms", utc=True)
        else:
            t = pd.to_datetime(ts, utc=True)
        return t.dt.floor("D")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = []
    coin_means = {}
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)

            # raw gap: the recorded component value where present, else recomputed from prices
            gap_re = np.log(close / close.shift(1)) - pd.to_numeric(df["market_return"], errors="coerce")
            if LHV in df.columns:
                gap = pd.to_numeric(df[LHV], errors="coerce")
                gap = gap.where(gap.notna(), gap_re)
            else:
                gap = gap_re

            active = fc != 0
            n_active += int(active.sum())
            agree = active & (gap < 0) & (fc > 0)
            n_agree += int(agree.sum())

            # next-bar return inside the window
            fwd = close.shift(-HORIZON) / close - 1.0
            all_rets.append(fwd.dropna().values)
            frames.append(pd.DataFrame({
                "coin": coin,
                "day": to_day(df["timestamp"]),
                "fc": fc.values,
                "fwd": fwd.values,
            }))
        if all_rets:
            r = np.concatenate(all_rets)
            coin_means[coin] = float(np.mean(r)) if len(r) else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "day-clustered OLS slope of next-day excess return (vs coin mean daily return) on forecast, forecast > 0"
    threshold = "confirm: t >= 2 with mean excess return > 0; reject: t <= -2; at least 300 distinct days with forecast > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the coin's one-day "
                           "log return minus the market's one-day log move is below 0, as the Fidelity's situation "
                           "and long side require." if n_active > 0 else
                           "The forecast is never non-zero, so the book never takes the plan's position."),
            "reading": "The gap is the recorded lag component's raw value, recomputed from close and market_return where missing.",
        }

    # ---------- 2. criterion ----------
    data = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=["coin", "day", "fc", "fwd"])
    data["mean"] = data["coin"].map(coin_means)
    data["y"] = data["fwd"] - data["mean"]
    cases = data[(data["fc"] > 0) & data["y"].notna() & data["fc"].notna()].copy()

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct days with forecast > 0": n_days, "cases (coin-bars with forecast > 0)": n_cases}

    reading = ("Every bar with forecast > 0 and a next close in the same window is a case (1-bar grid); the slope is "
               "pooled OLS of next-day return minus the coin's mean daily return over all its windows on the forecast, "
               "its t uses a day-clustered standard error (residual scores summed per day, G/(G-1) correction); the "
               "supporting mean is the plain mean over cases; too few days gives 'not observable'.")

    slope = None
    t_slope = None
    mean_ex = float(cases["y"].mean()) if n_cases else None

    if n_cases >= 3:
        x = cases["fc"].values.astype(float)
        y = cases["y"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            slope = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - slope * x.mean()
            e = y - a - slope * x
            sc = pd.Series(xc * e).groupby(cases["day"].values).sum().values
            G = len(sc)
            if G > 1:
                var_b = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / sxx ** 2
                if var_b > 0:
                    t_slope = float(slope / np.sqrt(var_b))

    sup_pass = (mean_ex > 0) if mean_ex is not None else None
    main = {"name": main_name, "value": slope,
            "statistic": {"name": "slope t (day-clustered)", "value": t_slope} if t_slope is not None else None,
            "threshold": threshold}
    sup = {"name": "mean next-day return in excess of coin mean daily return, forecast > 0",
           "value": mean_ex, "passed": sup_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days with forecast > 0, below the plan's minimum of 300."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return is above 0 (confirm rule)."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
