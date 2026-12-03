import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "fall10"
    MIN_DAYS = 30

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _raw(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if col in df.columns:
            out = pd.to_numeric(df[col], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse(v)
                x = np.nan
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        try:
                            x = float(c.get("last_history_value"))
                        except Exception:
                            x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        # where not recorded, recompute from prices inside the window
        close = pd.to_numeric(df["close"], errors="coerce")
        px = close / close.shift(10) - 1.0
        out = out.where(out.notna(), px)
        return out.values

    def _ts(s):
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if s.abs().max() > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            raw = _raw(df)
            act = np.isfinite(f) & (f != 0)
            n_active += int(act.sum())
            ok = act & (f < 0) & np.isfinite(raw) & (raw < 0)
            n_agree += int(ok.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    threshold_txt = ("confirm: weighted mean > 0 with t >= 2 and supporting check passes; "
                     "reject: weighted mean < 0 with t <= -2; else inconclusive; at least 30 independent case-days")
    mm_name = "|forecast|-weighted mean short-side 5-bar excess return (forward return minus coin's normal 5-bar drift, sign flipped)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars after a negative "
                           "10-bar return, the plan's situation and side (or no active bars at all)."),
            "reading": "Situation taken as raw fall10 (10-bar return) < 0 with forecast < 0; regime not checked here.",
        }

    # ---------- 2. criterion ----------
    # drift per coin: mean 5-bar return on the non-overlapping grid of all windows
    drift = {}
    cases = []  # (coin, day, fwd_ret, absf)
    for coin, wins in bars.items():
        all_r = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = _ts(df["timestamp"])
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_r.append(r)
                if np.isfinite(f[i]) and f[i] < 0:
                    coin_cases.append((coin, ts.iloc[i].normalize(), r, abs(float(f[i]))))
        if len(all_r) > 0:
            drift[coin] = float(np.mean(all_r))
            cases.extend(coin_cases)

    n_cases = len(cases)
    if n_cases > 0:
        x = np.array([-(c[2] - drift[c[0]]) for c in cases], dtype=float)
        wts = np.array([c[3] for c in cases], dtype=float)
        days = pd.Series([c[1] for c in cases])
    else:
        x = np.array([]); wts = np.array([]); days = pd.Series([], dtype=object)
    n_days = int(days.nunique()) if n_cases > 0 else 0

    counts = {"independent case-days": n_days, "cases": n_cases}

    reading = ("Cases are grid bars (positions 0,5,10,... of each window) with forecast < 0 and a 5-bar forward "
               "close in the same window; the weighted mean's t uses per-day sums of weighted deviations "
               "(clustered by calendar day); the median split puts |forecast| > median in the larger half and "
               "<= median in the smaller, with unweighted half means; fewer than 30 case-days is reported as "
               "'not observable' per the workflow's minimum-count rule.")

    if n_cases == 0 or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 30 independent case-days (%d), the plan's minimum count." % n_days,
            "reading": reading,
        }

    sw = wts.sum()
    m = float(np.sum(wts * x) / sw) if sw > 0 else float("nan")
    dev = pd.Series(wts * (x - m)).groupby(days.values).sum().values
    G = len(dev)
    se = np.sqrt(G / (G - 1) * np.sum(dev ** 2)) / sw if (G > 1 and sw > 0) else float("nan")
    t = float(m / se) if (np.isfinite(se) and se > 0) else float("nan")

    med = float(np.median(wts))
    big = x[wts > med]
    small = x[wts <= med]
    if len(big) > 0 and len(small) > 0:
        diff = float(big.mean() - small.mean())
        sc_pass = bool(diff > 0)
    else:
        diff = None
        sc_pass = False

    if np.isfinite(t) and m > 0 and t >= 2 and sc_pass:
        status = "confirmed"
        decided = "Weighted mean short-side excess return > 0 with t >= 2 and the larger-|forecast| half beats the smaller half: confirm rule."
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "Weighted mean short-side excess return < 0 with t <= -2: reject rule."
    elif np.isfinite(t) and m > 0 and t >= 2 and not sc_pass:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails (larger half not above smaller half): inconclusive rule."
    else:
        status = "inconclusive"
        decided = "t between -2 and 2: inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": mm_name,
                         "value": m if np.isfinite(m) else None,
                         "statistic": {"name": "t of the weighted mean, cases on the same day summed",
                                       "value": t if np.isfinite(t) else None},
                         "threshold": threshold_txt},
        "supporting_check": {"name": "mean excess, larger-|forecast| half minus smaller half",
                             "value": diff, "passed": sc_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
