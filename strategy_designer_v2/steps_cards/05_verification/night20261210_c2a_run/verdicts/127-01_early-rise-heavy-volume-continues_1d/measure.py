import json
import numpy as np
import pandas as pd


def _to_dict(x):
    if isinstance(x, dict):
        return x
    if isinstance(x, str) and x.strip():
        try:
            v = json.loads(x)
            return v if isinstance(v, dict) else None
        except Exception:
            return None
    return None


def _component_raw(df, comp_id):
    """Raw value (last_history_value) of a strategy component, NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % comp_id
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, x in enumerate(df["debug_info.components"].to_numpy()):
            d = _to_dict(x)
            if not d:
                continue
            c = _to_dict(d.get(comp_id))
            if not c:
                continue
            v = c.get("last_history_value")
            try:
                out[i] = float(v)
            except (TypeError, ValueError):
                pass
    return out


def _day_keys(ts):
    s = pd.Series(ts)
    if pd.api.types.is_numeric_dtype(s):
        unit = "ms" if s.abs().max() > 1e11 else "s"
        t = pd.to_datetime(s, unit=unit, utc=True)
    else:
        t = pd.to_datetime(s, utc=True, errors="coerce")
    return t.dt.strftime("%Y-%m-%d").to_numpy()


def _clustered_t(x, days):
    x = np.asarray(x, dtype=float)
    n = len(x)
    if n < 2:
        return None, 0
    m = x.mean()
    dev = pd.Series(x - m).groupby(pd.Series(days)).sum()
    g = len(dev)
    if g < 2:
        return None, g
    var = (dev.to_numpy() ** 2).sum() / n ** 2 * g / (g - 1)
    if var <= 0:
        return None, g
    return float(m / np.sqrt(var)), g


def measure(bars):
    H = 5
    MIN_CASES = 30

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            vol = pd.to_numeric(df["volume"], errors="coerce").to_numpy(dtype=float)
            ratio = _component_raw(df, "volume")
            # fallback: recompute volume / mean of prior 30 bars' volume, inside the window
            prior = pd.Series(vol).shift(1).rolling(30, min_periods=30).mean().to_numpy()
            with np.errstate(divide="ignore", invalid="ignore"):
                recomputed = vol / prior
            ratio = np.where(np.isnan(ratio), recomputed, ratio)
            active = fc != 0
            situ = np.where(np.isnan(ratio), False, ratio > 1.0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean 5-bar excess return over the coin's mean 5-bar return, cells with forecast > 0"
    threshold = "confirm: mean > 0 with day-clustered t >= 2.0 and check passes; reject: mean < 0 with t <= -2.0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent cases (grid cells in the situation)": None},
            "decided_by": "Fewer than 90% of the active bars are long bars with volume above its prior 30-day mean "
                          "(the plan's situation), so the forecast does not do what the Fidelity says.",
            "reading": "Situation = raw volume ratio (prior 30-bar mean, current bar excluded) > 1 with a positive forecast; "
                       "the rising regime is left out of the check as instructed.",
        }

    # ---------- 2. criterion ----------
    rets, fcs, days = [], [], []
    for coin, wins in bars.items():
        coin_cells = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            dk = _day_keys(df["timestamp"])
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_cells.append(r)
                if fc[i] > 0:
                    coin_cases.append((r, fc[i], dk[i]))
        if not coin_cells:
            continue
        drift = float(np.mean(coin_cells))
        for r, f, d in coin_cases:
            rets.append(r - drift)
            fcs.append(float(f))
            days.append(d)

    n = len(rets)
    rets = np.asarray(rets, dtype=float)
    fcs = np.asarray(fcs, dtype=float)
    mean_ex = float(rets.mean()) if n > 0 else None
    t, n_days = _clustered_t(rets, days) if n > 0 else (None, 0)

    sup_val, sup_pass = None, None
    if n > 0:
        med = np.median(fcs)
        hi = rets[fcs >= med]
        lo = rets[fcs < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"independent cases (grid cells in the situation)": int(n), "days the cases fall on": int(n_days)}
    reading = ("Situation = raw volume ratio > 1 with a positive forecast (regime excluded from the check); "
               "coin's mean 5-bar return taken on the same non-overlapping grid over all its windows; t clusters cases by "
               "UTC day with a G/(G-1) correction; the median split puts cases equal to the median in the high group, and "
               "an empty low group counts as a failed check.")

    result = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_ex,
                         "statistic": ({"name": "t of the mean, cases of one day together", "value": t}
                                       if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess, forecast >= median minus below median", "value": sup_val,
                             "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n < MIN_CASES:
        result["status"] = "not observable"
        result["decided_by"] = "Only %d grid cells in the situation, below the plan's minimum of 30 independent cases." % n
        return result

    if t is not None and mean_ex > 0 and t >= 2.0 and sup_pass:
        result["status"] = "confirmed"
        result["decided_by"] = "Mean excess above 0 with t >= 2.0 and high-minus-low forecast difference above 0 (confirm rule)."
    elif t is not None and mean_ex < 0 and t <= -2.0:
        result["status"] = "rejected"
        result["decided_by"] = "Mean excess below 0 with t <= -2.0 (reject rule)."
    elif t is not None and mean_ex > 0 and t >= 2.0:
        result["status"] = "inconclusive"
        result["decided_by"] = "A confirming t with a failed supporting check (inconclusive rule)."
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "The t lies between -2.0 and 2.0 (inconclusive rule)."
    return result
