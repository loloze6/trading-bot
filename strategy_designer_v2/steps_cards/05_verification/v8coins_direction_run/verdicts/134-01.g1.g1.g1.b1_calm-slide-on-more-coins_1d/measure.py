import numpy as np
import pandas as pd


def measure(bars):
    H = 10

    def _ts(s):
        if np.issubdtype(s.dtype, np.number):
            mx = np.nanmax(s.values.astype(float)) if len(s) else 0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float)
            r1 = close / close.shift(1) - 1.0
            sd = r1.rolling(20, min_periods=20).std()
            z = r1 / sd                       # one-day return in usual daily moves
            fall_lag2 = z.shift(2)            # the bar two days back
            active = fc != 0
            known = active & fall_lag2.notna()
            n_active += int(known.sum())
            agree = known & (fall_lag2 <= -2.0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("The situation is recomputed from closes as the bar-two-days-back simple one-day return over the "
               "20-bar standard deviation (ddof 1) of daily returns ending on that bar, and active bars where it "
               "cannot be computed (first bars of a window) are left out of the agreement; cases are every bar "
               "with forecast <= -2 (not gridded, not refiltered by regime, as the plan counts each bar), the "
               "coin's mean 10-bar return uses the non-overlapping grid of all its windows, and the t is the "
               "weighted mean over its day-clustered standard error.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("Fewer than 90% of the active bars are short bets two days after a one-day fall of "
                           "2 or more usual daily moves, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).reset_index(drop=True)
            ts = _ts(df["timestamp"]).reset_index(drop=True)
            fwd = close.shift(-H) / close - 1.0
            g = fwd.iloc[::H].dropna()
            grid.extend(g.tolist())
            mask = (fc <= -2.0) & fwd.notna()
            for i in np.where(mask.values)[0]:
                coin_cases.append((ts.iloc[i].strftime("%Y-%m-%d"), float(fwd.iloc[i]), abs(float(fc.iloc[i]))))
        if not coin_cases:
            continue
        if len(grid) == 0:
            continue
        mu = float(np.mean(grid))
        for day, r, a in coin_cases:
            rows.append((day, -(r - mu), a))

    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)
    counts = {"distinct case days": n_days, "cases": n_cases}
    threshold = "confirm: weighted mean > 0 with t >= 2 and slope > 0; reject: weighted mean < 0 with t <= -2"
    mname = "mean 10-bar short excess return weighted by |forecast|"

    wmean = None
    t = None
    slope = None
    if n_cases > 0:
        cd = pd.DataFrame(rows, columns=["day", "x", "w"])
        W = cd["w"].sum()
        if W > 0:
            wmean = float((cd["x"] * cd["w"]).sum() / W)
            cd["dev"] = cd["w"] * (cd["x"] - wmean) / W
            dsum = cd.groupby("day")["dev"].sum().values
            G = len(dsum)
            if G > 1:
                se = np.sqrt(G / (G - 1.0) * np.sum(dsum ** 2))
                if se > 0:
                    t = float(wmean / se)
        if n_cases >= 2 and cd["w"].nunique() > 1:
            slope = float(np.polyfit(cd["w"].values, cd["x"].values, 1)[0])

    slope_pass = None if slope is None else bool(slope > 0)

    main = {"name": mname, "value": wmean,
            "statistic": None if t is None else {"name": "t of weighted mean, cases of a day summed", "value": t},
            "threshold": threshold}
    supp = {"name": "OLS slope of short excess on |forecast|", "value": slope, "passed": slope_pass}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct case days, below the plan's minimum of 30."
    elif wmean is None or t is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, so neither confirm nor reject is met."
    elif wmean > 0 and t >= 2 and slope_pass:
        status = "confirmed"
        decided = "The weighted mean short excess is above 0 with t >= 2 and the slope is above 0."
    elif wmean < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean short excess is below 0 with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the slope on |forecast| is at or below 0 (or undefined)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
