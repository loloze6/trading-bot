import json
import math

import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "low_recency"
HORIZON = 5
PERIOD = 30
MAX_BARS = 30
MIN_PER_THIRD = 40
T_CONFIRM = 2.0
T_REJECT = -2.0


def _to_float(v):
    try:
        if v is None:
            return np.nan
        f = float(v)
        return f if np.isfinite(f) else np.nan
    except Exception:
        return np.nan


def _extract_raw(df):
    """Recorded raw value (last_history_value) of the low_recency component, NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float).reset_index(drop=True)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return pd.Series(out)
    col = df["debug_info.components"].tolist()
    for i, v in enumerate(col):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(COMP_ID)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                out[i] = _to_float(c.get("last_history_value"))
    return pd.Series(out)


def _recompute_raw(close):
    """BarsSinceLow(period 30, max_bars 30, close): 30 on a fresh 30-bar closing low, one less per bar after."""
    c = np.asarray(close, dtype=float)
    n = len(c)
    out = np.full(n, np.nan)
    for i in range(PERIOD - 1, n):
        w = c[i - PERIOD + 1: i + 1]
        if np.any(~np.isfinite(w)):
            continue
        m = np.min(w)
        last_pos = np.where(w == m)[0][-1]  # most recent occurrence of the low
        k = (PERIOD - 1) - last_pos
        out[i] = float(MAX_BARS - k)
    return out


def _raw_series(df):
    rec = _extract_raw(df).values.astype(float)
    rc = _recompute_raw(df["close"].values)
    return np.where(np.isfinite(rec), rec, rc)


def measure(bars):
    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            raw = _raw_series(df)
            active = np.isfinite(fc) & (fc != 0)
            situ = np.isfinite(raw) & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "Welch t of mean 5-day excess return, freshest-low third minus oldest-low third"
    threshold = "confirm t >= 2 with fresh-third mean excess > 0; reject t <= -2; at least 40 grid cases per third"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the forecast is never long on bars with a 30-day closing low to count from."
                           if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars with a defined days-since-30-day-closing-low value, as the Fidelity's situation requires."),
            "reading": "Situation = bars where the low_recency raw value (recorded, or recomputed from closes when not recorded) is positive, side long; regime left to the regime columns.",
        }

    # ---------------- 2. criterion ----------------
    rows = []
    coin_rets = {}
    for coin in sorted(bars.keys()):
        allr = []
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win].reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            raw = _raw_series(df)
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            ts = df["timestamp"].values
            for i in range(0, n, HORIZON):
                if i + HORIZON >= n:
                    break
                c0, c1 = close[i], close[i + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                if trend[i] == "falling" and agit[i] == "agitated" and np.isfinite(raw[i]):
                    rows.append((coin, str(win), str(ts[i]), r, raw[i]))
        coin_rets[coin] = float(np.mean(allr)) if allr else np.nan

    cases = pd.DataFrame(rows, columns=["coin", "win", "ts", "ret", "raw"])
    if len(cases):
        cases["excess"] = cases["ret"] - cases["coin"].map(coin_rets)
        cases = cases[np.isfinite(cases["excess"]) & np.isfinite(cases["raw"])]
        cases = cases.sort_values(["raw", "coin", "ts"], kind="mergesort").reset_index(drop=True)
    n_cases = int(len(cases))
    k = n_cases // 3
    old = cases.iloc[:k]["excess"].values if k > 0 else np.array([])
    fresh = cases.iloc[n_cases - k:]["excess"].values if k > 0 else np.array([])

    counts = {"grid cases in regime": n_cases,
              "fresh-low third cases": int(len(fresh)),
              "old-low third cases": int(len(old))}

    reading = ("Thirds are equal-count thirds (n//3 each) of the regime grid cases sorted by raw low_recency "
               "(ties broken by coin then timestamp), raw taken from the record or recomputed from closes where not recorded "
               "(latest occurrence of the 30-day low), the coin's mean over all its non-overlapping 5-bar grid returns of all windows is "
               "removed, and regime bars are those with regime_trend 'falling' and regime_agitation 'agitated'.")

    if len(fresh) < MIN_PER_THIRD or len(old) < MIN_PER_THIRD:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "fresh-low third mean 5-day excess return > 0", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "Fewer than 40 independent grid cases in a third, the plan's minimum count.",
            "reading": reading,
        }

    diff = float(np.mean(fresh) - np.mean(old))
    t = stats.ttest_ind(fresh, old, equal_var=False).statistic
    t = float(t) if t is not None and np.isfinite(t) else None
    fresh_mean = float(np.mean(fresh))
    sup_pass = fresh_mean > 0

    if t is None:
        status = "inconclusive"
        decided = "The Welch t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= T_CONFIRM and sup_pass:
        status = "confirmed"
        decided = "Confirm: the fresh-minus-old difference has t >= 2 and the fresh-low third's mean excess return is above 0."
    elif t <= T_REJECT:
        status = "rejected"
        decided = "Reject: the fresh-minus-old difference has t <= -2, rises grow as the low ages."
    elif t >= T_CONFIRM:
        status = "inconclusive"
        decided = "Inconclusive: t >= 2 while the fresh-low third's mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the fresh-minus-old t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": diff,
                         "statistic": {"name": "Welch t", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": "fresh-low third mean 5-day excess return > 0",
                             "value": fresh_mean, "passed": bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
