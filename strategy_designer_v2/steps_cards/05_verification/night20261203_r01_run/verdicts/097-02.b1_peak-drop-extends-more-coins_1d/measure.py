import json
import math

import numpy as np
import pandas as pd
from scipy import stats


def _component_values(df, comp_id="drop", field="last_history_value"):
    """Return a float Series of a component's recorded value (NaN where not recorded)."""
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float)

    out = np.full(len(df), np.nan, dtype=float)
    if "debug_info.components" not in df.columns:
        return pd.Series(out, index=df.index)

    col = df["debug_info.components"].tolist()
    for i, cell in enumerate(col):
        d = cell
        if d is None:
            continue
        if isinstance(d, float) and math.isnan(d):
            continue
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                continue
        if not isinstance(d, dict):
            continue
        c = d.get(comp_id)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                c = None
        if isinstance(c, dict) and field in c:
            try:
                v = c[field]
                out[i] = float(v) if v is not None else np.nan
            except Exception:
                pass
    return pd.Series(out, index=df.index)


def measure(bars):
    H = 10

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the close below its highest close of the past 5 days; expected side: short (a fall).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float)
            raw = _component_values(df, "drop", "last_history_value")
            max5 = close.rolling(5, min_periods=1).max()
            below_price = (close < max5 - 1e-12 * max5.abs())
            below_raw = raw.notna() & (raw.abs() > 0)
            situation = below_price | below_raw
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "pooled OLS slope of excess 10-bar return on raw drop (regime grid cases)"
    thr_words = "confirm if slope t <= -2 (with supporting check); reject if slope t >= +2; else inconclusive"
    reading = ("Situation bars are bars whose close is below the highest close of the last 5 bars of the window "
               "(or with a nonzero recorded raw drop), on the short side; grid cases are positions 0,10,20,... of "
               "each window in the rising agitated regime with a recorded raw drop and a 10-bar forward return "
               "inside the window (rows without the recorded drop are left out), the coin's mean is over all its "
               "grid returns in all windows, the regression uses all such cases with an intercept, the top third "
               "is the floor(n/3) cases with the largest drop, and the minimum count of 30 cases with drop above 0 "
               "gives 'not observable' when not reached.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a nonzero forecast are short bars where the close is "
                           "below its 5-day closing high, so the forecast does not do what the Fidelity's situation "
                           "and side state."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []  # (coin, fwd, drop, in_regime)
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).to_numpy()
            raw = _component_values(df, "drop", "last_history_value").to_numpy()
            trend = df["regime_trend"].astype(str).str.lower().to_numpy()
            agit = df["regime_agitation"].astype(str).str.lower().to_numpy()
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                fwd = c1 / c0 - 1.0
                in_reg = (trend[p] == "rising") and (agit[p] == "agitated")
                rows.append((coin, fwd, raw[p], in_reg))

    if rows:
        allg = pd.DataFrame(rows, columns=["coin", "fwd", "drop", "in_reg"])
    else:
        allg = pd.DataFrame(columns=["coin", "fwd", "drop", "in_reg"])
    coin_mean = allg.groupby("coin")["fwd"].mean() if len(allg) else pd.Series(dtype=float)

    cases = allg[allg["in_reg"].astype(bool)].copy() if len(allg) else allg.copy()
    cases = cases[pd.to_numeric(cases["drop"], errors="coerce").notna()].copy()
    cases["drop"] = cases["drop"].astype(float)
    cases["excess"] = cases["fwd"].astype(float) - cases["coin"].map(coin_mean).astype(float)
    cases = cases[np.isfinite(cases["excess"])]

    n_cases = int(len(cases))
    n_pos = int((cases["drop"] > 0).sum())
    n_top = int(n_cases // 3)

    counts = {
        "grid cases in the regime with a drop above 0": n_pos,
        "grid cases in the regime (regression)": n_cases,
        "top-third cases": n_top,
    }

    slope = None
    t_slope = None
    if n_cases >= 3 and cases["drop"].nunique() > 1:
        lr = stats.linregress(cases["drop"].to_numpy(), cases["excess"].to_numpy())
        slope = float(lr.slope)
        if lr.stderr is not None and lr.stderr > 0 and np.isfinite(lr.stderr):
            t_slope = float(lr.slope / lr.stderr)

    sup_val = None
    sup_pass = None
    if n_top >= 1:
        top = cases.sort_values("drop", ascending=False, kind="mergesort").head(n_top)
        sup_val = float(top["excess"].mean())
        sup_pass = bool(sup_val < 0)

    main = {
        "name": main_name,
        "value": slope,
        "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
        "threshold": thr_words,
    }
    supporting = {"name": "mean excess 10-bar return of top third by drop (< 0)",
                  "value": sup_val, "passed": sup_pass}

    if n_pos < 30:
        status = "not observable"
        decided = (f"Only {n_pos} grid cases in the regime with a drop above 0, fewer than the plan's minimum of 30.")
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope <= -2:
        if sup_pass:
            status = "confirmed"
            decided = ("The slope's t is -2 or less and the top third's mean excess return is below 0 (confirm rule).")
        else:
            status = "inconclusive"
            decided = ("The slope's t is -2 or less but the supporting check fails, which the plan calls inconclusive.")
    elif t_slope >= 2:
        status = "rejected"
        decided = "The slope's t is +2 or more: deeper drops are followed by higher excess returns (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and +2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
