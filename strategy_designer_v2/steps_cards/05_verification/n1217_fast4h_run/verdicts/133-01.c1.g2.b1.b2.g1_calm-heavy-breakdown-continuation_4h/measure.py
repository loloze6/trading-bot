import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3

    def _ts(s):
        if np.issubdtype(s.dtype, np.number):
            m = float(np.nanmedian(s.values)) if len(s) else 0.0
            unit = "ms" if m > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def _comp_value(cell, cid, key="last_history_value"):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        if isinstance(cell, str):
            try:
                cell = json.loads(cell)
            except Exception:
                return np.nan
        if not isinstance(cell, dict):
            return np.nan
        c = cell.get(cid)
        if not isinstance(c, dict):
            return np.nan
        v = c.get(key)
        try:
            return float(v)
        except Exception:
            return np.nan

    def _depth_recorded(df):
        col = "debug_info.components.depth.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").values
        if "debug_info.components" in df.columns:
            return np.array([_comp_value(c, "depth") for c in df["debug_info.components"]], dtype=float)
        return np.full(len(df), np.nan)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            close = pd.to_numeric(df["close"], errors="coerce").values
            low = pd.to_numeric(df["low"], errors="coerce")
            prior_low = low.shift(1).rolling(6, min_periods=6).min().values
            recomputed = close / prior_low - 1.0
            recorded = _depth_recorded(df)
            dist = np.where(np.isfinite(recorded), recorded, recomputed)
            situation = np.isfinite(dist) & (dist < 0)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "|forecast|-weighted mean short-signed 3-bar excess return (vs coin mean 3-bar return), day-clustered"
    thr = "t >= 2 confirms (with supporting check), t <= -2 rejects, otherwise inconclusive; at least 30 days with cases"
    reading = ("Situation = close below the lowest low of the 6 prior bars (recorded depth value where present, else "
               "recomputed from lows), side short; the day-clustered t is the weighted mean over its cluster-robust "
               "standard error (per-UTC-day sums of weighted deviations, G/(G-1) correction); halves split by sorting "
               "|forecast| descending, top floor(n/2) vs bottom floor(n/2), the middle case dropped when n is odd; "
               "fewer than 30 days with cases is returned as not observable per the workflow.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the non-zero-forecast bars are short bars where the close is below "
                           "the prior 6-bar low, so the config does not do what the Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = _ts(df["timestamp"])
            n = len(df)
            for i in range(0, n - H, H):
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((r, abs(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for r, a, d in coin_cases:
            rows.append({"s": -(r - mu), "w": a, "day": d})

    cases = pd.DataFrame(rows, columns=["s", "w", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"days with cases": n_days, "cases": n_cases}

    if n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_days} days with cases across all coins, below the plan's minimum of 30.",
            "reading": reading,
        }

    s = cases["s"].values
    wgt = cases["w"].values
    W = wgt.sum()
    m = float((wgt * s).sum() / W)
    cases["dev"] = wgt * (s - m)
    g = cases.groupby("day")["dev"].sum().values
    G = len(g)
    var = (G / (G - 1)) * float((g ** 2).sum()) / (W ** 2) if G > 1 else np.nan
    se = np.sqrt(var) if np.isfinite(var) else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else None

    # supporting check
    order = np.argsort(-wgt, kind="mergesort")
    half = n_cases // 2
    sup_val = None
    sup_pass = None
    if half >= 1:
        top = s[order[:half]]
        bot = s[order[n_cases - half:]]
        sup_val = float(np.mean(top) - np.mean(bot))
        sup_pass = bool(sup_val > 0)

    if t is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The weighted mean signed excess return has a t of 2 or more and the top-half minus bottom-half check is above 0."
    elif t >= 2:
        status = "inconclusive"
        decided = "The t is 2 or more but the supporting check fails (top half minus bottom half not above 0)."
    elif t <= -2:
        status = "rejected"
        decided = "The weighted mean signed excess return has a t of -2 or less: the price rebounds after the break."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of the weighted mean, cases of one day taken together",
                                       "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "mean signed excess, top half minus bottom half of |forecast|",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
