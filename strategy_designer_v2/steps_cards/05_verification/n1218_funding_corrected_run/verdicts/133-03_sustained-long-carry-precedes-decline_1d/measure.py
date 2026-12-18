import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.funding7.last_history_value"
    PP = "debug_info.components.funding7.post_pipeline_value"
    STD_WIN = 90

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
            pp = pd.to_numeric(d[PP], errors="coerce").values.astype(float) if PP in d.columns else np.full(len(d), np.nan)
            # usual size: mean |raw| over the 90 prior raw values, bar t left out (only where 90 in-window values exist)
            usual = raw.abs().shift(1).rolling(STD_WIN, min_periods=STD_WIN).mean().values
            rawv = raw.values.astype(float)
            for i in range(len(d)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                exp = 0.0
                if np.isfinite(rawv[i]) and np.isfinite(usual[i]) and usual[i] > 0:
                    # raw = minus the 7-day mean funding; ratio = funding reading / usual size
                    ratio = -rawv[i] / usual[i]
                    exp = np.sign(1.0 - ratio)  # above usual -> short, below usual -> long
                elif np.isfinite(pp[i]):
                    # fall back on the standardised value: s = -10 * ratio (capped)
                    exp = np.sign(1.0 + pp[i] / 10.0)
                if exp != 0 and np.sign(f) == exp:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "pooled slope of 5-bar excess return on forecast (non-overlapping grid)"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"non-overlapping cases with a non-zero forecast": None, "distinct days": None},
            "decided_by": ("The forecast's sign does not follow the plan's situation (short when the 7-day funding is above "
                           "its usual 90-day size, long when below) on at least 90% of active bars: agreement %.3f."
                           % agreement),
            "reading": "Expected side rebuilt from raw funding7 values where 90 in-window prior values exist, else from its standardised value.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            for i in range(0, len(d), H):
                j = i + H
                if j >= len(d):
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[j]) and close[i] > 0):
                    continue
                rows.append({
                    "coin": coin,
                    "ret": close[j] / close[i] - 1.0,
                    "fc": fc[i],
                    "day": ts.iloc[i].normalize(),
                })
    cases = pd.DataFrame(rows, columns=["coin", "ret", "fc", "day"])
    if len(cases):
        coin_mean = cases.groupby("coin")["ret"].mean()
        cases["exc"] = cases["ret"] - cases["coin"].map(coin_mean)
        sel = cases[np.isfinite(cases["fc"]) & (cases["fc"] != 0) & np.isfinite(cases["exc"])].copy()
    else:
        sel = cases.assign(exc=[])
    n_cases = int(len(sel))
    n_days = int(sel["day"].nunique()) if n_cases else 0
    counts = {"non-overlapping cases with a non-zero forecast": n_cases, "distinct days": n_days}

    reading = ("Grid at positions 0,5,10,... of each window; coin mean 5-bar return over all grid cases of all its windows; "
               "regression on grid cases with a non-zero forecast only (the plan's cases); t from a day-clustered standard "
               "error with a G/(G-1) correction; plan's 'fewer than that is inconclusive' reported as 'not observable' per the workflow.")

    slope = None
    tval = None
    if n_cases >= 3:
        x = sel["fc"].values.astype(float)
        y = sel["exc"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc * xc))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            sc = pd.Series(xc * e).groupby(sel["day"].values).sum().values
            G = len(sc)
            var = float(np.sum(sc ** 2)) / sxx ** 2
            if G > 1:
                var *= G / (G - 1.0)
            slope = b
            tval = float(b / np.sqrt(var)) if var > 0 else None

    main = {
        "name": main_name,
        "value": slope,
        "statistic": {"name": "slope t, cases of a day clustered", "value": tval} if tval is not None else None,
        "threshold": threshold,
    }

    if n_cases < 300 or n_days < 100:
        status = "not observable"
        decided = ("Minimum not reached: %d non-overlapping cases with a non-zero forecast (need 300) over %d distinct days (need 100)."
                   % (n_cases, n_days))
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "Confirm rule met: the slope is positive with t >= 2."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
