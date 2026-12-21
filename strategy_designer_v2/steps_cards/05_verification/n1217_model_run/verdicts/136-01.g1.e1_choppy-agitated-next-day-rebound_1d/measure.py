import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "fall_pct"
    RAW_FLAT = f"debug_info.components.{COMP}.last_history_value"

    def _raw_from_components(cell):
        if cell is None or (isinstance(cell, float) and np.isnan(cell)):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _tstat(x):
        x = np.asarray(x, dtype=float)
        x = x[~np.isnan(x)]
        n = len(x)
        if n < 2:
            return np.nan
        sd = np.std(x, ddof=1)
        if not np.isfinite(sd) or sd == 0:
            return np.nan
        return float(np.mean(x) / (sd / np.sqrt(n)))

    def _f(v):
        return None if v is None or not np.isfinite(v) else float(v)

    # Situation check and collection of cases
    n_active = 0
    n_agree = 0
    frames = []
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        coin_rets = []
        coin_frames = []
        for w in sorted(wins.keys(), key=lambda s: (len(str(s)), str(s))):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            # raw value: recorded where present, else recomputed from prices (within the window)
            recomputed = (-(close / close.shift(1) - 1.0)).clip(lower=0.0) * 100.0
            raw = pd.Series(np.nan, index=df.index)
            if RAW_FLAT in df.columns:
                raw = pd.to_numeric(df[RAW_FLAT], errors="coerce")
            elif "debug_info.components" in df.columns:
                raw = df["debug_info.components"].apply(_raw_from_components)
            raw = raw.where(raw.notna(), recomputed)
            situation = raw > 0
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            nxt = close.shift(-1) / close - 1.0  # next-bar return, inside the window
            coin_rets.append(nxt.dropna().values)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            trend = df["regime_trend"].astype(str).str.lower()
            agit = df["regime_agitation"].astype(str).str.lower()
            in_reg = (trend == "choppy") & (agit == "agitated")
            cases = in_reg & (fc > 0) & nxt.notna()
            sub = pd.DataFrame({
                "coin": coin,
                "day": ts[cases].dt.floor("D").values,
                "ts": ts[cases].values,
                "forecast": fc[cases].values,
                "ret": nxt[cases].values,
            })
            coin_frames.append(sub)
        allr = np.concatenate(coin_rets) if coin_rets else np.array([])
        mu = float(np.mean(allr)) if len(allr) else np.nan
        for sub in coin_frames:
            if len(sub):
                sub = sub.copy()
                sub["excess"] = sub["ret"] - mu
                frames.append(sub)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else agreement >= 0.90

    main_name = "t of the daily mean of summed forecast x excess next-bar return (choppy agitated cases)"
    threshold = "confirm t >= 2 with upper-minus-lower > 0; reject t <= -2; otherwise inconclusive"
    reading = ("Situation = bars whose raw fall_pct (recorded, else recomputed from closes) is > 0 with forecast > 0; "
               "the coin's mean daily return is the mean of all its next-bar returns over all its windows; "
               "days are UTC calendar days of the case bars; the upper/lower halves are the cases sorted by forecast "
               "(stable, ties by coin and time) and split at n//2, the middle case left out when n is odd; "
               "below the plan's minimum counts the status is 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"only {agreement:.3f} of the active bars are long bars on a down day, "
                           "below 90%: the config's forecast does not follow the plan's situation and side"),
            "reading": reading,
        }

    cases = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(
        columns=["coin", "day", "ts", "forecast", "ret", "excess"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    t_val = np.nan
    mean_val = np.nan
    if n_cases:
        cases["contrib"] = cases["forecast"] * cases["excess"]
        daily = cases.groupby("day")["contrib"].sum()
        mean_val = float(daily.mean())
        t_val = _tstat(daily.values)

    diff = np.nan
    if n_cases >= 2:
        srt = cases.sort_values(["forecast", "coin", "ts"], kind="mergesort").reset_index(drop=True)
        h = n_cases // 2
        lower = srt.iloc[:h]["excess"]
        upper = srt.iloc[n_cases - h:]["excess"]
        diff = float(upper.mean() - lower.mean())
    sup_pass = None if not np.isfinite(diff) else bool(diff > 0)

    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"the plan requires at least 100 cases on at least 60 distinct days; "
                   f"the record has {n_cases} cases on {n_days} days")
    elif not np.isfinite(t_val):
        status = "inconclusive"
        decided = "the main measure's t could not be computed, so neither confirm nor reject rule is met"
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "the main measure has t >= 2 and upper minus lower half excess return is > 0 (confirm rule)"
    elif t_val <= -2:
        status = "rejected"
        decided = "the main measure has t <= -2 (reject rule)"
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails (upper minus lower <= 0), which the plan calls inconclusive"
    else:
        status = "inconclusive"
        decided = "the main measure's t is between -2 and 2 (inconclusive rule)"

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": _f(mean_val),
            "statistic": {"name": "t of the mean across days", "value": _f(t_val)} if np.isfinite(t_val) else None,
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess next-bar return, upper half minus lower half of forecasts",
            "value": _f(diff),
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
