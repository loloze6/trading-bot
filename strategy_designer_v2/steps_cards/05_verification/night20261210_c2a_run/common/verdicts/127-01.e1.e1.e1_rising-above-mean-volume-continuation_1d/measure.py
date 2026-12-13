import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    COMP = "vol_ratio"

    def _parse_components(cell):
        if isinstance(cell, dict):
            return cell
        if isinstance(cell, str):
            try:
                v = json.loads(cell)
                return v if isinstance(v, dict) else {}
            except Exception:
                return {}
        return {}

    def _component_series(df, comp, field):
        flat = "debug_info.components.%s.%s" % (comp, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for cell in df["debug_info.components"].values:
                d = _parse_components(cell)
                c = d.get(comp) if isinstance(d, dict) else None
                val = np.nan
                if isinstance(c, dict) and field in c and c[field] is not None:
                    try:
                        val = float(c[field])
                    except Exception:
                        val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    n_active_unknown = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            sma20 = close.rolling(20, min_periods=20).mean()
            active = fc.notna() & (fc != 0)
            known = active & sma20.notna() & close.notna()
            n_active_unknown += int((active & ~known).sum())
            n_active += int(known.sum())
            n_agree += int((known & (close > sma20) & (fc > 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True  # nothing to disagree with; the case count decides below

    reading_check = ("The situation is rebuilt as close > SMA(20) of closes within each window (the detector's ma20 "
                     "is not recorded), long side = forecast > 0, and active bars whose SMA(20) cannot be computed "
                     "(first 19 bars of a window) are left out of the agreement.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("Fewer than 90% of active bars (forecast != 0) are bars closing above their 20-day SMA "
                           "with a positive (long) forecast: %.1f%% agree." % (100 * agreement)),
            "reading": reading_check,
        }

    # ---------- 2. Criterion ----------
    case_rows = []  # (coin, ret3, x)
    coin_grid_rets = {}
    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ppv = _component_series(df, COMP, "post_pipeline_value").values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                rets_all.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0 and np.isfinite(ppv[i]):
                    case_rows.append((coin, r, float(ppv[i])))
        coin_grid_rets[coin] = rets_all

    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_grid_rets.items()}

    ys, xs = [], []
    for coin, r, x in case_rows:
        m = coin_mean.get(coin, np.nan)
        if np.isfinite(m):
            ys.append(r - m)
            xs.append(x)
    ys = np.asarray(ys, dtype=float)
    xs = np.asarray(xs, dtype=float)
    n_cases = int(len(ys))

    counts = {"independent cases": n_cases}
    reading = (reading_check + " Cases are grid bars (positions 0,3,6,... of each window) with forecast > 0 and a "
               "recorded vol_ratio post_pipeline_value; the coin's mean 3-day return is over all its grid bars in all "
               "windows; thirds are floor(n/3) cases at each end sorted by post_pipeline_value; the plan's 100-case "
               "minimum gives 'not observable' when unmet.")

    mm_name = "OLS slope t of excess 3-day return on vol_ratio post_pipeline_value"
    mm_thr = "confirm if t >= 2 (with top-minus-bottom third > 0); reject if t <= -2"

    if n_cases < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": mm_thr},
            "supporting_check": {"name": "mean excess return top third minus bottom third by forecast",
                                 "value": None, "passed": None},
            "counts": counts,
            "decided_by": "Fewer than the plan's minimum of 100 independent cases across all coins and windows (%d)." % n_cases,
            "reading": reading,
        }

    slope = np.nan
    t_slope = np.nan
    if np.std(xs) > 0:
        lr = stats.linregress(xs, ys)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else np.nan

    order = np.argsort(xs, kind="mergesort")
    k = n_cases // 3
    bottom = ys[order[:k]]
    top = ys[order[n_cases - k:]]
    diff = float(np.mean(top) - np.mean(bottom)) if k > 0 else np.nan
    supp_pass = bool(np.isfinite(diff) and diff > 0)

    if np.isfinite(t_slope) and t_slope >= 2:
        if supp_pass:
            status = "confirmed"
            decided = "The slope's t is 2 or more and the top-minus-bottom third difference is positive."
        else:
            status = "inconclusive"
            decided = "A confirming slope t with a top-minus-bottom third difference at or below 0."
    elif np.isfinite(t_slope) and t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: heavier volume is followed by smaller 3-day rises."
    else:
        status = "inconclusive"
        decided = "The slope's t is strictly between -2 and 2 (or undefined)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": mm_name,
            "value": float(t_slope) if np.isfinite(t_slope) else None,
            "statistic": {"name": "OLS slope t", "value": float(t_slope) if np.isfinite(t_slope) else None},
            "threshold": mm_thr,
        },
        "supporting_check": {
            "name": "mean excess return top third minus bottom third by forecast",
            "value": diff if np.isfinite(diff) else None,
            "passed": supp_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
