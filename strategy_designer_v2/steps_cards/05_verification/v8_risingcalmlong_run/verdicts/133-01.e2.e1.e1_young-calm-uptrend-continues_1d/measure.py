import json
import math

import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "calm_rise_youth"
H = 10
YOUTH_SPLIT = 0.4
MIN_CELLS = 30
MIN_GROUP = 10


def _parse_components(x):
    if isinstance(x, dict):
        return x
    if isinstance(x, str):
        try:
            v = json.loads(x)
            return v if isinstance(v, dict) else None
        except Exception:
            return None
    return None


def _component_series(df, cid, key):
    flat = f"debug_info.components.{cid}.{key}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
    out = []
    if "debug_info.components" in df.columns:
        for v in df["debug_info.components"].tolist():
            d = _parse_components(v)
            val = np.nan
            if d is not None and cid in d:
                c = d[cid]
                if isinstance(c, str):
                    c = _parse_components(c)
                if isinstance(c, dict) and key in c and c[key] is not None:
                    try:
                        val = float(c[key])
                    except Exception:
                        val = np.nan
            out.append(val)
    else:
        out = [np.nan] * len(df)
    return pd.Series(out, dtype=float)


def _f(x):
    if x is None:
        return None
    try:
        x = float(x)
    except Exception:
        return None
    if math.isnan(x) or math.isinf(x):
        return None
    return x


def measure(bars):
    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin in sorted(bars.keys()):
        prepared[coin] = {}
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True) if "timestamp" in df.columns else df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").reset_index(drop=True)
            raw = _component_series(df, COMP_ID, "last_history_value")
            prepared[coin][win] = (close, fc, raw)

            fc0 = fc.fillna(0.0)
            active = fc0 != 0
            # situation: youth reading > 0 <=> rising-calm stretch at least 14 days past entry; side long
            situation = raw.fillna(0.0) > 0
            agree = active & situation & (fc0 > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    main_name = "pooled OLS slope of excess 10-day return on forecast (forecast > 0 grid cells)"
    main_threshold = "confirm: slope > 0 with t >= 2 and supporting difference > 0; reject: slope < 0 with t <= -2"
    sup_name = "mean excess 10-day return, youth >= 0.4 minus youth < 0.4 (Welch t)"
    reading = ("Situation bars are those whose recorded youth reading (last_history_value) is above 0, on the long side; "
               "cells are bars at positions 0, 10, 20, ... of each window with a full 10 bars ahead in the window; the "
               "holding mean is the coin's mean 10-day return over all such cells of all its windows; the younger group is "
               "youth >= 0.4 (age up to 35 days past entry, weeks 2 to 5) and the older youth < 0.4; with no active bar "
               "the situation check passes vacuously.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _f(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation on the long side": int(n_agree)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are positive-forecast bars where the "
                           "calm-uptrend youth reading is above 0 (stretch at least 14 days past entry), below the 90 % needed."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []  # coin, ret, forecast, youth
    for coin, wins in prepared.items():
        coin_rets = []
        coin_cells = []
        for win, (close, fc, raw) in wins.items():
            n = len(close)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close.iloc[t], close.iloc[t + H]
                if pd.isna(c0) or pd.isna(c1) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                coin_cells.append((r, fc.iloc[t], raw.iloc[t]))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for r, f, y in coin_cells:
            if pd.notna(f) and f > 0:
                rows.append((coin, r - mu, float(f), float(y) if pd.notna(y) else np.nan))

    cells = pd.DataFrame(rows, columns=["coin", "excess", "forecast", "youth"])
    n_cells = int(len(cells))
    with_youth = cells.dropna(subset=["youth"])
    young = with_youth.loc[with_youth["youth"] >= YOUTH_SPLIT, "excess"].values
    old = with_youth.loc[with_youth["youth"] < YOUTH_SPLIT, "excess"].values
    n_young, n_old = int(len(young)), int(len(old))

    counts = {
        "independent grid cells with forecast above 0": n_cells,
        "younger group cells (youth >= 0.4)": n_young,
        "older group cells (youth < 0.4)": n_old,
    }

    slope = t_slope = None
    if n_cells >= 3 and cells["forecast"].nunique() > 1:
        lr = stats.linregress(cells["forecast"].values, cells["excess"].values)
        slope = _f(lr.slope)
        if lr.stderr and lr.stderr > 0:
            t_slope = _f(lr.slope / lr.stderr)

    diff = t_diff = None
    if n_young >= 1 and n_old >= 1:
        diff = _f(np.mean(young) - np.mean(old))
        if n_young >= 2 and n_old >= 2:
            tt = stats.ttest_ind(young, old, equal_var=False)
            t_diff = _f(tt.statistic)
    sup_passed = None if diff is None else bool(diff > 0)

    main = {
        "name": main_name,
        "value": slope,
        "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
        "threshold": main_threshold,
    }
    supporting = {"name": sup_name + ("" if t_diff is None else f"; Welch t = {t_diff:.3f}"),
                  "value": diff, "passed": sup_passed}

    if n_cells < MIN_CELLS or n_young < MIN_GROUP or n_old < MIN_GROUP:
        status = "not observable"
        decided = (f"Minimum cases not reached: {n_cells} cells with forecast above 0 (need 30), "
                   f"{n_young} younger and {n_old} older (need 10 each).")
    elif slope is None or t_slope is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t_slope >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "Confirm rule: the slope is positive with t >= 2 and the younger-minus-older difference is above 0."
        else:
            status = "inconclusive"
            decided = "Inconclusive rule: a positive slope with t >= 2 whose supporting difference is not above 0."
    elif slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "Reject rule: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": {"agreement": _f(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
