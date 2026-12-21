import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "broad_fall"

    def _component_raw(df):
        """Raw value (last_history_value) of the strategy component, NaN where not recorded."""
        col = "debug_info.components.%s.last_history_value" % COMP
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
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            out[i] = float(x)
                        except (TypeError, ValueError):
                            pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            own3 = np.full(n, np.nan)
            if n > 3:
                own3[3:] = close[3:] / close[:-3] - 1.0
            # breadth from other coins' closes (share of others down over 3 bars, among those with data)
            other_cols = [c for c in df.columns if c.startswith("other_close_")]
            share = np.full(n, np.nan)
            if other_cols and n > 3:
                oc = df[other_cols].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=float)
                r = np.full(oc.shape, np.nan)
                r[3:] = oc[3:] / oc[:-3] - 1.0
                valid = ~np.isnan(r)
                cnt = valid.sum(axis=1)
                down = (np.where(valid, r, 0.0) < 0).sum(axis=1)
                with np.errstate(invalid="ignore", divide="ignore"):
                    share = np.where(cnt > 0, down / np.maximum(cnt, 1), np.nan)
            raw = _component_raw(df)  # centred share = share - 0.5
            breadth_ok = np.where(~np.isnan(raw), raw > 0,
                                  np.where(~np.isnan(share), share > 0.5, False))
            breadth_known = (~np.isnan(raw)) | (~np.isnan(share))
            for i in range(n):
                if np.isnan(fc[i]) or fc[i] == 0:
                    continue
                n_active += 1
                if np.isnan(own3[i]) or not breadth_known[i]:
                    n_active_uncomputable += 1
                    continue
                if own3[i] < 0 and breadth_ok[i] and fc[i] < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars where the coin's 3-day return is below 0 and more than half of the other coins fell over 3 days.",
            "reading": "Active bars whose 3-day returns cannot be computed inside the window count as not agreeing; breadth is the share of other coins with data that fell over 3 bars (recorded broad_fall value > 0 where available).",
        }

    # ---------- 2. criterion ----------
    case_vals, case_days, case_absf = [], [], []
    for coin, wins in bars.items():
        grid_rets = []
        cand = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    cand.append((r, ts.iloc[i].normalize(), abs(fc[i])))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for r, d, a in cand:
            case_vals.append(-(r - mu))
            case_days.append(d)
            case_absf.append(a)

    x = np.array(case_vals, dtype=float)
    N = len(x)
    days = pd.Series(case_days)
    D = int(days.nunique()) if N else 0

    mean = float(np.mean(x)) if N else None
    t = None
    if N >= 2 and D >= 2:
        dev = pd.Series(x - mean).groupby(days.values).sum().to_numpy()
        se = np.sqrt(D / (D - 1) * np.sum(dev ** 2)) / N
        t = float(mean / se) if se > 0 else None

    sup_val, sup_pass = None, None
    if N:
        af = np.array(case_absf)
        med = np.median(af)
        hi, lo = x[af > med], x[af < med]
        if len(hi) and len(lo):
            sup_val = float(np.mean(hi) - np.mean(lo))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if D < 30:
        status = "not observable"
        decided = "Fewer than 30 independent case days (%d), the plan's minimum." % D
    elif mean is not None and t is not None and mean > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean short-side excess return above 0 with t >= 2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The main measure confirms (mean > 0, t >= 2) but the supporting check fails."
    elif mean is not None and t is not None and mean < 0 and t <= -2:
        status = "rejected"
        decided = "Mean short-side excess return below 0 with t <= -2: the coin rebounds after broad falls."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": passed},
        "main_measure": {
            "name": "mean short-side 5-bar excess return of short cases",
            "value": mean,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": t} if t is not None else None),
            "threshold": "confirm: mean > 0 with t >= 2 (and supporting check); reject: mean < 0 with t <= -2",
        },
        "supporting_check": {
            "name": "mean excess above minus below median |forecast|",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"independent case days": D, "cases": int(N)},
        "decided_by": decided,
        "reading": "The measure is the mean over cases and its t uses the workflow's day-clustered standard error (deviations summed per day); cases at exactly the median |forecast| are left out of the split, and the coin's mean 5-bar return is taken on the same non-overlapping grid of all its windows.",
    }
