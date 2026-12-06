import json
import numpy as np
import pandas as pd
from scipy import stats


def _raw_component(df, comp_id="low_close"):
    """Raw value of the config's component (last_history_value), per bar.
    Falls back to the prices where it is not recorded (Donchian position, period 1, high_low, bar t included)."""
    n = len(df)
    raw = pd.Series(np.nan, index=df.index, dtype=float)
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        raw = pd.to_numeric(df[flat], errors="coerce")
    elif "debug_info.components" in df.columns:
        vals = []
        for v in df["debug_info.components"].tolist():
            x = np.nan
            try:
                d = v
                if isinstance(d, str):
                    d = json.loads(d)
                if isinstance(d, dict):
                    c = d.get(comp_id)
                    if isinstance(c, str):
                        c = json.loads(c)
                    if isinstance(c, dict):
                        lv = c.get("last_history_value")
                        if lv is not None:
                            x = float(lv)
            except Exception:
                x = np.nan
            vals.append(x)
        raw = pd.Series(vals, index=df.index, dtype=float)
    # recompute from prices where missing: position of close in the day's range, +1 at high, 0 mid, -1 low
    h = pd.to_numeric(df["high"], errors="coerce")
    l = pd.to_numeric(df["low"], errors="coerce")
    c = pd.to_numeric(df["close"], errors="coerce")
    half = (h - l) / 2.0
    mid = (h + l) / 2.0
    recomputed = pd.Series(np.where(half > 0, (c - mid) / half.where(half > 0, np.nan), 0.0),
                           index=df.index, dtype=float)
    raw = raw.where(raw.notna(), recomputed)
    return raw


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = []
    coin_means = {}
    for coin, wins in bars.items():
        all_rets = []
        coin_frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            if "timestamp" in df.columns:
                df = df.sort_values("timestamp")
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_component(df)

            active = fc.notna() & (fc != 0)
            situation = raw < 0  # close below mid-range of the day's high-low
            agree = active & situation & (fc > 0)  # expected side: long (a rise)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

            ret = close.shift(-1) / close - 1.0  # inside this window only
            all_rets.append(ret.dropna())
            sub = pd.DataFrame({
                "coin": coin,
                "window": w,
                "forecast": fc,
                "ret": ret,
                "trend": df["regime_trend"].astype(str).str.strip().str.lower(),
                "agit": df["regime_agitation"].astype(str).str.strip().str.lower(),
            })
            coin_frames.append(sub)
        if all_rets:
            r = pd.concat(all_rets)
            coin_means[coin] = float(r.mean()) if len(r) else np.nan
        for sub in coin_frames:
            frames.append(sub)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation on the long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with the close below "
                           "the middle of the day's high-low range, as the plan's situation requires."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    if frames:
        data = pd.concat(frames, ignore_index=True)
    else:
        data = pd.DataFrame(columns=["coin", "window", "forecast", "ret", "trend", "agit"])
    data["coin_mean"] = data["coin"].map(coin_means)
    data["excess"] = data["ret"] - data["coin_mean"]

    reg = data[(data["trend"] == "falling") & (data["agit"] == "agitated")]
    reg = reg[reg["excess"].notna() & reg["forecast"].notna()]

    n_reg = int(len(reg))
    pos = reg[reg["forecast"] > 0]
    zero = reg[reg["forecast"] == 0]
    n_pos = int(len(pos))
    n_zero = int(len(zero))

    slope = None
    t_slope = None
    if n_reg >= 3 and reg["forecast"].nunique() > 1:
        lr = stats.linregress(reg["forecast"].values.astype(float), reg["excess"].values.astype(float))
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    diff = None
    if n_pos > 0 and n_zero > 0:
        diff = float(pos["excess"].mean() - zero["excess"].mean())
    supp_passed = None if diff is None else bool(diff > 0)

    counts = {
        "regime bars": n_reg,
        "bars with forecast > 0": n_pos,
        "bars with forecast = 0": n_zero,
        "independent cases": n_reg,
    }

    main = {
        "name": "OLS slope of excess next-day return on forecast, falling agitated bars pooled",
        "value": slope,
        "statistic": None if t_slope is None else {"name": "t of the OLS slope", "value": t_slope},
        "threshold": "confirm if slope t >= 2 with supporting difference > 0; reject if slope t <= -2",
    }
    supporting = {
        "name": "mean excess next-day return, forecast > 0 minus forecast = 0",
        "value": diff,
        "passed": supp_passed,
    }

    reading = ("Excess return is the next-day close-to-close return inside the window minus the coin's mean 1-bar "
               "return over all its windows and bars, every regime bar is one non-overlapping case for the 1-bar "
               "horizon, and the plan's 'below that the result is inconclusive' minimum counts are applied as "
               "'not observable' as the workflow requires.")

    if n_reg < 150 or n_pos < 60:
        missing = []
        if n_reg < 150:
            missing.append(f"regime bars {n_reg} < 150")
        if n_pos < 60:
            missing.append(f"bars with forecast > 0 {n_pos} < 60")
        status = "not observable"
        decided = "Minimum count not reached: " + "; ".join(missing) + "."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and diff is not None and diff > 0:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting difference is above zero (confirm rule)."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting difference is at or below zero (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
