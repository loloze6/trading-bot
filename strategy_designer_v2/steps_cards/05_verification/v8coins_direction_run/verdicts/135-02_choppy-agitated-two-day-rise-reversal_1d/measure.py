import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.rise2d.last_history_value"

    def to_days(ts):
        s = pd.Series(ts)
        if np.issubdtype(s.dtype, np.number):
            mx = float(np.nanmax(s.values)) if len(s) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            dt = pd.to_datetime(s, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.floor("D").astype(str).values

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            # Recompute the raw value from prices where it is not recorded (inside the window only).
            r1 = close.pct_change()
            sd30 = r1.rolling(30, min_periods=30).std()
            recomputed = (close / close.shift(2) - 1.0) / (sd30 * np.sqrt(2.0))
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc != 0
            situation_side = (raw > 0) & (fc < 0)
            n_active += int(active.sum())
            n_agree += int((active & situation_side).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "slope of 10-bar excess return on forecast (choppy-agitated, forecast < 0, non-overlapping grid)"
    threshold = "confirm: slope t >= 2 and mean short-direction excess move > 0; reject: slope t <= -2"
    reading = ("Coin's mean 10-bar return is taken over all its non-overlapping grid bars of all windows; the day-clustered "
               "t uses OLS with per-day summed score deviations and a G/(G-1) correction; the plan's minimum of 50 cases "
               "on 30 distinct days is applied as 'not observable' when unmet; situation check uses the recorded raw "
               "rise2d (recomputed from closes where missing), expecting raw > 0 with forecast < 0.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars after a two-day rise "
                           "(raw rise2d > 0 with forecast < 0)" if n_active > 0 else
                           "No bar has a non-zero forecast, so the config never takes the plan's short after a two-day rise."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        grid_rets = []
        cand = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            dstr = to_days(df["timestamp"])
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if (trend[i] == "choppy" and agit[i] == "agitated"
                        and np.isfinite(fc[i]) and fc[i] < 0):
                    cand.append((float(fc[i]), r, dstr[i]))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for f, r, d in cand:
            xs.append(f)
            ys.append(r - mu)
            days.append(d)

    n_cases = len(xs)
    n_days = len(set(days))
    counts = {"cases": n_cases, "distinct days": n_days}

    x = np.asarray(xs, float)
    y = np.asarray(ys, float)

    supp_val = float(np.mean(-y)) if n_cases > 0 else None
    supp_pass = (supp_val is not None and supp_val > 0)

    slope = None
    t = None
    if n_cases >= 3:
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            slope = float(np.sum(xc * (y - y.mean())) / sxx)
            intercept = y.mean() - slope * x.mean()
            e = y - intercept - slope * x
            sc = pd.Series(xc * e).groupby(pd.Series(days)).sum().values
            G = len(sc)
            if G > 1:
                var = float(np.sum(sc ** 2)) / sxx ** 2 * G / (G - 1)
                if var > 0:
                    t = float(slope / np.sqrt(var))

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, cases of the same day summed", "value": t} if t is not None else None),
            "threshold": threshold}
    supporting = {"name": "mean excess 10-bar move in the short direction", "value": supp_val,
                  "passed": supp_pass if supp_val is not None else None}

    if n_cases < 50 or n_days < 30:
        status = "not observable"
        decided = f"The plan's minimum of 50 cases on 30 distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess move in the short direction is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean short-direction move is 0 or below."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
