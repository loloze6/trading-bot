import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_DAYS = 30

    def _get_comp(cell, cid, key="last_history_value"):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(cid)
        if isinstance(c, dict):
            v = c.get(key)
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _recorded_mkt(df):
        flat = "debug_info.components.market_rise.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            return np.array([_get_comp(c, "market_rise") for c in df["debug_info.components"]], dtype=float)
        return np.full(len(df), np.nan)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce")
            own_r = (close / close.shift(3) - 1.0).to_numpy(dtype=float)
            rets = [own_r]
            k = 1
            while f"other_close_{k}" in df.columns:
                oc = pd.to_numeric(df[f"other_close_{k}"], errors="coerce")
                rets.append((oc / oc.shift(3) - 1.0).to_numpy(dtype=float))
                k += 1
            R = np.vstack(rets)  # coins x bars
            valid = ~np.isnan(R)
            n_up = np.where(valid, R > 0, False).sum(axis=0)
            n_dn = np.where(valid, R < 0, False).sum(axis=0)
            nvalid = valid.sum(axis=0)
            breadth = np.where(nvalid > 0, (n_up - n_dn) / np.maximum(nvalid, 1), np.nan)
            with np.errstate(invalid="ignore"):
                mkt_re = np.where(nvalid > 0, np.nansum(np.where(valid, R, 0.0), axis=0) / np.maximum(nvalid, 1), np.nan)
            mkt_rec = _recorded_mkt(df)
            mkt = np.where(np.isnan(mkt_rec), mkt_re, mkt_rec)
            lag = own_r - mkt
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            with np.errstate(invalid="ignore"):
                ok = active & (fc > 0) & (breadth > 0) & (mkt > 0) & (lag < 0)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9) if n_active > 0 else True

    main_name = "mean unusual 10-bar move after long bets (return minus coin's mean 10-bar return)"
    threshold = "confirm: mean > 0 with t >= 2 over >= 30 case-days and size check passes; reject: mean < 0 with t <= -2 over >= 30 case-days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"case-days": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars where the 3-day breadth > 0, the market's 3-day move > 0 and the coin's 3-day move minus the market's < 0, as the Fidelity's situation requires.",
            "reading": "Breadth and the coin-vs-market lag recomputed from the coin's and the other coins' 3-day close returns within each window; the market move read from the recorded market_rise raw value where present, else the mean 3-day return of the coin and the other coins.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, unusual, forecast)
    for coin, wins in bars.items():
        # drift: mean non-overlapping 10-bar return over all windows
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(close)
            for p in range(0, n - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
            prepared.append(df)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for df in prepared:
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND:
                    bet[i] = True
                    ref = f
                else:
                    ref = min(ref, f)
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                cases.append((ts.iloc[t].strftime("%Y-%m-%d"), r - drift, fc[t]))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)

    mean_u = None
    tstat = None
    if n_cases > 0:
        x = np.array([c[1] for c in cases], dtype=float)
        mean_u = float(x.mean())
        if n_days > 1:
            dev = pd.Series(x - mean_u).groupby([c[0] for c in cases]).sum().to_numpy()
            var = (n_days / (n_days - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            tstat = float(mean_u / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        f_arr = np.array([c[2] for c in cases], dtype=float)
        x = np.array([c[1] for c in cases], dtype=float)
        med = np.median(f_arr)
        hi = x[f_arr > med]
        lo = x[f_arr < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val >= 0)
        else:
            sup_pass = False

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case-days, below the plan's minimum of 30."
    elif mean_u is not None and tstat is not None and mean_u > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean unusual move above 0 with t >= 2 over at least 30 case-days, and the size relation (above-median minus below-median) is 0 or more."
    elif mean_u is not None and tstat is not None and mean_u < 0 and tstat <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2 over at least 30 case-days."
    elif tstat is not None and tstat >= 2 and not sup_pass:
        status = "inconclusive"
        decided = "t of 2 or more but the supporting size check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t between -2 and 2 (or not computable), which meets neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": ({"name": "t of the mean, cases of one day summed together", "value": tstat} if tstat is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean unusual move above median forecast minus below median >= 0",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"case-days": int(n_days), "cases": int(n_cases)},
        "decided_by": decided,
        "reading": "A case is the first bet bar (forecast rising >= 2 points above its lowest positive level since the last bet, reset at 0) in each 10-bar grid cell counted from each window's first row, cases without 10 bars ahead in their window are dropped, the t uses day-clustered deviations with a D/(D-1) correction, the median split excludes cases equal to the median (an empty side fails the check), and the plan's 'fewer than 30 case-days' is reported as not observable per the workflow's minimum-count rule.",
    }
