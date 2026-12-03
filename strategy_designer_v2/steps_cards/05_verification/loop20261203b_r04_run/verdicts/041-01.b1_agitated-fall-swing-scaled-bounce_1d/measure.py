import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_components(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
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

    # ---- collect per-coin frames, coin mean daily return over all windows ----
    frames = []
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        coin_rets = []
        coin_frames = []
        for w in sorted(wins.keys(), key=lambda s: (len(str(s)), str(s))):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.copy().reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            prev_ret = close / close.shift(1) - 1.0
            next_ret = close.shift(-1) / close - 1.0
            coin_rets.append(prev_ret.dropna().values)
            if FLAT_COL in df.columns:
                raw = pd.to_numeric(df[FLAT_COL], errors="coerce").astype(float)
            elif "debug_info.components" in df.columns:
                raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
            else:
                raw = pd.Series(np.nan, index=df.index)
            # where the component is not recorded, recompute its sign from prices
            raw = raw.where(raw.notna(), prev_ret)
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "ts": pd.to_datetime(df["timestamp"], utc=True),
                "forecast": pd.to_numeric(df["forecast"], errors="coerce").astype(float),
                "raw": raw,
                "next_ret": next_ret,
                "trend": df["regime_trend"].astype(str).str.lower(),
                "agit": df["regime_agitation"].astype(str).str.lower(),
            })
            coin_frames.append(out)
        if not coin_frames:
            continue
        allr = np.concatenate(coin_rets) if coin_rets else np.array([])
        mu = float(np.mean(allr)) if len(allr) else np.nan
        for f in coin_frames:
            f["coin_mean"] = mu
            frames.append(f)

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None, "supporting_check": None,
            "counts": {"distinct days with forecast > 0 in the regime": 0},
            "decided_by": "No bars in the record.", "reading": "none",
        }
    data = pd.concat(frames, ignore_index=True)

    # ---- situation check: active bars must be falls (raw < 0) with a long forecast ----
    active = data[(data["forecast"].notna()) & (data["forecast"] != 0) & data["raw"].notna()]
    n_active = len(active)
    if n_active > 0:
        agree = float(((active["raw"] < 0) & (active["forecast"] > 0)).mean())
    else:
        agree = None
    passed_sit = agree is not None and agree >= 0.90
    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agree, "passed": False},
            "main_measure": None, "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of active bars are one-day falls (raw scaled return < 0) "
                           "with a long forecast, as the Fidelity's situation and rise outcome require."
                           if n_active > 0 else "No active bars to compare with the plan's situation."),
            "reading": "Situation = raw scaled_fall value below 0 (from prices where not recorded); expected side long.",
        }

    # ---- main measure ----
    reg = (data["trend"] == "falling") & (data["agit"] == "agitated")
    cases = data[reg & (data["forecast"] > 0) & data["next_ret"].notna() & data["coin_mean"].notna()].copy()
    cases["excess"] = cases["next_ret"] - cases["coin_mean"]
    cases["day"] = cases["ts"].dt.floor("D")
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique())

    counts = {"distinct days with forecast > 0 in the regime": n_days, "cases": n_cases}
    reading = ("Cases are regime bars (regime_trend falling and regime_agitation agitated) with forecast > 0 and a "
               "next close in the same window, the minimum of 30 days is counted on these cases, the weighted mean's "
               "t uses a day-clustered standard error (forecast-weighted deviations summed per UTC day, with n/(n-1) "
               "correction), and the thirds are the floor(n/3) smallest and largest forecasts with unweighted mean excess returns.")

    wm = None
    t = None
    diff = None
    if n_cases > 0:
        w = cases["forecast"].values.astype(float)
        x = cases["excess"].values.astype(float)
        sw = w.sum()
        wm = float(np.sum(w * x) / sw)
        cases["dev"] = w * (x - wm)
        D = cases.groupby("day")["dev"].sum().values
        G = len(D)
        if G > 1:
            se = np.sqrt(G / (G - 1.0) * np.sum(D ** 2)) / sw
            t = float(wm / se) if se > 0 else None
        srt = cases.sort_values(["forecast", "coin", "ts"], kind="mergesort")
        k = n_cases // 3
        if k >= 1:
            bottom = srt["excess"].values[:k]
            top = srt["excess"].values[-k:]
            diff = float(np.mean(top) - np.mean(bottom))

    check_passed = None if diff is None else bool(diff > 0)

    main = {
        "name": "forecast-weighted mean next-day excess return on regime bars with forecast > 0",
        "value": wm,
        "statistic": {"name": "t of the weighted mean, cases of one day summed", "value": t} if t is not None else None,
        "threshold": "confirm: above 0 with t >= 2 and check passing; reject: below 0 with t <= -2",
    }
    support = {"name": "top third minus bottom third mean next-day excess return", "value": diff,
               "passed": check_passed}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 distinct days with forecast > 0 in the regime (%d)." % n_days
    elif t is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed."
    elif wm > 0 and t >= 2 and check_passed:
        status = "confirmed"
        decided = "The weighted mean excess return is above 0 with t >= 2 and the top third beats the bottom third."
    elif wm < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean excess return is below 0 with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check (top third minus bottom third > 0) failed."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agree, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
