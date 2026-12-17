import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND_BET = 2.0
    PERIOD, SIDE, BAND_PCT = 90, 2, 1.5
    MIN_DAYS = 30

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                return None
        return None

    def comp_series(df, cid, field):
        col = "debug_info.components.%s.%s" % (cid, field)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, v in enumerate(vals):
                d = _parse(v)
                if not isinstance(d, dict):
                    continue
                c = d.get(cid)
                if isinstance(c, dict) and field in c:
                    try:
                        out[i] = float(c[field])
                    except Exception:
                        pass
        return out

    def cluster_ok(low, close):
        # recomputed SwingHighClusterCountComponent(pivot low, level below, period 90, side 2, band 1.5, count) >= 3
        n = len(low)
        piv = np.zeros(n, dtype=bool)
        for j in range(SIDE, n - SIDE):
            if (np.all(low[j] < low[j - SIDE:j]) and np.all(low[j] <= low[j + 1:j + SIDE + 1])):
                piv[j] = True
        res = np.full(n, np.nan)  # nan = not enough history in the window to recompute
        for t in range(n):
            if t < PERIOD - 1:
                continue
            js = [j for j in range(t - PERIOD + 1, t - SIDE + 1) if piv[j]]
            if not np.isfinite(close[t]):
                continue
            lv = np.array([low[j] for j in js], dtype=float)
            ok = False
            below = lv[lv <= close[t]]
            if below.size:
                level = below.max()
                if level > 0 and np.sum(np.abs(lv - level) / level * 100.0 <= BAND_PCT) >= 3:
                    ok = True
            if not ok and close[t] > 0 and np.sum(np.abs(lv - close[t]) / close[t] * 100.0 <= BAND_PCT) >= 3:
                ok = True
            res[t] = 1.0 if ok else 0.0
        return res

    n_active = 0
    n_agree = 0
    cases = []  # (coin, day, unusual, absfc)
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 5-bar returns over all windows
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift = float(np.mean(rets)) if rets else np.nan

        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            low = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            reg = df["regime"].astype(str).str.lower().to_numpy() if "regime" in df.columns else np.array([""] * n)
            near = comp_series(df, "tested_low", "last_history_value")
            clus = cluster_ok(low, close)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

            # situation check
            for t in range(n):
                if fc[t] == 0:
                    continue
                n_active += 1
                in_reg = "mean_reversion" in reg[t]
                near_ok = np.isfinite(near[t]) and near[t] > 0
                fall_ok = True if t < H else (np.isfinite(close[t]) and np.isfinite(close[t - H]) and close[t] < close[t - H])
                cl_ok = True if np.isnan(clus[t]) else clus[t] > 0
                if in_reg and near_ok and fall_ok and cl_ok and fc[t] < 0:
                    n_agree += 1

            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for t in range(n):
                m = -fc[t] if fc[t] < 0 else 0.0
                if m <= 0:
                    ref = 0.0
                    continue
                if m - ref >= BAND_BET:
                    bet[t] = True
                    ref = m
                else:
                    ref = min(ref, m)
            # one case per 5-bar grid cell
            for s in range(0, n, H):
                idx = [t for t in range(s, min(s + H, n)) if bet[t]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n or not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                if not np.isfinite(drift) or pd.isna(ts.iloc[t]):
                    continue
                r = close[t + H] / close[t] - 1.0
                cases.append((coin, ts.iloc[t].strftime("%Y-%m-%d"), -(r - drift), abs(fc[t])))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else agreement >= 0.9

    mm_name = "mean short-side unusual 5-bar move (return minus coin drift, short direction)"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and supporting check passing; reject: mean < 0 with t <= -2"
    reading = ("The tests cluster count is not recorded, so it is recomputed from lows (swing low = low under the 2 bars before and "
               "not above the 2 after, confirmed 2 bars later, within the last 90 bars; >=3 within 1.5 % of the nearest low under "
               "the close or of the close), trusting the detector's regime where the window lacks 90 bars of history; cases are "
               "short bets of >=2 forecast points, first per 5-bar grid cell; the plan's 30-distinct-case-days minimum is applied "
               "as 'not observable'; the supporting split puts cases with |forecast| above the median in the upper half and the rest "
               "in the lower half; the t clusters deviations by UTC day with a G/(G-1) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"distinct case days": None},
            "decided_by": "Fewer than 90 % of the bars with a nonzero forecast are short bets on bars where the detector's tested-low "
                          "situation (falling 5-bar close within 1.5 % of a low with at least 3 clustered swing lows) holds.",
            "reading": reading,
        }

    x = np.array([c[2] for c in cases], dtype=float)
    days = [c[1] for c in cases]
    absf = np.array([c[3] for c in cases], dtype=float)
    n_cases = len(x)
    n_days = len(set(days))

    mean = float(np.mean(x)) if n_cases else None
    tval = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(x - mean).groupby(pd.Series(days)).sum().to_numpy()
        G = len(dev)
        var = (G / (G - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
        if var > 0:
            tval = float(mean / np.sqrt(var))

    # supporting check
    sc_val, sc_t, sc_pass = None, None, None
    if n_cases >= 2:
        med = float(np.median(absf))
        up = x[absf > med]
        lo = x[absf <= med]
        if len(up) >= 2 and len(lo) >= 2:
            sc_val = float(np.mean(up) - np.mean(lo))
            tt = stats.ttest_ind(up, lo, equal_var=False)
            sc_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sc_pass = bool(sc_val > 0 and sc_t is not None and sc_t >= 1.0)
        else:
            sc_pass = False
    supporting = {"name": "upper minus lower half (median |forecast|) mean unusual move, Welch t >= 1",
                  "value": sc_val, "passed": sc_pass}
    if sc_t is not None:
        supporting["welch_t"] = sc_t

    counts = {"distinct case days": int(n_days), "cases": int(n_cases)}
    main = {"name": mm_name, "value": mean,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": tval} if tval is not None else None),
            "threshold": thr}
    sit = {"agreement": agreement, "passed": True}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 distinct case days across all coins and windows (%d)." % n_days
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tval >= 2:
        if sc_pass:
            status = "confirmed"
            decided = "The mean short-side unusual move is above 0 with a t of 2 or more, and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule but the supporting check fails, which the plan calls inconclusive."
    elif mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean short-side unusual move is below 0 with a t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The t of the mean short-side unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
