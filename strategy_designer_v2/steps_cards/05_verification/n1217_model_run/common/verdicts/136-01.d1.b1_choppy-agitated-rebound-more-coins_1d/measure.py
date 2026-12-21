import json
import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "scaled_fall"
HORIZON = 2
MIN_CASES = 100
T_CONFIRM = 2.0
T_REJECT = -2.0


def _component_raw(df):
    """Raw value (last_history_value) of the scaled_fall component, NaN where not recorded."""
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
    out = []
    col = df["debug_info.components"] if "debug_info.components" in df.columns else None
    for i in range(len(df)):
        v = np.nan
        if col is not None:
            d = col.iloc[i]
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
                    try:
                        x = c.get("last_history_value")
                        v = float(x) if x is not None else np.nan
                    except Exception:
                        v = np.nan
        out.append(v)
    return pd.Series(out, dtype=float)


def _price_scaled_return(close):
    """Recompute: day's return / std of the last 20 daily returns (day's own included)."""
    r = close.pct_change()
    sd = r.rolling(20, min_periods=20).std(ddof=1)
    return r / sd


def measure(bars):
    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            raw = _component_raw(d)
            # Fallback when not recorded: the component recomputed from prices.
            recomputed = _price_scaled_return(close)
            raw = raw.where(raw.notna(), recomputed)
            day_ret = close.pct_change()
            for i in range(len(d)):
                f = fc.iloc[i]
                if pd.isna(f) or f == 0:
                    continue
                n_active += 1
                rv = raw.iloc[i]
                if pd.isna(rv):
                    rv = day_ret.iloc[i]
                is_fall = (not pd.isna(rv)) and rv < 0
                if is_fall and f > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "OLS slope of next-2-bar excess return on forecast, choppy agitated grid bars, pooled"
    threshold = "slope t >= 2 with the check passing confirms; slope t <= -2 rejects"
    check_name = "mean next-2-bar excess return on regime grid bars with forecast > 0, above 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars on a fall, long": int(n_agree)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are one-day falls "
                           "(negative scaled return) with a long forecast, under the 90% required: the config "
                           "does not trade the plan's situation on its side."),
            "reading": "The situation check is a negative raw scaled_fall value (a one-day fall) with a positive "
                       "forecast; the regime is left to the record's regime columns.",
        }

    # ---------- 2. Criterion ----------
    xs, ys_raw, coins_list = [], [], []
    coin_means = {}
    for coin, wins in bars.items():
        all_r = []
        rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            rt = d["regime_trend"].astype(str).str.lower().values
            ra = d["regime_agitation"].astype(str).str.lower().values
            n = len(d)
            for i in range(0, n, HORIZON):
                if i + HORIZON >= n:
                    break
                c0, c1 = close[i], close[i + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_r.append(r)
                if rt[i] == "choppy" and ra[i] == "agitated" and np.isfinite(fc[i]):
                    rows.append((float(fc[i]), r))
        if len(all_r) == 0:
            continue
        m = float(np.mean(all_r))
        coin_means[coin] = m
        for f, r in rows:
            xs.append(f)
            ys_raw.append(r - m)
            coins_list.append(coin)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys_raw, dtype=float)
    n_grid = int(len(x))
    pos = x > 0
    n_pos = int(pos.sum())

    slope = None
    t_slope = None
    if n_grid >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr and np.isfinite(lr.stderr) and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    mean_pos = float(np.mean(y[pos])) if n_pos > 0 else None
    check_passed = (mean_pos > 0) if mean_pos is not None else None

    counts = {
        "independent grid cases with forecast above 0 in the regime": n_pos,
        "choppy agitated grid bars": n_grid,
    }
    reading = ("The slope is an OLS fit with intercept of the excess 2-bar return on the forecast over every "
               "choppy agitated grid bar (forecast 0 included), the coin's mean 2-bar return taken over all its "
               "windows' grid bars in every regime, and the plan's 'fewer than 100 cases' is applied as the "
               "minimum count (not observable).")

    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}
    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold}
    sup = {"name": check_name, "value": mean_pos, "passed": check_passed}

    if n_pos < MIN_CASES:
        status = "not observable"
        decided = (f"Only {n_pos} independent grid cases with forecast above 0 in the choppy agitated regime, "
                   f"under the plan's minimum of {MIN_CASES}.")
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= T_CONFIRM and check_passed:
        status = "confirmed"
        decided = (f"The slope's t is {t_slope:.2f} (2 or more) and the mean excess return after scaled falls "
                   f"is above 0: the confirm rule.")
    elif t_slope >= T_CONFIRM:
        status = "inconclusive"
        decided = (f"The slope's t is {t_slope:.2f} (2 or more) but the mean excess return after scaled falls "
                   f"is not above 0: inconclusive by the plan's rule.")
    elif t_slope <= T_REJECT:
        status = "rejected"
        decided = (f"The slope's t is {t_slope:.2f} (-2 or less): deeper scaled falls are followed by smaller "
                   f"2-bar moves, the reject rule.")
    else:
        status = "inconclusive"
        decided = f"The slope's t is {t_slope:.2f}, between -2 and 2: inconclusive by the plan's rule."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
