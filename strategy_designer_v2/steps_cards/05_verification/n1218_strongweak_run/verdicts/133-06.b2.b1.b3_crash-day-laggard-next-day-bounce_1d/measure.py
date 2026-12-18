import numpy as np
import pandas as pd


def measure(bars):
    FC = "forecast"
    MKT_RAW = "debug_info.components.market_fall.last_history_value"
    LAG_RAW = "debug_info.components.coin_lag.last_history_value"

    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            # one-day log moves inside the window: the coin and the other coins
            moves = [np.log(close / close.shift(1))]
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in d.columns:
                    oc = pd.to_numeric(d[col], errors="coerce")
                    moves.append(np.log(oc / oc.shift(1)))
            M = pd.concat(moves, axis=1)
            mkt_px = M.mean(axis=1, skipna=True)
            lag_px = moves[0] - mkt_px
            mkt = pd.to_numeric(d[MKT_RAW], errors="coerce") if MKT_RAW in d.columns else pd.Series(np.nan, index=d.index)
            lag = pd.to_numeric(d[LAG_RAW], errors="coerce") if LAG_RAW in d.columns else pd.Series(np.nan, index=d.index)
            mkt = mkt.where(mkt.notna(), mkt_px)
            lag = lag.where(lag.notna(), lag_px)
            fwd = close.shift(-1) / close - 1.0
            coin_rets.append(fwd.dropna())
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "timestamp": pd.to_datetime(d["timestamp"], utc=True),
                "forecast": pd.to_numeric(d[FC], errors="coerce").fillna(0.0),
                "regime": d["regime"].astype(str) if "regime" in d.columns else "",
                "mkt": mkt,
                "lag": lag,
                "fwd": fwd,
            })
            frames.append(out)
        if not frames:
            continue
        cdf = pd.concat(frames, ignore_index=True)
        allr = pd.concat(coin_rets) if coin_rets else pd.Series(dtype=float)
        cdf["coin_mean"] = float(allr.mean()) if len(allr) else np.nan
        rows.append(cdf)

    if not rows:
        return {"status": "not observable", "situation_check": {"agreement": None, "passed": False},
                "main_measure": None, "supporting_check": None, "counts": {"distinct days among forecast >= 10 cases": 0},
                "decided_by": "No bars in the record.", "reading": "none"}

    A = pd.concat(rows, ignore_index=True)

    # ---- situation check: market mean 1-day log move < 0 and coin lags it, long side
    active = A["forecast"] != 0
    n_active = int(active.sum())
    situ = (A["mkt"] < 0) & (A["lag"] < 0)
    ok = situ & (A["forecast"] > 0)
    agreement = float(ok[active].mean()) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Raw component values are taken from last_history_value where recorded and recomputed from closes "
               "(mean one-day log move of the coin and its 11 other coins, inside the window) elsewhere; horizon 1 so "
               "every bar is a case; the coin's mean daily return is the mean of its 1-day returns pooled over all its "
               "windows; the supporting check's small group is bars with regime 'mean_reversion' and 0 < forecast < 10; "
               "the day-clustered t sums each UTC day's deviations from the mean across coins, with a G/(G-1) cluster "
               "correction; the plan's 30-day minimum leads to 'not observable' as the workflow prescribes.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None, "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of active bars are long bars where the market's mean one-day log move is "
                           "below 0 and the coin's one-day move is below it." if n_active > 0 else
                           "The strategy never takes a position."),
            "reading": reading,
        }

    A["excess"] = A["fwd"] - A["coin_mean"]
    A["day"] = A["timestamp"].dt.floor("D")
    valid = A["excess"].notna()

    big = A[valid & (A["forecast"] >= 10)]
    small = A[valid & (A["forecast"] > 0) & (A["forecast"] < 10) & (A["regime"] == "mean_reversion")]

    n_big = int(len(big))
    days_big = int(big["day"].nunique())
    counts = {"distinct days among forecast >= 10 cases": days_big,
              "forecast >= 10 cases": n_big,
              "0 < forecast < 10 in-regime cases": int(len(small))}

    main_mean = float(big["excess"].mean()) if n_big else None
    t = None
    if n_big > 1 and days_big > 1:
        dev = big["excess"] - main_mean
        S = dev.groupby(big["day"]).sum().values
        G = len(S)
        var = (G / (G - 1)) * np.sum(S ** 2) / (n_big ** 2)
        se = np.sqrt(var)
        t = float(main_mean / se) if se > 0 else None

    small_mean = float(small["excess"].mean()) if len(small) else None
    diff = (main_mean - small_mean) if (main_mean is not None and small_mean is not None) else None
    check_pass = bool(diff is not None and diff > 0) if diff is not None else None

    main = {"name": "mean next-day excess return (vs coin's mean daily return) on forecast >= 10 cases",
            "value": main_mean,
            "statistic": {"name": "day-clustered t", "value": t} if t is not None else None,
            "threshold": "confirm: mean > 0 with t >= 2 and supporting check passing; reject: mean < 0 with t <= -2"}
    supp = {"name": "mean excess, forecast >= 10 minus in-regime 0 < forecast < 10",
            "value": diff, "passed": check_pass}

    if days_big < 30:
        status = "not observable"
        decided = f"Only {days_big} distinct days among the forecast >= 10 cases, below the plan's minimum of 30."
    elif main_mean is not None and t is not None and main_mean > 0 and t >= 2 and check_pass:
        status = "confirmed"
        decided = "The main mean is above 0 with a day-clustered t >= 2 and the supporting check passes."
    elif main_mean is not None and t is not None and main_mean < 0 and t <= -2:
        status = "rejected"
        decided = "The main mean is below 0 with a day-clustered t <= -2."
    else:
        status = "inconclusive"
        if main_mean is not None and t is not None and main_mean > 0 and t >= 2:
            decided = "The main mean meets the confirm rule but the supporting check fails, so the result is inconclusive."
        else:
            decided = "The day-clustered t lies between -2 and 2 (or the mean's sign disagrees), meeting neither confirm nor reject."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
