import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    COMP = "broad_fall"

    def _wkey(w):
        try:
            return int(str(w).lstrip("wW"))
        except Exception:
            return 0

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str) and v.strip():
            try:
                return json.loads(v)
            except Exception:
                return None
        return None

    def _comp(df, cid, field):
        col = "debug_info.components.%s.%s" % (cid, field)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse(v)
                if isinstance(d, dict) and isinstance(d.get(cid), dict):
                    x = d[cid].get(field)
                    try:
                        out[i] = float(x)
                    except Exception:
                        pass
        return out

    def _others_share(df, p=3):
        cols = [c for c in df.columns if c.startswith("other_close_")]
        n = len(df)
        if not cols:
            return np.full(n, np.nan)
        M = df[cols].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=float)
        down = np.zeros(n)
        valid = np.zeros(n)
        for i in range(p, n):
            a, b = M[i], M[i - p]
            ok = np.isfinite(a) & np.isfinite(b) & (b > 0)
            valid[i] = ok.sum()
            down[i] = (a[ok] < b[ok]).sum()
        with np.errstate(invalid="ignore", divide="ignore"):
            s = np.where(valid > 0, down / np.where(valid > 0, valid, 1), np.nan)
        s[:p] = np.nan
        return s

    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    n_unknown = 0
    prepared = {}
    for coin in sorted(bars.keys()):
        drift_rets = []
        wins = []
        for w in sorted(bars[coin].keys(), key=_wkey):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            own = np.full(n, np.nan)
            if n > 3:
                own[3:] = close[3:] / close[:-3] - 1.0
            lhv = _comp(df, COMP, "last_history_value")
            share_rec = lhv + 0.5  # centred form: share - 0.5
            share_px = _others_share(df, 3)
            share = np.where(np.isfinite(share_rec), share_rec, share_px)
            ppv = _comp(df, COMP, "post_pipeline_value")

            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                if not (np.isfinite(own[i]) and np.isfinite(share[i])):
                    n_unknown += 1
                    continue
                n_active += 1
                if own[i] < 0 and share[i] > 0.5 and f < 0:
                    n_agree += 1

            for g in range(0, n - H, H):
                if np.isfinite(close[g]) and np.isfinite(close[g + H]) and close[g] > 0:
                    drift_rets.append(close[g + H] / close[g] - 1.0)

            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce").dt.floor("D")
            wins.append((close, fc, ppv, ts))
        prepared[coin] = (wins, float(np.mean(drift_rets)) if drift_rets else np.nan)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9
    reading = ("Own 3-day fall recomputed from closes inside each window and the others' down share read from "
               "broad_fall's last_history_value (+0.5), else recomputed from other_close columns, with active bars "
               "whose 3-day look-back falls before the window's first row left out of the agreement; a case is the "
               "first short bet (|forecast| rising at least 2 points from its lowest short level since the last bet) "
               "in each 10-bar grid cell from each window's first row, measured from that bar's close over 10 bars, "
               "drift is the coin's mean non-overlapping 10-bar return over all its windows, the day-clustered t "
               "uses sqrt(J/(J-1)·Σ_day(Σ deviations)²)/n, and the split puts |post_pipeline_value| above the "
               "median in the upper half.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90% of active bars (forecast not 0) are bars where the coin's 3-day return is "
                           "negative and more than half of the other coins fell over 3 days with a short forecast."
                           if n_active > 0 else "No active bar where the situation could be computed."),
            "reading": reading,
        }

    # ---------------- cases ----------------
    moves, days, mags = [], [], []
    for coin, (wins, drift) in prepared.items():
        if not np.isfinite(drift):
            continue
        for close, fc, ppv, ts in wins:
            n = len(close)
            bet = np.zeros(n, dtype=bool)
            on_short = False
            ref = 0.0
            for i in range(n):
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    mag = -f
                    if not on_short:
                        on_short = True
                        ref = 0.0
                    if mag - ref >= BAND:
                        bet[i] = True
                        ref = mag
                    else:
                        ref = min(ref, mag)
                else:
                    on_short = False
                    ref = 0.0
            for g in range(0, n, H):
                idx = np.where(bet[g:min(g + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = g + int(idx[0])
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                r = close[t + H] / close[t] - 1.0
                moves.append(-(r - drift))
                days.append(ts.iloc[t])
                m = ppv[t]
                mags.append(abs(m) if np.isfinite(m) else abs(fc[t]))

    moves = np.asarray(moves, dtype=float)
    mags = np.asarray(mags, dtype=float)
    n_cases = int(len(moves))
    n_days = int(pd.Series(days).nunique()) if n_cases else 0

    mean = float(np.mean(moves)) if n_cases else None
    tstat = None
    if n_cases >= 2 and n_days >= 2:
        dev = moves - mean
        D = pd.Series(dev).groupby(pd.Series(days).values).sum().to_numpy()
        J = len(D)
        se = np.sqrt(J / (J - 1.0) * np.sum(D ** 2)) / n_cases
        if se > 0:
            tstat = float(mean / se)

    sc_val, sc_pass = None, None
    if n_cases >= 2:
        med = np.median(mags)
        up = moves[mags > med]
        lo = moves[mags <= med]
        if len(up) and len(lo):
            sc_val = float(np.mean(up) - np.mean(lo))
            sc_pass = bool(sc_val >= 0)
        else:
            sc_pass = False

    main = {
        "name": "mean unusual 10-bar move after short bets, signed for a short",
        "value": mean,
        "statistic": {"name": "t of the mean, cases of one day summed", "value": tstat} if tstat is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 and check passed; reject: mean < 0 with t <= -2",
    }
    supp = {"name": "mean unusual move upper |forecast| half minus lower half", "value": sc_val, "passed": sc_pass}
    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = "Fewer than the required 30 cases on at least 30 distinct days."
    elif tstat is None:
        status = "inconclusive"
        decided = "The t could not be computed (zero dispersion), so neither confirm nor reject is met."
    elif mean > 0 and tstat >= 2:
        if sc_pass:
            status = "confirmed"
            decided = "Mean unusual move positive with t >= 2 and the upper |forecast| half moved at least as much as the lower half."
        else:
            status = "inconclusive"
            decided = "Mean unusual move positive with t >= 2 but the supporting check failed, which the plan calls inconclusive."
    elif mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "Mean unusual move negative with t <= -2: the coin rose relative to its drift after broad falls."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
