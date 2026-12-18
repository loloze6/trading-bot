import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "range_in_std"
    RAW_COL = "debug_info.components.%s.last_history_value" % COMP

    def parse_dbg(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                return None
        return None

    def raw_values(df):
        # Raw component value as recorded; recomputed from prices where not recorded.
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        if RAW_COL in df.columns:
            raw = pd.to_numeric(df[RAW_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = parse_dbg(v)
                x = np.nan
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        try:
                            x = float(c.get("last_history_value"))
                        except Exception:
                            x = np.nan
                vals.append(x)
            raw = pd.Series(vals, index=df.index, dtype=float)
        close = df["close"].astype(float)
        sd = close.pct_change().rolling(20, min_periods=20).std()
        recomputed = (df["high"].astype(float) - df["low"].astype(float)) / close / sd
        return raw.where(raw.notna(), recomputed)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = raw_values(df)
            active = fc != 0
            situation = raw.notna() & (raw > 0)  # scaled range present (always positive) -> long
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("no active bars to compare with the plan's situation" if n_active == 0 else
                           "fewer than 90% of active bars are long bars with a positive scaled range "
                           "(RangeInReturnStdComponent), the plan's situation and side"),
            "reading": "situation = bars where the raw range-in-return-std value is positive, side long.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                r = close[t + H] / close[t] - 1.0
                coin_rets.append(r)
                if rt[t] == "rising" and ra[t] == "agitated" and np.isfinite(fc[t]) and fc[t] > 0:
                    coin_rows.append((coin, str(w), t, float(fc[t]), r))
        if coin_rets:
            drift = float(np.mean(coin_rets))
            for c, w, t, f, r in coin_rows:
                rows.append((c, w, t, f, r - drift))

    n_cases = len(rows)
    if n_cases > 0:
        d = pd.DataFrame(rows, columns=["coin", "window", "pos", "forecast", "adj"])
        d = d.sort_values(["forecast", "coin", "window", "pos"], kind="mergesort").reset_index(drop=True)
        k = n_cases // 3
        bottom = d["adj"].values[:k]
        top = d["adj"].values[n_cases - k:] if k > 0 else np.array([])
    else:
        bottom = np.array([])
        top = np.array([])

    n_top, n_bot = len(top), len(bottom)
    counts = {"top tercile grid cases": int(n_top), "bottom tercile grid cases": int(n_bot),
              "regime grid cases with forecast > 0": int(n_cases)}
    reading = ("Terciles are pooled over all coins and windows by sorting the forecast (ties broken by coin, "
               "window and bar order) and taking the lowest and highest thirds of equal size; grid cases need t+5 "
               "inside the window; the coin's mean 5-bar return is over all its windows' non-overlapping grid bars.")
    mm_name = "top minus bottom forecast tercile, drift-adjusted 5-bar forward return"
    threshold = "Welch t >= 2 confirms (with top mean > 0); Welch t <= -2 rejects"

    if n_top < 30 or n_bot < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "top tercile mean drift-adjusted 5-bar return > 0",
                                 "value": float(np.mean(top)) if n_top > 0 else None, "passed": None},
            "counts": counts,
            "decided_by": "A tercile has fewer than the 30 independent grid cases the plan requires.",
            "reading": reading,
        }

    diff = float(np.mean(top) - np.mean(bottom))
    tstat = stats.ttest_ind(top, bottom, equal_var=False).statistic
    tstat = float(tstat) if np.isfinite(tstat) else 0.0
    top_mean = float(np.mean(top))
    sup_pass = bool(top_mean > 0)

    if tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Welch t of top minus bottom >= 2 and the top tercile's drift-adjusted mean is above 0."
    elif tstat <= -2:
        status = "rejected"
        decided = "Welch t of top minus bottom <= -2."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "Welch t >= 2 but the top tercile's drift-adjusted mean is <= 0."
    else:
        status = "inconclusive"
        decided = "Welch t of top minus bottom lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": mm_name, "value": diff,
                         "statistic": {"name": "Welch t", "value": tstat}, "threshold": threshold},
        "supporting_check": {"name": "top tercile mean drift-adjusted 5-bar return > 0",
                             "value": top_mean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
