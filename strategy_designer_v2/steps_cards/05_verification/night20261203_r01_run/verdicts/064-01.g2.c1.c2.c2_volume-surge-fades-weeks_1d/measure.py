import json
import numpy as np
import pandas as pd
from scipy import stats


H = 20
COMP = "vol_change"
MIN_DAYS = 30


def _raw_component(df):
    """Recorded raw value of vol_change (last_history_value); NaN where not recorded."""
    flat = f"debug_info.components.{COMP}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict) and c.get("last_history_value") is not None:
                    try:
                        out[i] = float(c["last_history_value"])
                    except Exception:
                        pass
    return out


def _recomputed(df):
    """ln(mean vol t-29..t / mean vol t-59..t-30), inside the window only."""
    v = pd.to_numeric(df["volume"], errors="coerce")
    recent = v.rolling(30, min_periods=30).mean()
    prior = v.shift(30).rolling(30, min_periods=30).mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.log(recent / prior)
    r = r.replace([np.inf, -np.inf], np.nan)
    return r.to_numpy(dtype=float)


def _clustered_t(values, days):
    values = np.asarray(values, float)
    n = len(values)
    if n < 2:
        return np.nan
    m = values.mean()
    dev = pd.Series(values - m).groupby(np.asarray(days)).sum().to_numpy()
    g = len(dev)
    if g < 2:
        return np.nan
    var = (dev ** 2).sum() * g / (g - 1) / (n ** 2)
    if var <= 0:
        return np.nan
    return float(m / np.sqrt(var))


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            rec = _recomputed(df)
            raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(f) & (f != 0)
            ok = active & np.isfinite(raw)
            n_active += int(ok.sum())
            # expected side: short when volume grew (raw > 0), long when it shrank (raw < 0)
            n_agree += int((ok & (np.sign(f) == -np.sign(raw)) & (raw != 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean of forecast/10 x (20-bar return - coin mean 20-bar return) on non-overlapping grid cases"
    threshold = "confirm t >= 2 with Spearman > 0; reject t <= -2; at least 30 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("Fewer than 90% of active bars have a forecast sign opposite to the sign of the 30-day "
                           "log volume change (short on volume growth, long on volume shrinkage)"
                           if n_active > 0 else "No active bar with a raw volume-change value to check"),
            "reading": "Raw volume change read from last_history_value, recomputed from volume where not recorded; "
                       "active bars without any value are left out of the agreement share.",
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array([""] * len(df))
            ra = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else np.array([""] * len(df))
            for i in range(0, len(df) - H, H):
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                grid_rets.append(r)
                if np.isfinite(f[i]) and f[i] != 0:
                    coin_cases.append({
                        "coin": coin, "f": f[i], "r": r,
                        "day": ts.iloc[i].floor("D"),
                        "in_regime": (rt[i] == "rising") and (ra[i] == "agitated"),
                    })
        if grid_rets and coin_cases:
            mu = float(np.mean(grid_rets))
            for c in coin_cases:
                c["excess"] = c["r"] - mu
                c["value"] = c["f"] / 10.0 * c["excess"]
                case_rows.append(c)

    n_cases = len(case_rows)
    days_in_regime = len({c["day"] for c in case_rows if c["in_regime"]})
    counts = {"cases": n_cases, "independent cases (distinct days) in regime": days_in_regime}

    mean_val = t_val = rho = None
    if n_cases > 0:
        vals = np.array([c["value"] for c in case_rows])
        days = [c["day"] for c in case_rows]
        mean_val = float(vals.mean())
        tv = _clustered_t(vals, days)
        t_val = None if not np.isfinite(tv) else float(tv)
        if n_cases >= 3:
            fs = np.array([c["f"] for c in case_rows])
            ex = np.array([c["excess"] for c in case_rows])
            rr = stats.spearmanr(fs, ex).correlation
            rho = None if rr is None or not np.isfinite(rr) else float(rr)

    rho_pass = None if rho is None else bool(rho > 0)

    if days_in_regime < MIN_DAYS:
        status = "not observable"
        decided = f"Only {days_in_regime} distinct days of cases inside the regime, below the plan's minimum of 30."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the main measure could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and rho_pass:
        status = "confirmed"
        decided = "The main measure has t >= 2 and the Spearman rank correlation is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The main measure has t <= -2: larger volume growth was followed by higher returns."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the rank correlation is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t is strictly between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "Spearman(forecast, excess 20-bar return) > 0", "value": rho, "passed": rho_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are grid bars (positions 0, 20, 40, ... of each window, with a full 20-bar return inside "
                    "the window) where forecast != 0; the coin's mean 20-bar return is taken over all grid bars of all "
                    "its windows; the minimum of 30 counts distinct days of cases whose regime columns read rising "
                    "and agitated; t uses deviations summed per day."),
    }
