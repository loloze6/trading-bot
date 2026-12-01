import json
import math

import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "scaled_rise"
H = 3
BAND = 2.0
MIN_POS_GRID_CASES = 100


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, str):
        try:
            d = json.loads(val)
            return d if isinstance(d, dict) else None
        except Exception:
            return None
    return None


def _raw_component(df):
    """Raw value (last_history_value) of the component, NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = _parse_components(v)
            if not d:
                continue
            c = d.get(COMP_ID)
            if isinstance(c, dict) and "last_history_value" in c:
                try:
                    x = c["last_history_value"]
                    out[i] = float(x) if x is not None else np.nan
                except Exception:
                    pass
    return out


def _fwd(close, i):
    if i + H < len(close) and close[i] > 0 and np.isfinite(close[i]) and np.isfinite(close[i + H]):
        return close[i + H] / close[i] - 1.0
    return np.nan


def measure(bars):
    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            # fallback where the component is not recorded: sign of the 3-bar return in the window
            ret3 = np.full(len(df), np.nan)
            if len(df) > H:
                ret3[H:] = close[H:] / close[:-H] - 1.0
            raw_sign_src = np.where(np.isfinite(raw), raw, ret3)
            active = np.isfinite(fc) & (fc != 0)
            situation = np.isfinite(raw_sign_src) & (raw_sign_src > 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "OLS slope of excess 3-bar forward return on forecast (rising-regime grid bars)"
    main_thr = "confirm: slope > 0 with t >= 2 (and mean strength > 0); reject: slope < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are bars after a positive scaled "
                          "3-day rise with a long forecast, as the Fidelity's situation and long side require.",
            "reading": "Situation taken as a positive raw scaled_rise value (3-bar return where not recorded), side long.",
        }

    # ---------------- 2. criterion ----------------
    xs, ys = [], []
    strengths, unusuals = [], []
    for coin in sorted(bars):
        wins = bars[coin]
        # coin's normal drift and usual move: non-overlapping 3-bar grid over all windows
        all_r = []
        for w in sorted(wins):
            close = pd.to_numeric(wins[w]["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(close), H):
                r = _fwd(close, i)
                if np.isfinite(r):
                    all_r.append(r)
        if len(all_r) < 2:
            continue
        drift = float(np.mean(all_r))
        usual = float(np.std(all_r, ddof=1))

        for w in sorted(wins):
            df = wins[w].reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else \
                np.array([""] * len(df))

            # main measure: grid bars inside the rising regime, forecast-0 included
            for i in range(0, len(df), H):
                if trend[i] != "rising" or not np.isfinite(fc[i]):
                    continue
                r = _fwd(close, i)
                if not np.isfinite(r):
                    continue
                xs.append(fc[i])
                ys.append(r - drift)

            # supporting check: workflow cases (long bets, one per grid cell)
            ref = 0.0
            seen_cells = set()
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND:
                    ref = f
                    cell = i // H
                    if cell in seen_cells:
                        continue
                    seen_cells.add(cell)
                    r = _fwd(close, i)
                    if not np.isfinite(r):
                        continue
                    u = r - drift
                    unusuals.append(u)
                    if usual > 0:
                        strengths.append(u / usual)
                else:
                    ref = min(ref, f)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_grid = int(len(x))
    n_pos = int((x > 0).sum())

    slope, tval = None, None
    if n_grid >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        tval = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    mean_strength = float(np.mean(strengths)) if strengths else None
    support_pass = (mean_strength is not None and mean_strength > 0)

    counts = {
        "grid cases with forecast > 0 (pooled)": n_pos,
        "grid cases in rising regime (all, incl. forecast 0)": n_grid,
        "supporting cases (bets)": int(len(strengths)),
    }

    if n_pos < MIN_POS_GRID_CASES:
        status = "not observable"
        decided = "Fewer than 100 grid cases with forecast > 0 pooled over coins and windows (%d)." % n_pos
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2 and support_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the mean unusual move (strength) of the cases is above 0."
    elif slope > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the mean unusual move of the cases is not above 0."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "mean strength (unusual move / usual 3-bar move) of long cases",
            "value": mean_strength,
            "passed": (support_pass if mean_strength is not None else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": "The rising profile is read as regime_trend == 'rising' on the grid bar, the excess is the forward "
                   "return minus the coin's mean non-overlapping 3-bar grid return over all windows, the slope's t is "
                   "the OLS t with intercept, the supporting cases are the workflow's bets (forecast rise >= 2, first "
                   "per 3-bar grid cell) on all bars without a regime filter, and the plan's minimum of 100 grid cases "
                   "with forecast > 0 counts rising-regime grid bars with forecast > 0 and yields 'not observable' when unmet.",
    }
