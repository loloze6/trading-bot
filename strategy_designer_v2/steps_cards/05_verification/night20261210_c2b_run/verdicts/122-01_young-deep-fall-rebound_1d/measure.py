import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "leg_speed"
    H = 5
    MIN_DAYS = 30

    def _parse_dc(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_dc(v)
                if d is None:
                    continue
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    per_coin = {}
    for coin, wins in bars.items():
        per_coin[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = raw_values(df)
            # fallback from prices where the raw value is not recorded:
            # close below its highest close of the last 90 bars (inside the window)
            rollmax = pd.Series(close).rolling(90, min_periods=1).max().to_numpy()
            price_sit = close < rollmax - 1e-12
            sit = np.where(np.isnan(raw), price_sit, raw > 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())
            per_coin[coin][w] = (df, close, fc)

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "forecast-weighted mean excess 5-bar return",
                             "value": None, "statistic": None,
                             "threshold": "positive with t >= 2 to confirm; negative with t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"distinct case days": 0, "cases": 0},
            "decided_by": "No bar has a non-zero forecast, so fewer than 30 distinct case days exist.",
            "reading": "With no active bar there is nothing to check or measure.",
        }

    agreement = n_agree / n_active
    passed = agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": None,
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of a close below "
                           "its 90-day closing high (positive raw leg-speed value), as the Fidelity's situation and "
                           "rise outcome require."),
            "reading": "The situation is taken as a positive raw leg-speed value (a fall below the 90-day closing high), on the long side.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in per_coin.items():
        grid_rets = []
        coin_cases = []
        for w, (df, close, fc) in wins.items():
            n = len(close)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if fc[t] > 0:
                    coin_cases.append((ts.iloc[t].strftime("%Y-%m-%d"), float(fc[t]), r))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for day, f, r in coin_cases:
            rows.append((day, f, r - drift))

    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)
    counts = {"distinct case days": int(n_days), "cases": int(n_cases)}

    threshold = "confirm: positive with t >= 2 (and upper-minus-lower > 0); reject: negative with t <= -2"
    reading = ("Cases are bars at positions 0,5,10,... of each window with forecast > 0 and a 5-bar return inside "
               "the window, the coin's drift is its mean 5-bar return on that grid over all its windows, the t of the "
               "weighted mean uses per-day sums of weight x (excess - weighted mean) with a G/(G-1) correction, a day is "
               "the bar's UTC date, and the halves are the top and bottom n//2 cases by forecast (the middle case left "
               "out when odd), compared by unweighted mean excess.")

    mm_name = "forecast-weighted mean excess 5-bar return"
    if n_days < MIN_DAYS:
        value = None
        stat = None
        if n_cases > 0:
            f = np.array([r[1] for r in rows]); x = np.array([r[2] for r in rows])
            value = float(np.sum(f * x) / np.sum(f))
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": mm_name, "value": value, "statistic": stat, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than the plan's minimum of 30 distinct case days.",
            "reading": reading,
        }

    f = np.array([r[1] for r in rows], dtype=float)
    x = np.array([r[2] for r in rows], dtype=float)
    d = np.array([r[0] for r in rows])
    W = f.sum()
    m = float(np.sum(f * x) / W)
    dev = f * (x - m)
    per_day = pd.Series(dev).groupby(d).sum().to_numpy()
    G = len(per_day)
    var = np.sum(per_day ** 2) * G / (G - 1) / W ** 2 if G > 1 else np.nan
    se = float(np.sqrt(var)) if np.isfinite(var) else np.nan
    t_stat = float(m / se) if (np.isfinite(se) and se > 0) else float("nan")

    order = np.argsort(f, kind="mergesort")
    half = n_cases // 2
    if half >= 1:
        lower = x[order[:half]]
        upper = x[order[n_cases - half:]]
        diff = float(np.mean(upper) - np.mean(lower))
    else:
        diff = None
    sup_pass = (diff is not None) and (diff > 0)

    if np.isfinite(t_stat) and m > 0 and t_stat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The forecast-weighted mean excess 5-bar return is positive with t >= 2 and the upper-minus-lower difference is above 0."
        else:
            status = "inconclusive"
            decided = "The main t is >= 2 but the upper-minus-lower difference is 0 or below, which the plan calls inconclusive."
    elif np.isfinite(t_stat) and m < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess 5-bar return is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2 (or is undefined), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": mm_name,
            "value": m,
            "statistic": {"name": "t of the weighted mean, cases clustered by day",
                          "value": t_stat if np.isfinite(t_stat) else None},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "upper-half minus lower-half forecast mean excess return",
            "value": diff,
            "passed": bool(sup_pass) if diff is not None else None,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
