import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.close_above_low.last_history_value"

    def _sit_mask(df):
        trend = df["regime_trend"].astype(str).str.lower()
        agit = df["regime_agitation"].astype(str).str.lower()
        return (trend == "falling") & (agit == "agitated")

    def _raw_value(df):
        # close's height above the day's low / mean(high-low) over 20 bars incl. today
        rng = (df["high"] - df["low"]).astype(float)
        base = rng.rolling(20, min_periods=20).mean()
        recomputed = (df["close"].astype(float) - df["low"].astype(float)) / base.replace(0, np.nan)
        if RAW in df.columns:
            raw = pd.to_numeric(df[RAW], errors="coerce")
            return raw.where(raw.notna(), recomputed)
        return recomputed

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            if not active.any():
                continue
            raw = _raw_value(df)
            sit = _sit_mask(df) & (raw > 0)
            ok = active & sit & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(ok.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "slope t of 3-day excess return (vs holding) on forecast, falling-agitated grid bars"
    threshold = "confirm if slope t >= 2 and top-third excess > 0; reject if slope t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars in a falling-agitated "
                           "regime with the close above the day's low, as the plan's Fidelity requires"
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "Situation taken as regime_trend == falling and regime_agitation == agitated with the raw "
                       "close-above-low value > 0 (recomputed from prices where not recorded), on the long side.",
        }

    # ---------- 2. criterion ----------
    # holding: each coin's mean non-overlapping 3-bar return over all its windows
    hold_mean = {}
    rows = []
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            sit = _sit_mask(df).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if sit[t] and np.isfinite(fc[t]):
                    rows.append((coin, ts.iloc[t].strftime("%Y-%m-%d"), float(fc[t]), r))
        hold_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    cases = pd.DataFrame(rows, columns=["coin", "day", "fc", "ret"])
    if len(cases):
        cases["hold"] = cases["coin"].map(hold_mean)
        cases["ex"] = cases["ret"] - cases["hold"]
        cases = cases.dropna(subset=["fc", "ex"]).reset_index(drop=True)
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}

    reading = ("Grid = rows 0,3,6,... of each window kept when that bar is falling-agitated (regime columns), "
               "including bars whose forecast is 0; holding = coin's mean non-overlapping 3-bar return over all its "
               "windows; slope t uses a day-clustered standard error (x-deviation times residual summed per day, "
               "G/(G-1) correction); top third = the ceil(n/3) cases with the largest forecast; the plan's "
               "'inconclusive whatever the t' minimums are reported as 'not observable'.")

    slope = None
    t_val = None
    top_mean = None
    sup_pass = None
    if n_cases >= 3:
        x = cases["fc"].values.astype(float)
        y = cases["ex"].values.astype(float)
        xd = x - x.mean()
        sxx = float(np.sum(xd ** 2))
        if sxx > 0:
            slope = float(np.sum(xd * (y - y.mean())) / sxx)
            a = y.mean() - slope * x.mean()
            e = y - a - slope * x
            sc = pd.Series(xd * e).groupby(cases["day"].values).sum().values
            G = len(sc)
            if G > 1:
                var_b = (G / (G - 1)) * float(np.sum(sc ** 2)) / sxx ** 2
                if var_b > 0:
                    t_val = float(slope / np.sqrt(var_b))
        k = int(np.ceil(n_cases / 3.0))
        order = np.argsort(-x, kind="mergesort")
        top_mean = float(np.mean(y[order[:k]]))
        sup_pass = bool(top_mean > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t (day-clustered)", "value": t_val} if t_val is not None else None),
            "threshold": threshold}
    support = {"name": "top-third-by-forecast mean 3-day excess return > 0", "value": top_mean, "passed": sup_pass}
    sc_out = {"agreement": agreement, "passed": True}

    if n_cases < 100 or n_days < 60:
        return {"status": "not observable", "situation_check": sc_out, "main_measure": main,
                "supporting_check": support, "counts": counts,
                "decided_by": f"Minimum not reached: {n_cases} grid cases (need 100) on {n_days} distinct days (need 60).",
                "reading": reading}

    if t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in forecast or residuals)."
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the slope's t is 2 or more and the top third's mean excess return is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "Reject: the slope's t is -2 or less."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is 2 or more but the top third's excess return is not above 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is between -2 and 2."

    return {"status": status, "situation_check": sc_out, "main_measure": main,
            "supporting_check": support, "counts": counts, "decided_by": decided, "reading": reading}
