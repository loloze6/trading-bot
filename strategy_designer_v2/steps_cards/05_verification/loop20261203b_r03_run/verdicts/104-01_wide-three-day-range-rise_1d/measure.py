import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "stretch3d"
    MIN_HALF = 30

    def _parse_components(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def _raw_component(df):
        """Raw value of the stretch3d component (last_history_value), NaN where not recorded."""
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_components(v)
                if not d:
                    continue
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x)
                    except (TypeError, ValueError):
                        pass
        return out

    def _recompute_ratio(df):
        """3-bar high-to-low range (bar t included) over the mean bar range of the last 20 bars (bar t included)."""
        hi = pd.to_numeric(df["high"], errors="coerce")
        lo = pd.to_numeric(df["low"], errors="coerce")
        rng3 = hi.rolling(3, min_periods=3).max() - lo.rolling(3, min_periods=3).min()
        base = (hi - lo).rolling(20, min_periods=20).mean()
        r = rng3 / base
        r[base <= 0] = np.nan
        return r.to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            rec = _recompute_ratio(df)
            raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            situation = np.isfinite(raw) & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "upper-half minus lower-half mean excess 5-bar return (forecast split at regime cases' median)"
    threshold = "confirm Welch t >= 2; reject Welch t <= -2; otherwise inconclusive; at least 30 grid cases in each half"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars of a positive 3-day/20-day range ratio, "
                          "so the config does not trade the plan's graded long on the range stretch.",
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    # coin's mean 5-bar return over all its windows (non-overlapping grid)
    coin_rets = {}
    cases = []  # (coin, forecast, fwd)
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).str.lower().to_numpy() if "regime_trend" in df.columns else np.array([""] * len(df))
            ag = df["regime_agitation"].astype(str).str.lower().to_numpy() if "regime_agitation" in df.columns else np.array([""] * len(df))
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                if tr[i] == "rising" and ag[i] == "agitated" and np.isfinite(fc[i]):
                    cases.append((coin, float(fc[i]), r))
        coin_rets[coin] = float(np.mean(allr)) if allr else np.nan

    rows = [(f, r - coin_rets[c]) for c, f, r in cases if np.isfinite(coin_rets.get(c, np.nan))]
    if rows:
        f_arr = np.array([x[0] for x in rows])
        e_arr = np.array([x[1] for x in rows])
        med = float(np.median(f_arr))
        up = e_arr[f_arr > med]
        lo = e_arr[f_arr <= med]
    else:
        med = None
        up = np.array([])
        lo = np.array([])

    counts = {
        "grid cases in upper half": int(len(up)),
        "grid cases in lower half": int(len(lo)),
        "regime grid cases": int(len(rows)),
    }
    reading = ("The median is taken over the forecasts of the rising-agitated grid cases pooled across all coins and windows, "
               "each coin's mean 5-bar return is its pooled non-overlapping-grid mean over all its windows, and the situation "
               "check counts an active bar as agreeing when the raw range ratio (recomputed from prices where not recorded) is "
               "positive and the forecast is long.")

    sit = {"agreement": None if agreement is None else float(agreement), "passed": passed}

    if len(up) < MIN_HALF or len(lo) < MIN_HALF:
        diff = float(np.mean(up) - np.mean(lo)) if len(up) > 0 and len(lo) > 0 else None
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": diff, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 30 grid cases in at least one half (upper %d, lower %d), the plan's minimum." % (len(up), len(lo)),
            "reading": reading,
        }

    diff = float(np.mean(up) - np.mean(lo))
    t = stats.ttest_ind(up, lo, equal_var=False).statistic
    t = float(t) if np.isfinite(t) else None

    if t is not None and t >= 2:
        status = "confirmed"
        decided = "The upper half's excess 5-day return beats the lower half's with Welch t >= 2."
    elif t is not None and t <= -2:
        status = "rejected"
        decided = "The upper half's excess 5-day return is below the lower half's with Welch t <= -2."
    else:
        status = "inconclusive"
        decided = "Welch t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {
            "name": main_name,
            "value": diff,
            "statistic": {"name": "Welch t", "value": t},
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
