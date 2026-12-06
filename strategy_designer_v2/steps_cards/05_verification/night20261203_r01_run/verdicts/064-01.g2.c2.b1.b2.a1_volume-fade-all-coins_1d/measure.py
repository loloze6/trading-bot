import json
import numpy as np
import pandas as pd

H = 40
COMP = "vol_growth"


def _raw_from_components(df):
    """Raw value of vol_growth (last_history_value), NaN where not recorded."""
    col = f"debug_info.components.{COMP}.last_history_value"
    if col in df.columns:
        return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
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


def _raw_from_prices(df):
    """ln(mean volume of last 30 bars / mean volume of the 30 bars before them), inside the window."""
    v = pd.to_numeric(df["volume"], errors="coerce")
    recent = v.rolling(30, min_periods=30).mean()
    prior = v.shift(30).rolling(30, min_periods=30).mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.log(recent / prior)
    return r.replace([np.inf, -np.inf], np.nan).to_numpy(dtype=float)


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
            raw = _raw_from_components(df)
            miss = np.isnan(raw)
            if miss.any():
                rp = _raw_from_prices(df)
                raw = np.where(miss, rp, raw)
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            agree = active & np.isfinite(raw) & (raw > 0) & (f < 0)
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "|forecast|-weighted mean short-direction 40-bar excess return"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("fewer than 90% of active bars (forecast != 0) are bars where the 30-day volume grew "
                           "(raw log ratio > 0) with a short forecast, as the Fidelity's situation and side require"
                           if n_active > 0 else "no active bar: the config never takes the plan's short"),
            "reading": "The situation is a raw log volume ratio above 0 and the side short; regime not checked here.",
        }

    # ---------- 2. criterion ----------
    # coin drift: mean 40-bar return on the non-overlapping grid of all its windows
    drift = {}
    grids = {}
    for coin, wins in bars.items():
        rets = []
        rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df) - H, H):
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                rets.append(r)
                rows.append((r, f[i], ts.iloc[i].strftime("%Y-%m-%d")))
        if rets:
            drift[coin] = float(np.mean(rets))
            grids[coin] = rows

    x_list, w_list, day_list = [], [], []
    for coin, rows in grids.items():
        d = drift[coin]
        for r, fc, day in rows:
            if np.isfinite(fc) and fc < 0:
                x_list.append(-(r - d))
                w_list.append(abs(fc))
                day_list.append(day)

    x = np.array(x_list, dtype=float)
    wt = np.array(w_list, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(day_list)))
    counts = {"cases": n_cases, "distinct days": n_days}
    reading = ("Cases are grid bars (positions 0, 40, 80... of each window with a full 40-bar return inside it) "
               "with forecast < 0, the drift is the coin's mean 40-bar grid return over all its windows, and the t "
               "is the weighted mean over its day-clustered standard error (weighted deviations summed per day, "
               "G/(G-1) correction); the plan's minimum counts are reported as not observable.")

    if n_cases < 30 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "OLS slope of excess return on |forecast| > 0", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "the plan's minimum of 30 cases on at least 30 distinct days is not reached",
            "reading": reading,
        }

    sw = wt.sum()
    m = float((wt * x).sum() / sw)
    dev = wt * (x - m)
    days = pd.Series(dev).groupby(pd.Series(day_list)).sum().to_numpy()
    G = len(days)
    var = (days ** 2).sum() * (G / (G - 1.0)) / (sw ** 2) if G > 1 else np.nan
    se = float(np.sqrt(var)) if np.isfinite(var) else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else float("nan")

    if np.var(wt) > 0:
        slope = float(np.polyfit(wt, x, 1)[0])
    else:
        slope = float("nan")
    slope_ok = bool(np.isfinite(slope) and slope > 0)

    if np.isfinite(t) and m > 0 and t >= 2 and slope_ok:
        status = "confirmed"
        decided = "the weighted mean is above 0 with a t of 2 or more, and the slope is above 0 (confirm rule)"
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "the weighted mean is below 0 with a t of -2 or less (reject rule)"
    elif np.isfinite(t) and m > 0 and t >= 2 and not slope_ok:
        status = "inconclusive"
        decided = "a confirming mean whose slope is not above 0 is inconclusive"
    else:
        status = "inconclusive"
        decided = "the t lies between -2 and 2, which the plan calls inconclusive"

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": m,
            "statistic": {"name": "t of the weighted mean, cases of one day taken together",
                          "value": t if np.isfinite(t) else None},
            "threshold": threshold,
        },
        "supporting_check": {"name": "OLS slope of excess return on |forecast| > 0",
                             "value": slope if np.isfinite(slope) else None,
                             "passed": slope_ok},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
