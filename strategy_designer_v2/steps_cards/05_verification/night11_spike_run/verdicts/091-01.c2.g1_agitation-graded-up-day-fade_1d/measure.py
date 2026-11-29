import numpy as np
import pandas as pd
import json


def measure(bars):
    EPS = 1e-9

    def to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.Series(s).astype(float)
            unit = "ms" if v.abs().max() > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def comp_value(df, cid, field):
        col = f"debug_info.components.{cid}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            for i, v in df["debug_info.components"].items():
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict) and isinstance(d.get(cid), dict):
                    x = d[cid].get(field)
                    try:
                        out.loc[i] = float(x)
                    except (TypeError, ValueError):
                        pass
        return out

    frames = []
    drift = {}
    for coin, wins in bars.items():
        rets_all = []
        coin_frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            r = close.pct_change()
            sd = r.rolling(30, min_periods=30).std()
            rise = r / sd
            prof = (close / close.shift(60) - 1.0) * 100.0
            vr = comp_value(d, "agitation", "last_history_value")
            nxt = close.shift(-1) / close - 1.0
            rets_all.append(r.dropna())
            t = to_time(d["timestamp"])
            coin_frames.append(pd.DataFrame({
                "coin": coin, "window": w, "day": t.dt.floor("D").values,
                "forecast": fc.values, "r": r.values, "rise": rise.values,
                "prof": prof.values, "vr": vr.values, "next": nxt.values,
            }))
        if rets_all:
            allr = pd.concat(rets_all)
            drift[coin] = float(allr.mean()) if len(allr) else np.nan
        for f in coin_frames:
            f["drift"] = drift.get(coin, np.nan)
            frames.append(f)

    if not frames:
        data = pd.DataFrame(columns=["coin", "window", "day", "forecast", "r", "rise",
                                     "prof", "vr", "next", "drift"])
    else:
        data = pd.concat(frames, ignore_index=True)

    # ---- situation check ----
    active = data[data["forecast"].notna() & (data["forecast"] != 0)]
    n_active = int(len(active))
    agreement = None
    if n_active > 0:
        def fails(ok, val):
            return val.notna() & ~ok
        bad = (
            fails(active["r"] > 0, active["r"])
            | fails(active["rise"] <= 1.0 + EPS, active["rise"])
            | fails(active["vr"] >= 1.0 - EPS, active["vr"])
            | fails(active["prof"] < -10.0, active["prof"])
            | ~(active["forecast"] < 0)
        )
        agreement = float((~bad).sum() / n_active)

    reading = ("Situation conditions that cannot be computed on a bar (warm-up not recorded: no prior close, "
               "<30 or <60 past bars in the window) are not counted against it, the 30-day swing ratio is read from "
               "the recorded 'agitation' component (same parameters as the detector's 'vr'), the 1-day rise uses the "
               "30-bar std (ddof 1) including the bar; the t counts same-day cases as one by summing their deviations "
               "per day (clustered standard error); the halves of |forecast| are the top and bottom n//2 cases by rank "
               "(the middle case dropped if n is odd); the minimum is read as at least 100 cases and at least 60 "
               "distinct days.")

    threshold_txt = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    main_name = "mean drift-adjusted 1-bar give-back on short cases"

    if agreement is not None and agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars are short bars on an up day of at most one usual move, "
                           "with the 30-day swing at or above its yearly mean, in a falling coin (60-day return below -10%)."),
            "reading": reading,
        }

    sit = {"agreement": agreement, "passed": True if agreement is not None else None}

    # ---- criterion ----
    cases = data[(data["forecast"] < 0) & data["next"].notna() & data["drift"].notna()].copy()
    cases["g"] = -(cases["next"] - cases["drift"])
    n = int(len(cases))
    n_days = int(cases["day"].nunique()) if n else 0
    counts = {"cases": n, "distinct days": n_days}

    mean = float(cases["g"].mean()) if n else None
    tval = None
    if n > 1 and n_days > 1:
        dev = cases["g"] - mean
        S = dev.groupby(cases["day"]).sum()
        D = len(S)
        se = np.sqrt((D / (D - 1)) * float((S ** 2).sum())) / n
        tval = float(mean / se) if se > 0 else None

    sup_val, sup_pass = None, None
    if n >= 2:
        srt = cases.assign(a=cases["forecast"].abs()).sort_values("a", kind="mergesort")
        h = n // 2
        small = srt["g"].iloc[:h]
        large = srt["g"].iloc[n - h:]
        sup_val = float(large.mean() - small.mean())
        sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": mean,
            "statistic": {"name": "t of the mean, same-day cases as one", "value": tval} if tval is not None else None,
            "threshold": threshold_txt}
    support = {"name": "give-back, larger half of |forecast| minus smaller half", "value": sup_val,
               "passed": sup_pass}

    if n < 100 or n_days < 60:
        status = "not observable"
        decided = f"Minimum not reached: {n} cases on {n_days} distinct days (needs 100 cases and 60 days)."
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the mean give-back could not be computed."
    elif mean > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean give-back positive with t >= 2 and the larger-|forecast| half gives back more."
    elif mean < 0 and tval <= -2:
        status = "rejected"
        decided = "Mean give-back negative with t <= -2: the rise carries on beyond the coin's drift."
    elif tval >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
