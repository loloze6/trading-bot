import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.scaled_fall_7d.last_history_value"
    H = 3

    # ---------- 1. Situation check: the coin has fallen over 7 days, and the book is short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            # fallback: the 7-day return from prices, inside the window only
            ret7 = close / close.shift(7) - 1.0
            fell = pd.Series(np.where(raw.notna(), raw < 0, np.where(ret7.notna(), ret7 < 0, False)),
                             index=df.index).astype(bool)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & fell & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "|forecast|-weighted mean flipped 3-bar excess return (forward minus coin's mean 3-bar return, short side positive)"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: t <= -2"
    sup_name = "OLS slope of flipped excess return on |forecast|"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars: the forecast is never non-zero, so the plan's short on a 7-day fall is never taken."
                           if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are short bars where the coin fell over 7 days, as the Fidelity's situation and side require."),
            "reading": "The situation is read as a negative raw scaled 7-day return (recomputed as the 7-day price return where the raw value is missing), the side as forecast < 0; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                coin_grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((r, abs(fc[i]), ts.iloc[i].normalize()))
        if not coin_cases:
            continue
        drift = float(np.mean(coin_grid_rets))
        for r, wgt, day in coin_cases:
            rows.append({"coin": coin, "x": -(r - drift), "w": wgt, "day": day})

    cases = pd.DataFrame(rows, columns=["coin", "x", "w", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases with forecast below 0": n_cases, "distinct days": n_days}

    value = None
    t = None
    slope = None
    if n_cases > 0 and cases["w"].sum() > 0:
        W = cases["w"].sum()
        m = float((cases["w"] * cases["x"]).sum() / W)
        value = m
        dev = cases["w"] * (cases["x"] - m)
        per_day = dev.groupby(cases["day"]).sum()
        G = len(per_day)
        if G > 1:
            var = (per_day ** 2).sum() / W ** 2 * G / (G - 1)
            if var > 0:
                t = float(m / np.sqrt(var))
        if n_cases > 2 and cases["w"].nunique() > 1:
            slope = float(stats.linregress(cases["w"].values, cases["x"].values).slope)

    reading = ("Grid cases are bars at positions 0,3,6,... of each window with forecast < 0 and a 3-bar forward return inside the window; "
               "the coin's mean 3-bar return is over the same grid on all its windows; the weighted t clusters the |forecast|-weighted deviations by UTC day "
               "(with a G/(G-1) correction); the slope is an unweighted OLS; the plan's minimum counts (30 cases, 20 days) are applied as 'not observable'.")

    main = {"name": main_name, "value": value,
            "statistic": {"name": "day-clustered t of the weighted mean", "value": t} if t is not None else None,
            "threshold": threshold}
    sup_passed = None if slope is None else bool(slope > 0)
    sup = {"name": sup_name, "value": slope, "passed": sup_passed}

    if n_cases < 30 or n_days < 20:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main,
            "supporting_check": sup,
            "counts": counts,
            "decided_by": f"The plan's minimum of 30 grid cases with a forecast below 0 over at least 20 distinct days is not reached ({n_cases} cases, {n_days} days).",
            "reading": reading,
        }

    if t is not None and value is not None and value > 0 and t >= 2 and sup_passed is True:
        status = "confirmed"
        decided = "The weighted mean flipped excess return is above 0 with t >= 2 and the supporting slope is above 0."
    elif t is not None and t <= -2:
        status = "rejected"
        decided = "The weighted mean flipped excess return has t <= -2: the coin rebounds relative to its drift after the fall."
    else:
        status = "inconclusive"
        if t is not None and t >= 2:
            decided = "t >= 2 but the supporting slope is at or below 0 (or not computable), which the plan calls inconclusive."
        else:
            decided = "The t of the weighted mean flipped excess return lies between -2 and 2 (or is not computable), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
