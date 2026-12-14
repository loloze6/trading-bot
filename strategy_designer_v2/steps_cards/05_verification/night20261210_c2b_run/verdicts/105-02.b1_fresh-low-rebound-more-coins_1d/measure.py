import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "low_recency"
    RAW_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_components(cell):
        # debug_info.components may be a dict or a JSON string
        if cell is None or (isinstance(cell, float) and np.isnan(cell)):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _recompute_raw(close):
        # BarsSinceLow(close, 30, max_bars 30): 30 - days since the lowest close of the last 30 closes
        c = close.to_numpy(dtype=float)
        out = np.full(len(c), np.nan)
        for i in range(29, len(c)):
            w = c[i - 29:i + 1]
            if np.any(np.isnan(w)):
                continue
            # most recent occurrence of the minimum
            idx = len(w) - 1 - int(np.argmin(w[::-1]))
            days = (len(w) - 1) - idx
            out[i] = 30 - days
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- 2. samples ----------
    sample_rows = []  # (coin, window, timestamp, forecast, ret)
    coin_grid_returns = {}

    for coin in sorted(bars.keys()):
        coin_grid_returns.setdefault(coin, [])
        for win in sorted(bars[coin].keys(), key=lambda s: (len(str(s)), str(s))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()

            # raw component value
            if RAW_COL in df.columns:
                raw = pd.to_numeric(df[RAW_COL], errors="coerce").to_numpy(dtype=float)
            elif "debug_info.components" in df.columns:
                raw = np.array([_raw_from_components(x) for x in df["debug_info.components"]], dtype=float)
            else:
                raw = np.full(len(df), np.nan)
            rec = _recompute_raw(close)
            raw = np.where(np.isnan(raw), rec, raw)

            # situation: a 30-day closing low whose recency is graded 1..30 (always defined, positive) -> long
            situ = (~np.isnan(raw)) & (raw >= 1) & (raw <= 30)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

            # non-overlapping grid
            trend = df["regime_trend"].astype(str).str.strip().str.lower().to_numpy() \
                if "regime_trend" in df.columns else np.array([""] * len(df))
            agit = df["regime_agitation"].astype(str).str.strip().str.lower().to_numpy() \
                if "regime_agitation" in df.columns else np.array([""] * len(df))
            cv = close.to_numpy(dtype=float)
            ts = df["timestamp"].astype(str).to_numpy() if "timestamp" in df.columns else np.arange(len(df)).astype(str)
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    break
                if np.isnan(cv[i]) or np.isnan(cv[i + H]) or cv[i] == 0:
                    continue
                r = cv[i + H] / cv[i] - 1.0
                coin_grid_returns[coin].append(r)
                if trend[i] == "falling" and agit[i] == "agitated" and fc[i] > 0:
                    sample_rows.append((coin, str(win), ts[i], float(fc[i]), r))

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "OLS slope t of coin-demeaned 5-bar excess return on forecast"
    main_thr = "confirm if slope t >= 2 with supporting check passing; reject if slope t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are long bars with a defined 30-day "
                          "low-recency value (1 to 30), so the forecast does not follow the plan's situation and side.",
            "reading": "The situation is taken as any bar where the 30-day bars-since-low value is defined (1..30) "
                       "with a long forecast; the regime is not part of this check.",
        }

    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_grid_returns.items()}

    if sample_rows:
        s = pd.DataFrame(sample_rows, columns=["coin", "window", "ts", "forecast", "ret"])
        s["excess"] = s["ret"] - s["coin"].map(coin_mean)
        s = s.dropna(subset=["forecast", "excess"])
    else:
        s = pd.DataFrame(columns=["coin", "window", "ts", "forecast", "ret", "excess"])

    n = int(len(s))
    # thirds by rank of forecast (stable order: forecast, coin, window, timestamp)
    if n > 0:
        s = s.sort_values(["forecast", "coin", "window", "ts"], kind="mergesort").reset_index(drop=True)
        parts = np.array_split(np.arange(n), 3)
        bottom = s.loc[parts[0], "excess"].to_numpy(dtype=float)
        top = s.loc[parts[2], "excess"].to_numpy(dtype=float)
    else:
        bottom = np.array([])
        top = np.array([])
    n_bottom, n_top = int(len(bottom)), int(len(top))
    n_middle = int(n - n_bottom - n_top)

    counts = {
        "non-overlapping in-regime samples": n,
        "top third samples": n_top,
        "middle third samples": n_middle,
        "bottom third samples": n_bottom,
    }
    reading = ("Samples are grid bars (positions 0,5,10,... of each window) with regime_trend falling and "
               "regime_agitation agitated and forecast > 0, the coin mean is over all its grid 5-bar returns in all "
               "windows, thirds are equal-count splits of the samples sorted by forecast (ties broken by coin, window, "
               "time), and a sample count under the plan's minimums is reported as not observable.")

    slope = None
    slope_t = None
    if n >= 3 and np.ptp(s["forecast"].to_numpy(dtype=float)) > 0:
        lr = stats.linregress(s["forecast"].to_numpy(dtype=float), s["excess"].to_numpy(dtype=float))
        slope = float(lr.slope)
        slope_t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    diff = None
    welch_t = None
    sup_pass = None
    if n_top >= 2 and n_bottom >= 2:
        diff = float(np.mean(top) - np.mean(bottom))
        wt = stats.ttest_ind(top, bottom, equal_var=False)
        welch_t = float(wt.statistic) if np.isfinite(wt.statistic) else None
        sup_pass = bool(diff > 0)

    main = {
        "name": main_name,
        "value": slope_t,
        "statistic": {"name": "OLS slope t", "value": slope_t} if slope_t is not None else None,
        "threshold": main_thr,
    }
    sup = {
        "name": "top minus bottom third mean excess 5-bar return (Welch t = %s)"
                % ("%.3f" % welch_t if welch_t is not None else "n/a"),
        "value": diff,
        "passed": sup_pass,
    }
    sc = {"agreement": float(agreement) if agreement is not None else None, "passed": True}

    if n < 100 or n_top < 20 or n_bottom < 20 or n_middle < 20:
        status = "not observable"
        if n < 100:
            decided = "Only %d non-overlapping in-regime samples, below the plan's minimum of 100." % n
        else:
            decided = "A third holds fewer than the plan's minimum of 20 samples."
    elif slope_t is None:
        status = "not observable"
        decided = "The slope's t could not be computed (no spread in forecasts)."
    elif slope_t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top third's mean excess return is above the bottom third's."
    elif slope_t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: the rise grows as the low ages."
    elif slope_t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
