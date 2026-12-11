import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 2

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str) and v.strip():
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _component_raw(df, cid):
        flat = "debug_info.components.%s.last_history_value" % cid
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse(v)
                x = np.nan
                if isinstance(d, dict):
                    c = d.get(cid)
                    if isinstance(c, dict):
                        lv = c.get("last_history_value")
                        try:
                            x = float(lv) if lv is not None else np.nan
                        except Exception:
                            x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            hi = pd.to_numeric(df["high"], errors="coerce")
            lo = pd.to_numeric(df["low"], errors="coerce")
            cl = pd.to_numeric(df["close"], errors="coerce")
            vo = pd.to_numeric(df["volume"], errors="coerce")
            # price-based fallbacks (used only where the component is not recorded)
            half = (hi - lo) / 2.0
            pos_px = ((cl - (hi + lo) / 2.0) / half).where(half > 0, 0.0)
            base = vo.shift(1).rolling(20, min_periods=20).mean()
            vr_px = (vo / base - 1.0).where(base > 0)
            loc = _component_raw(df, "close_high").fillna(pos_px)
            vol = _component_raw(df, "thin_volume").fillna(vr_px)
            active = fc.notna() & (fc != 0)
            sit = (loc > 0) & (vol < 0) & (fc < 0)
            n_active += int(active.sum())
            n_agree += int((active & sit).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean short-side unusual 2-bar move of forecast<0 cases (non-overlapping grid)"
    main_thr = "t >= 2 confirms (with supporting check > 0), t <= -2 rejects, with at least 30 case-days"
    supp_name = "unusual move of larger-|forecast| half minus smaller-|forecast| half"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are short bars with the close in the upper half of the "
                           "day's range and volume below its prior 20-day mean"
                           if n_active > 0 else "No active bars: the forecast is never non-zero."),
            "reading": "Situation = close_high raw position > 0 and thin_volume raw centred ratio < 0 (recomputed from prices where unrecorded), side short (forecast < 0).",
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
            cl = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n - H, H):
                if not (np.isfinite(cl[i]) and np.isfinite(cl[i + H]) and cl[i] > 0):
                    continue
                r = cl[i + H] / cl[i] - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((ts.iloc[i].normalize(), r, abs(fc[i])))
        if len(coin_rets) == 0:
            continue
        drift = float(np.mean(coin_rets))
        for d, r, af in coin_cases:
            rows.append((d, coin, -(r - drift), af))

    cases = pd.DataFrame(rows, columns=["day", "coin", "x", "absf"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_x = None
    t = None
    if n_cases > 0:
        mean_x = float(cases["x"].mean())
        dev = cases["x"] - mean_x
        S = dev.groupby(cases["day"]).sum().values
        G = len(S)
        if G > 1:
            var = (S ** 2).sum() / (n_cases ** 2) * G / (G - 1)
            se = np.sqrt(var)
            t = float(mean_x / se) if se > 0 else None

    supp_val = None
    supp_pass = None
    if n_cases > 0:
        med = cases["absf"].median()
        big = cases.loc[cases["absf"] > med, "x"]
        small = cases.loc[cases["absf"] <= med, "x"]
        if len(big) > 0 and len(small) > 0:
            supp_val = float(big.mean() - small.mean())
            supp_pass = bool(supp_val > 0)
        else:
            supp_pass = False

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 days carry cases (%d), the plan's minimum count." % n_days
    elif t is not None and t >= 2 and supp_pass:
        status = "confirmed"
        decided = "t >= 2 with at least 30 case-days and the supporting check above 0."
    elif t is not None and t <= -2:
        status = "rejected"
        decided = "t <= -2 with at least 30 case-days: the coin rose more than its drift after these days."
    elif t is not None and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check is at or below 0 (or undefined), which is inconclusive."
    else:
        status = "inconclusive"
        decided = "t strictly between -2 and 2 (or not computable), which is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name,
                         "value": mean_x,
                         "statistic": None if t is None else {"name": "t of the mean, cases of one day pooled (day-clustered)", "value": t},
                         "threshold": main_thr},
        "supporting_check": {"name": supp_name, "value": supp_val, "passed": supp_pass},
        "counts": {"case-days": n_days, "cases": n_cases},
        "decided_by": decided,
        "reading": ("Cases are grid bars (positions 0,2,4,... of each window with a full 2-bar return) with forecast < 0, "
                    "the coin's drift is the mean 2-bar return over all its grid points in all windows, t pools a day's "
                    "cases by summing their deviations per UTC day, and the median split puts |forecast| above the median "
                    "in the larger half and at or below it in the smaller half."),
    }
