import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    COMP = "week_width"

    def _component_raw(df):
        """Raw value of the week_width component per bar (NaN where not recorded)."""
        n = len(df)
        flat_col = "debug_info.components.%s.last_history_value" % COMP
        if flat_col in df.columns:
            return pd.to_numeric(df[flat_col], errors="coerce").to_numpy(dtype=float)
        out = np.full(n, np.nan)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].tolist()
            for i, d in enumerate(col):
                try:
                    if isinstance(d, dict):
                        c = d.get(COMP)
                        if isinstance(c, dict):
                            v = c.get("last_history_value")
                            if v is not None:
                                out[i] = float(v)
                except Exception:
                    pass
        return out

    def _fallback_width_positive(close, i):
        # the width is > 0 exactly when the 5 closes before today are not all equal
        if i < 5:
            return np.nan
        w = close[i - 5:i]
        if np.any(~np.isfinite(w)):
            return np.nan
        return 1.0 if (np.max(w) - np.min(w)) > 0 else 0.0

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _component_raw(df)
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                r = raw[i]
                if np.isfinite(r):
                    in_sit = r > 0
                else:
                    fb = _fallback_width_positive(close, i)
                    in_sit = bool(np.isfinite(fb) and fb > 0)
                if in_sit and f < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "top-third minus bottom-third |forecast| drift-adjusted 10-bar return, falling calm grid bars"
    threshold = "Welch t <= -2 confirms (with supporting check), t >= +2 rejects, otherwise inconclusive; at least 30 grid cases per tercile"
    reading = ("Situation check: active bars must have a positive raw week width (recomputed as a non-zero range of the 5 prior closes "
               "where not recorded) and a negative forecast; terciles are cut by rank of |forecast| over all pooled falling-calm grid cases "
               "(n//3 lowest and n//3 highest, ties broken by coin, window and time), grid cases with forecast 0 included; the coin's drift is "
               "its mean 10-bar return on the non-overlapping grid of all its windows and bars; a tercile below 30 cases is 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with a positive 5-day closing range "
                           "(the plan's wide-week situation on the short side)" if n_active > 0 else
                           "The forecast is never non-zero, so the config never takes the plan's short on wide weeks"),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # drift per coin: mean 10-bar return over the non-overlapping grid of all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(close) - H, H):
                a, b = close[i], close[i + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    def _win_key(w):
        s = "".join(ch for ch in str(w) if ch.isdigit())
        return int(s) if s else 0

    cases = []  # (absf, coin, win_order, idx, adj)
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for wname in sorted(wins.keys(), key=_win_key):
            df = wins[wname]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).str.lower().to_numpy()
            ag = df["regime_agitation"].astype(str).str.lower().to_numpy()
            for i in range(0, len(df) - H, H):
                if tr[i] != "falling" or ag[i] != "calm":
                    continue
                a, b, f = close[i], close[i + H], fc[i]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0 and np.isfinite(f)):
                    continue
                adj = (b / a - 1.0) - drift[coin]
                cases.append((abs(f), coin, _win_key(wname), i, adj))

    n_total = len(cases)
    cases.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    k = n_total // 3
    bottom = np.array([c[4] for c in cases[:k]], dtype=float)
    top = np.array([c[4] for c in cases[n_total - k:]], dtype=float) if k > 0 else np.array([], dtype=float)
    all_adj = np.array([c[4] for c in cases], dtype=float)

    counts = {
        "grid cases": int(n_total),
        "top tercile cases": int(len(top)),
        "bottom tercile cases": int(len(bottom)),
    }

    sup_val = float(np.mean(all_adj)) if n_total > 0 else None
    sup_pass = bool(sup_val is not None and sup_val < 0)
    supporting = {"name": "mean drift-adjusted 10-bar return over all grid cases < 0",
                  "value": sup_val, "passed": sup_pass if sup_val is not None else None}

    if len(top) < 30 or len(bottom) < 30:
        diff = float(np.mean(top) - np.mean(bottom)) if len(top) > 0 and len(bottom) > 0 else None
        tval = None
        if len(top) >= 2 and len(bottom) >= 2:
            t = stats.ttest_ind(top, bottom, equal_var=False).statistic
            tval = float(t) if np.isfinite(t) else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": diff,
                             "statistic": {"name": "Welch t", "value": tval} if tval is not None else None,
                             "threshold": threshold},
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": "Fewer than 30 falling-calm grid cases in each tercile (90 in total), the plan's minimum count.",
            "reading": reading,
        }

    diff = float(np.mean(top) - np.mean(bottom))
    t = float(stats.ttest_ind(top, bottom, equal_var=False).statistic)

    if np.isfinite(t) and t <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "Top-minus-bottom Welch t <= -2 and the mean drift-adjusted return over all grid cases is below 0: the confirm rule."
        else:
            status = "inconclusive"
            decided = "Top-minus-bottom Welch t <= -2 but the supporting check fails (mean drift-adjusted return not below 0): inconclusive."
    elif np.isfinite(t) and t >= 2:
        status = "rejected"
        decided = "Top-minus-bottom Welch t >= +2: wider weeks are followed by smaller falls or rebounds, the reject rule."
    else:
        status = "inconclusive"
        decided = "Top-minus-bottom Welch t lies between -2 and +2: the inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": diff,
                         "statistic": {"name": "Welch t", "value": t if np.isfinite(t) else None},
                         "threshold": threshold},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
