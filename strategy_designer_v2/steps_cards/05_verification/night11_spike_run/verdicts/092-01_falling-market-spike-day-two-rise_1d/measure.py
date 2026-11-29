import json
import numpy as np
import pandas as pd


def _component_raw(df, comp_id):
    """Raw value (last_history_value) of a strategy component, NaN where not recorded."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    out = pd.Series(np.nan, index=df.index, dtype=float)
    if "debug_info.components" not in df.columns:
        return out
    for idx, val in df["debug_info.components"].items():
        d = val
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(comp_id)
            if isinstance(c, dict):
                v = c.get("last_history_value")
                try:
                    out.at[idx] = float(v)
                except (TypeError, ValueError):
                    pass
    return out


def _clustered_t(values, days):
    """Mean and its t with the cases of one day taken together (deviations summed per day)."""
    v = np.asarray(values, dtype=float)
    n = len(v)
    if n < 2:
        return (float(np.mean(v)) if n else None), None
    m = v.mean()
    dev = pd.Series(v - m).groupby(np.asarray(days)).sum()
    D = len(dev)
    if D < 2:
        return float(m), None
    var = (D / (D - 1.0)) * float((dev ** 2).sum()) / (n ** 2)
    if var <= 0:
        return float(m), None
    return float(m), float(m / np.sqrt(var))


def measure(bars):
    # ---------- per coin: mean daily return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            r = (c.shift(-1) / c - 1.0).dropna()
            rets.append(r.values)
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    n_active = 0
    n_agree = 0
    case_excess, case_fc, case_day = [], [], []

    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)

            # ---- the situation: lagged vol-scaled 1-day rise >= 2, in a falling market ----
            r1 = close / close.shift(1) - 1.0
            vol = r1.rolling(20).std()
            rise_re = (r1 / vol).shift(1)
            rise_rec = _component_raw(df, "big_rise")
            rise = rise_rec.where(rise_rec.notna(), rise_re)

            evo = (close / close.shift(60) - 1.0) * 100.0
            regime = df["regime"].astype(str) if "regime" in df.columns else pd.Series("", index=df.index)
            falling = pd.Series(False, index=df.index)
            comp = evo.notna()
            falling[comp] = evo[comp] < -10.0
            # first 60 bars of a window: the 60-bar change is not computable inside the window;
            # the detector's own profile decision (regime not vetoed to chop) stands in for it.
            falling[~comp] = regime[~comp].str.lower().eq("trending")

            situation = (rise >= 2.0) & falling
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            # ---- cases: forecast > 0, next-bar return minus coin mean ----
            nxt = close.shift(-1) / close - 1.0
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            sel = (fc > 0) & nxt.notna()
            for i in df.index[sel]:
                case_excess.append(float(nxt[i] - coin_mean[coin]))
                case_fc.append(float(fc[i]))
                case_day.append(str(ts[i].date()) if pd.notna(ts[i]) else f"{coin}_{w}_{i}")

    agreement = (n_agree / n_active) if n_active else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    threshold = ("confirm: mean > 0 with t >= 2 over >= 30 cases and correlation > 0; "
                 "reject: mean < 0 with t <= -2 over >= 30 cases")
    reading = ("The falling profile is the 60-bar close change in percent below -10 (the veto keeps >= -10 as chop), "
               "taken from the regime column only on a window's first 60 bars where it cannot be computed; the rise is the "
               "recorded big_rise raw value, recomputed from closes where missing; the coin's mean daily return pools all "
               "its windows' next-bar returns; the t clusters cases by UTC date with a D/(D-1) correction; the 30-case "
               "minimum is applied to the number of cases.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean excess day-two return", "value": None,
                             "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "cases": len(case_excess)},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} active bars are long bars after a lagged rise of "
                           f">= 2 usual moves in a falling market (60-bar change < -10%), below the 90% required."),
            "reading": reading,
        }

    n = len(case_excess)
    n_days = len(set(case_day))
    mean, t = _clustered_t(case_excess, case_day) if n else (None, None)
    corr = None
    if n >= 3 and np.std(case_fc) > 0 and np.std(case_excess) > 0:
        corr = float(np.corrcoef(case_fc, case_excess)[0, 1])
    corr_pass = None if corr is None else bool(corr > 0)

    if n < 30:
        status = "not observable"
        decided = f"Only {n} cases with forecast > 0, fewer than the plan's minimum of 30."
    elif mean is not None and t is not None and mean > 0 and t >= 2:
        if corr_pass:
            status = "confirmed"
            decided = "Confirm: mean excess day-two return positive with t >= 2 over >= 30 cases, and correlation with the forecast above 0."
        else:
            status = "inconclusive"
            decided = "Inconclusive: a confirming mean (t >= 2) whose correlation with the forecast is not above 0."
    elif mean is not None and t is not None and mean < 0 and t <= -2:
        status = "rejected"
        decided = "Reject: mean excess day-two return negative with t <= -2 over >= 30 cases: the jump is given back."
    else:
        status = "inconclusive"
        decided = "Inconclusive: t between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": "mean excess day-two return (next-bar return minus coin mean)",
                         "value": mean,
                         "statistic": ({"name": "t of the mean, cases clustered by day", "value": t}
                                       if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "correlation forecast vs excess next-bar return",
                             "value": corr, "passed": corr_pass},
        "counts": {"cases": int(n), "days": int(n_days), "active bars": int(n_active)},
        "decided_by": decided,
        "reading": reading,
    }
