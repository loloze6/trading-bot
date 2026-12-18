import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MM_ID = "market_move"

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

    def recorded_mm(df):
        col = "debug_info.components.%s.last_history_value" % MM_ID
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse(v)
                x = np.nan
                if isinstance(d, dict):
                    c = d.get(MM_ID)
                    if isinstance(c, dict):
                        try:
                            x = float(c.get("last_history_value"))
                        except Exception:
                            x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        return out

    def bet_flags(fc):
        flags = np.zeros(len(fc), dtype=bool)
        side, low = 0, 0.0
        for i, f in enumerate(fc):
            if not np.isfinite(f):
                f = 0.0
            s = int(np.sign(f))
            a = abs(f)
            if s == 0:
                side, low = 0, 0.0
                continue
            if s != side:
                side, low = s, 0.0
            else:
                low = min(low, a)
            if a - low >= BAND - 1e-12:
                flags[i] = True
                low = a
        return flags

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            coin_mv = np.log(close / close.shift(H))
            moves = [coin_mv]
            k = 1
            while "other_close_%d" % k in df.columns:
                oc = pd.to_numeric(df["other_close_%d" % k], errors="coerce")
                oc = oc.where(oc > 0)
                moves.append(np.log(oc / oc.shift(H)))
                k += 1
            mkt_calc = pd.concat(moves, axis=1).mean(axis=1, skipna=True)
            mm_rec = recorded_mm(df)
            mm = mm_rec.where(mm_rec.notna(), mkt_calc)
            cam = coin_mv - mm
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            situ = ((mm > 0) & (cam < 0)) | ((mm < 0) & (cam > 0))
            side_ok = np.sign(fc) == np.sign(mm)
            n_active += int(active.sum())
            n_agree += int((active & situ & side_ok).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    threshold_txt = ("confirm: t >= 2 with slope > 0; reject: t <= -2; otherwise inconclusive; "
                     "minimum 200 cases over 60 distinct days")
    main_name = "mean signed unusual 3-day move (net of coin drift) on bet-start cells"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the market's 3-day move "
                           "and the coin's move against it have opposite signs with the forecast on the market's side "
                           "(agreement %.3f)." % agreement),
            "reading": "Market move = mean 3-day log move of the coin and the other coins (recorded market_move value where present); side = sign of the market move.",
        }

    # ---------- drift per coin ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    vals, absf, days = [], [], []
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            flags = bet_flags(fc)
            n = len(df)
            for g in range(0, n, H):
                idx = [i for i in range(g, min(g + H, n)) if flags[i]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                s = np.sign(fc[t])
                vals.append((r - drift[coin]) * s)
                absf.append(abs(fc[t]))
                days.append(ts.iloc[t].date().isoformat())

    n_cases = len(vals)
    n_days = len(set(days))
    vals = np.array(vals, dtype=float)
    absf = np.array(absf, dtype=float)

    mean = float(np.mean(vals)) if n_cases > 0 else None
    tstat = None
    if n_cases > 1:
        dev = vals - mean
        dsum = pd.Series(dev).groupby(pd.Series(days)).sum().values
        G = len(dsum)
        if G > 1:
            var = (G / (G - 1.0)) * np.sum(dsum ** 2) / (n_cases ** 2)
            if var > 0:
                tstat = float(mean / np.sqrt(var))
    slope = None
    if n_cases > 1 and np.var(absf) > 0:
        xm = absf - absf.mean()
        slope = float(np.sum(xm * (vals - vals.mean())) / np.sum(xm ** 2))
    slope_pass = None if slope is None else bool(slope > 0)

    if n_cases < 200 or n_days < 60:
        status = "not observable"
        decided = "The plan's minimum of 200 cases over 60 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days)
    elif tstat is None:
        status = "inconclusive"
        decided = "The t of the mean signed unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and slope_pass:
        status = "confirmed"
        decided = "Confirm rule met: the mean signed unusual move has t >= 2 and the slope on |forecast| is above 0."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: t >= 2 but the slope on |forecast| is at or below 0."
    elif tstat <= -2:
        status = "rejected"
        decided = "Reject rule met: the mean signed unusual move has t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the t of the mean signed unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": None if tstat is None else {"name": "t of the mean, cases summed per day", "value": tstat},
                         "threshold": threshold_txt},
        "supporting_check": {"name": "OLS slope of signed unusual move on |forecast|", "value": slope,
                             "passed": slope_pass},
        "counts": {"cases": int(n_cases), "distinct days": int(n_days)},
        "decided_by": decided,
        "reading": ("A cell of each window's 3-bar grid (from its first row) is a case when a bet (forecast rise of >= 2 "
                    "points on its side from its low since the last bet, from 0 after flat or side change) starts in it, "
                    "taking the first such bet's bar and its simple return to 3 bars later inside the window, drift being "
                    "the coin's mean non-overlapping 3-bar return over all its windows, and the minimum counts giving "
                    "'not observable' rather than the plan's 'inconclusive'."),
    }
