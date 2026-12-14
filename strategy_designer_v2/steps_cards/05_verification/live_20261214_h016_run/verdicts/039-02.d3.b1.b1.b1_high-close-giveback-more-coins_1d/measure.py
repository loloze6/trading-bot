import json
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "close_above_mid"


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
    """Raw value of the config's component (last_history_value); recomputed from prices where not recorded."""
    n = len(df)
    raw = pd.Series(np.nan, index=df.index, dtype=float)
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        raw = pd.to_numeric(df[flat], errors="coerce").astype(float)
    elif "debug_info.components" in df.columns:
        vals = []
        for v in df["debug_info.components"].values:
            d = _parse_components(v)
            x = np.nan
            if d is not None:
                c = d.get(COMP_ID)
                if isinstance(c, dict):
                    x = c.get("last_history_value", np.nan)
                elif COMP_ID + ".last_history_value" in d:
                    x = d.get(COMP_ID + ".last_history_value")
            try:
                x = float(x)
            except Exception:
                x = np.nan
            vals.append(x)
        raw = pd.Series(vals, index=df.index, dtype=float)
    # recompute from prices where not recorded: distance of close above mid-range, in % of close
    close = pd.to_numeric(df["close"], errors="coerce").astype(float)
    high = pd.to_numeric(df["high"], errors="coerce").astype(float)
    low = pd.to_numeric(df["low"], errors="coerce").astype(float)
    recomputed = (close - (high + low) / 2.0) / close * 100.0
    raw = raw.where(raw.notna(), recomputed)
    return raw


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    coin_frames = {}
    for coin in sorted(bars.keys()):
        frames = []
        for w in sorted(bars[coin].keys(), key=lambda s: (len(str(s)), str(s))):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            if "timestamp" in df.columns:
                df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _raw_component(df)
            active = fc.notna() & (fc != 0)
            agree = active & (raw > 0) & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            nxt = close.shift(-1) / close - 1.0  # inside the window only
            out = pd.DataFrame({
                "forecast": fc,
                "ret": nxt,
                "pos": pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").astype(float),
                "trend": df["regime_trend"].astype(str).str.lower(),
                "agit": df["regime_agitation"].astype(str).str.lower(),
            })
            frames.append(out)
        if frames:
            coin_frames[coin] = pd.concat(frames, ignore_index=True)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of next-day excess return on forecast (bars in regime, forecast < 0)"
    threshold = "confirm: slope t >= 2 with supporting check passed and >= 100 cases; reject: slope t <= -2 with >= 100 cases"
    reading = ("Situation bars are those whose raw component value (close above mid-range, recomputed from prices "
               "where not recorded) is > 0 with a short forecast; cases are pooled over all coins and windows, one per "
               "bar in regime_trend 'choppy' and regime_agitation 'agitated' with forecast < 0 and a next close in the "
               "same window; each coin's mean daily return is over all its 1-bar returns in all windows; the slope t is "
               "the ordinary OLS t; a count below 100 is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "cases": None},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are short bars with the close above the "
                           "middle of the day's range (agreement %s)." %
                           ("n/a: no active bars" if agreement is None else f"{agreement:.3f}")),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, gains = [], [], []
    for coin, d in coin_frames.items():
        mu = d["ret"].dropna().mean()
        if not np.isfinite(mu):
            continue
        sel = d[(d["trend"] == "choppy") & (d["agit"] == "agitated") & (d["forecast"] < 0)]
        sel = sel.dropna(subset=["forecast", "ret"])
        ex = sel["ret"] - mu
        xs.extend(sel["forecast"].tolist())
        ys.extend(ex.tolist())
        g = (sel["pos"] * ex).dropna()
        gains.extend(g.tolist())

    n_cases = len(xs)
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)

    slope, t_val = None, None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t_val = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    gain_mean = float(np.mean(gains)) if len(gains) > 0 else None
    sup_pass = None if gain_mean is None else bool(gain_mean > 0)

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} cases in the regime with a forecast below 0, under the plan's minimum of 100."
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither rule is met."
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = f"Slope t {t_val:.2f} >= 2, mean timing gain above 0, and {n_cases} >= 100 cases: the confirm rule."
    elif t_val <= -2:
        status = "rejected"
        decided = f"Slope t {t_val:.2f} <= -2 with {n_cases} >= 100 cases: the reject rule."
    elif t_val >= 2:
        status = "inconclusive"
        decided = f"Slope t {t_val:.2f} >= 2 but the supporting check fails: inconclusive by the plan's rule."
    else:
        status = "inconclusive"
        decided = f"Slope t {t_val:.2f} lies between -2 and 2: inconclusive by the plan's rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_val is None else {"name": "OLS slope t", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean timing gain: position x (next-day return - coin mean daily return) > 0",
            "value": gain_mean,
            "passed": sup_pass,
        },
        "counts": {"cases in the regime with a nonzero forecast": int(n_cases)},
        "decided_by": decided,
        "reading": reading,
    }
