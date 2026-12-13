import json
import math

import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "fall_concentration"
HORIZON = 5
LOOKBACK = 10
MIN_CASES = 60
T_CONFIRM = 2.0
T_REJECT = -2.0


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, str):
        try:
            d = json.loads(val)
            return d if isinstance(d, dict) else None
        except Exception:
            try:
                import ast
                d = ast.literal_eval(val)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
    return None


def _raw_component(df):
    """Raw value (last_history_value) of the fall-concentration component, NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float).values
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].values):
            d = _parse_components(v)
            if not d:
                continue
            c = d.get(COMP_ID)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    out[i] = float(x) if x is not None else np.nan
                except Exception:
                    pass
    return out


def _price_share(close):
    """Fallback from prices: share of the 10-day net fall carried by the two largest daily drops; 0 if no fall."""
    n = len(close)
    out = np.full(n, np.nan)
    for t in range(LOOKBACK, n):
        seg = close[t - LOOKBACK:t + 1]
        if np.any(~np.isfinite(seg)) or np.any(seg <= 0):
            continue
        net_fall = seg[0] - seg[-1]
        if net_fall <= 0:
            out[t] = 0.0
            continue
        drops = -np.diff(seg)
        drops = drops[drops > 0]
        top2 = np.sort(drops)[::-1][:2].sum()
        out[t] = top2 / net_fall
    return out


def _ols_slope_t(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    n = len(x)
    if n < 3 or np.var(x) == 0:
        return None, None
    res = stats.linregress(x, y)
    if res.stderr is None or not np.isfinite(res.stderr) or res.stderr == 0:
        return float(res.slope), None
    return float(res.slope), float(res.slope / res.stderr)


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    coin_frames = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            coin_frames.setdefault(coin, {})[w] = df
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            raw = _raw_component(df)
            missing = ~np.isfinite(raw)
            if missing.any():
                fb = _price_share(close)
                raw = np.where(missing, fb, raw)
            prev = pd.Series(close).shift(LOOKBACK).values
            fell = np.where(np.isfinite(prev), close < prev, True)  # price check where computable in-window
            situation = np.isfinite(raw) & (raw > 0) & fell
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "t of the OLS slope of excess 5-day return on forecast (regime grid, forecast > 0)"
    main_thr = "confirm if slope t >= +2 (with supporting check), reject if slope t <= -2, else inconclusive; at least 60 cases"
    reading = ("Top third = cases whose forecast is at or above the 2/3 quantile of the forecasts of the regime grid cases "
               "with forecast > 0; the coin's mean 5-day return is taken on the non-overlapping grid of all its windows; "
               "the plan's 'fewer than 60 cases' rule is reported as not observable, per the workflow's minimum-count rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of a 10-day net fall with a "
                           "positive top-2 share of the fall, as the Fidelity's situation and long side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []  # coin, ret, forecast, in_regime
    for coin, wins in coin_frames.items():
        for w, df in wins.items():
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            rt = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array([""] * len(df))
            ra = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else np.array([""] * len(df))
            for t in range(0, len(df), HORIZON):
                if t + HORIZON >= len(df):
                    break
                c0, c1 = close[t], close[t + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                rows.append({
                    "coin": coin,
                    "ret": c1 / c0 - 1.0,
                    "fc": fc[t],
                    "reg": (rt[t] == "falling") and (ra[t] == "agitated"),
                })
    grid = pd.DataFrame(rows, columns=["coin", "ret", "fc", "reg"])
    if len(grid):
        coin_mean = grid.groupby("coin")["ret"].mean()
        grid["excess"] = grid["ret"] - grid["coin"].map(coin_mean)
    else:
        grid["excess"] = []

    reg = grid[grid["reg"] == True]
    cases = reg[np.isfinite(reg["fc"]) & (reg["fc"] > 0)]
    n_cases = int(len(cases))
    n_reg = int(len(reg))

    slope, t_slope = (None, None)
    if n_cases >= 3:
        slope, t_slope = _ols_slope_t(cases["fc"].values, cases["excess"].values)

    sup_val = None
    sup_pass = None
    n_top = 0
    if n_cases > 0 and n_reg > 0:
        q = float(np.quantile(cases["fc"].values, 2.0 / 3.0))
        top = cases[cases["fc"] >= q]
        n_top = int(len(top))
        sup_val = float(top["excess"].mean() - reg["excess"].mean())
        sup_pass = bool(sup_val > 0)

    counts = {
        "grid cases with a forecast above 0": n_cases,
        "regime grid points": n_reg,
        "top-third cases": n_top,
    }

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 60 regime grid cases with a forecast above 0 (%d), so the plan's minimum count is not reached." % n_cases
    elif t_slope is None or not np.isfinite(t_slope):
        status = "inconclusive"
        decided = "The slope t could not be computed (no variation in the forecast), so neither confirm nor reject is met."
    elif t_slope >= T_CONFIRM and sup_pass:
        status = "confirmed"
        decided = "Slope t >= +2 and the top third's mean excess return beats the all-regime-points mean: the confirm rule."
    elif t_slope >= T_CONFIRM:
        status = "inconclusive"
        decided = "Slope t >= +2 but the top third does not beat the regime's mean: the plan's inconclusive rule."
    elif t_slope <= T_REJECT:
        status = "rejected"
        decided = "Slope t <= -2: more concentrated falls are followed by smaller 5-day returns, the reject rule."
    else:
        status = "inconclusive"
        decided = "Slope t between -2 and +2: the plan's inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": None if slope is None else float(slope),
            "statistic": None if t_slope is None or not np.isfinite(t_slope) else {"name": "OLS slope t", "value": float(t_slope)},
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "top-third mean excess 5-day return minus all regime grid points' mean (> 0)",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
