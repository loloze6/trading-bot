import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "scaled_fall"
    T_CONF = 2.0
    MIN_IND = 30

    def _parse_dc(cell):
        if isinstance(cell, dict):
            return cell
        if isinstance(cell, str):
            try:
                d = json.loads(cell)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, cell in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_dc(cell)
                if not d:
                    continue
                c = d.get(COMP)
                if isinstance(c, dict):
                    v = c.get("last_history_value")
                    try:
                        out[i] = float(v)
                    except (TypeError, ValueError):
                        pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = raw_values(df)
            # price fallback for the sign of the 20-day vol-scaled return (sign = sign of 20-day return)
            ret20 = np.full(len(df), np.nan)
            if len(df) > 20:
                ret20[20:] = close[20:] / close[:-20] - 1.0
            sit = np.where(np.isfinite(raw), raw < 0, np.where(np.isfinite(ret20), ret20 < 0, False))
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & sit & (f < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    sit_passed = (agreement >= 0.9) if agreement is not None else None

    main_name = "mean of (10-bar forward return minus coin's mean 10-bar return) x (-forecast/10) on grid bars with forecast < 0"
    thr = "confirm: positive with t >= 2 and supporting check passed; reject: negative with t <= -2"
    sup_name = "mean excess fall of larger-|forecast| half minus smaller half"

    if sit_passed is False:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": "Fewer than 90% of the active bars are short bars after a 20-day fall (raw vol-scaled 20-day return below 0), as the plan's situation requires.",
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, fwd_ret, coin, forecast)
    hold = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                if np.isfinite(f[i]) and f[i] < 0 and not pd.isna(ts.iloc[i]):
                    cases.append((ts.iloc[i].normalize(), r, coin, float(f[i])))
        hold[coin] = float(np.mean(allr)) if allr else np.nan

    rows = [(d, r - hold[c], fc) for (d, r, c, fc) in cases if np.isfinite(hold.get(c, np.nan))]
    n_cases = len(rows)
    days = [d for d, _, _ in rows]
    n_days = len(set(days))

    value = None
    tstat = None
    if n_cases > 0:
        ex = np.array([e for _, e, _ in rows])
        fc = np.array([x for _, _, x in rows])
        prod = ex * (-fc / 10.0)
        value = float(prod.mean())
        if n_days >= 2:
            dev = pd.Series(prod - prod.mean(), index=pd.Index(days)).groupby(level=0).sum().to_numpy()
            G = len(dev)
            se = np.sqrt(np.sum(dev ** 2) * G / (G - 1)) / n_cases
            tstat = float(value / se) if se > 0 else None

        absf = np.abs(fc)
        med = np.median(absf)
        big = absf > med
        small = ~big
        if big.sum() > 0 and small.sum() > 0:
            sup_val = float(np.mean(-ex[big]) - np.mean(-ex[small]))
            sup_pass = bool(sup_val > 0)
        else:
            sup_val, sup_pass = None, None
    else:
        sup_val, sup_pass = None, None

    counts = {"independent cases (days)": int(n_days), "cases": int(n_cases)}
    reading = ("Independent cases are counted as the distinct days the grid cases fall on (cases of one day pooled, as the t pools them), "
               "the plan's 'fewer than 30 independent cases' minimum is applied as 'not observable', the day-pooled t uses a G/(G-1) correction, "
               "and the |forecast| split puts cases above the median in the larger half and the rest in the smaller half.")

    if n_days < MIN_IND:
        status = "not observable"
        decided = "Fewer than 30 independent cases (days with a grid bar where the forecast is below 0): the minimum count is not reached."
    elif tstat is None:
        status = "inconclusive"
        decided = "The t of the main measure could not be computed (no spread across days), so neither confirm nor reject rule is met."
    elif value > 0 and tstat >= T_CONF and sup_pass is True:
        status = "confirmed"
        decided = "The main measure is positive with t >= 2 and the larger falls are followed by a larger excess fall (supporting check passed)."
    elif value < 0 and tstat <= -T_CONF:
        status = "rejected"
        decided = "The main measure is negative with t <= -2: falls are followed by excess rises."
    elif value > 0 and tstat >= T_CONF:
        status = "inconclusive"
        decided = "The main measure confirms (positive, t >= 2) but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t of the main measure lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None),
                            "passed": sit_passed},
        "main_measure": {"name": main_name,
                         "value": value,
                         "statistic": ({"name": "t of the mean, cases of one day pooled", "value": tstat}
                                       if tstat is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
