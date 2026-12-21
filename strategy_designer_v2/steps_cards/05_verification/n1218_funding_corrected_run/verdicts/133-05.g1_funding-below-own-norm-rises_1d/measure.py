import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.funding_low.last_history_value"
    POST = "debug_info.components.funding_low.post_pipeline_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            active = fc != 0
            # Situation: funding below its 60-day mean <=> raw value > 0. Expected side: long.
            situ = np.where(np.isnan(raw), False, raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 5-day excess return on funding_low forecast (non-overlapping grid)"
    thr = "slope > 0 with day-clustered t >= 2 confirms (with check); slope < 0 with t <= -2 rejects"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("The forecast is not, on at least 90% of its active bars, long on bars where "
                           "funding is below its 60-day mean (raw component value > 0)"
                           if n_active > 0 else "The forecast is never active, so it never takes the plan's long side."),
            "reading": "Situation taken as raw component value > 0 (funding below its 60-day mean), side long.",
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
            ts = pd.to_datetime(df["timestamp"], utc=True)
            post = (pd.to_numeric(df[POST], errors="coerce").values
                    if POST in df.columns else np.full(len(df), np.nan))
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_rows.append({
                    "coin": coin,
                    "day": ts.iloc[i].normalize(),
                    "ret": c1 / c0 - 1.0,
                    "f": post[i],
                })
        if coin_rows:
            cdf = pd.DataFrame(coin_rows)
            cdf["excess"] = cdf["ret"] - cdf["ret"].mean()  # coin's mean 5-day return over all windows
            rows.append(cdf)

    if rows:
        data = pd.concat(rows, ignore_index=True)
        data = data[np.isfinite(data["f"].astype(float)) & np.isfinite(data["excess"].astype(float))]
    else:
        data = pd.DataFrame(columns=["coin", "day", "ret", "f", "excess"])

    pos = data[data["f"] > 0]
    n_days_pos = int(pos["day"].nunique()) if len(pos) else 0
    counts = {
        "distinct grid days with forecast > 0": n_days_pos,
        "grid cases": int(len(data)),
        "grid cases with forecast > 0": int(len(pos)),
        "distinct grid days": int(data["day"].nunique()) if len(data) else 0,
    }
    reading = ("Grid = rows 0,5,10,... of each window with a full 5-bar return inside it; excess = return minus the "
               "coin's mean grid 5-day return over all its windows; OLS with intercept, slope t from residual x "
               "centred-forecast products summed per UTC day (cluster-robust, G/(G-1) correction); halves = forecast>0 "
               "cases pooled across coins, sorted by forecast, lower n//2 vs upper n//2 (middle case dropped if odd).")

    # Slope
    slope, tval = None, None
    if len(data) >= 3:
        x = data["f"].astype(float).values
        y = data["excess"].astype(float).values
        xm = x - x.mean()
        sxx = float(np.sum(xm ** 2))
        if sxx > 0:
            slope = float(np.sum(xm * (y - y.mean())) / sxx)
            a = y.mean() - slope * x.mean()
            e = y - a - slope * x
            g = pd.Series(xm * e).groupby(data["day"].values).sum().values
            G = len(g)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(g ** 2)) / sxx ** 2
                if var > 0:
                    tval = float(slope / np.sqrt(var))

    # Supporting check
    sc_val, sc_pass = None, None
    if len(pos) >= 2:
        p = pos.sort_values("f", kind="mergesort")
        k = len(p) // 2
        lower = p["excess"].astype(float).values[:k]
        upper = p["excess"].astype(float).values[len(p) - k:]
        sc_val = float(upper.mean() - lower.mean())
        sc_pass = bool(sc_val > 0)
    supporting = {"name": "mean excess 5-day return, upper half minus lower half of forecasts > 0",
                  "value": sc_val, "passed": sc_pass}

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, day-clustered", "value": tval} if tval is not None else None),
            "threshold": thr}

    if n_days_pos < 100:
        status = "not observable"
        decided = f"Only {n_days_pos} distinct grid days with forecast > 0, below the plan's minimum of 100."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2 and sc_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the upper half's mean excess return is above the lower half's."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope > 0 and tval >= 2:
        status = "inconclusive"
        decided = "A positive slope with t >= 2 whose supporting check fails is inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
