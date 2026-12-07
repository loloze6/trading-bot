import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    RAW = "debug_info.components.up_share.last_history_value"

    def wkey(w):
        try:
            return int(str(w).lstrip("w"))
        except Exception:
            return 0

    # ---------- 1. situation check: up day (close above open), long side ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin], key=wkey):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce")
            o = pd.to_numeric(df["open"], errors="coerce")
            h = pd.to_numeric(df["high"], errors="coerce")
            l = pd.to_numeric(df["low"], errors="coerce")
            c = pd.to_numeric(df["close"], errors="coerce")
            rng = h - l
            price_share = pd.Series(np.where(rng > 0, (c - o) / rng.where(rng > 0), np.nan), index=df.index)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                share = raw.where(raw.notna(), price_share)
            else:
                share = price_share
            active = f.notna() & (f != 0)
            situ = share > 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (f > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "slope of 5-bar forward return minus coin's normal 5-bar drift on forecast, at regime grid bars"
    main_thr = "confirm: slope > 0 with day-clustered t >= 2 and bets' mean unusual move > 0; reject: slope < 0 with t <= -2"
    reading = ("Situation = up day (raw up_share > 0, from prices where not recorded) with forecast > 0; normal drift = coin's mean "
               "non-overlapping 5-bar return over all its windows; regression pooled over coins with intercept, t from "
               "day-clustered sandwich errors (small-sample factor G/(G-1)*(N-1)/(N-K)); 'forecast above 0' counted at regime "
               "grid bars; bets = forecast rises >= 2 points from its lowest level since the last bet (from 0 after flat), first "
               "bet in each 5-bar grid cell of each window, all bets regardless of regime column; minimum counts not reached "
               "give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are up days (close above open) with a long "
                           "forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. normal drift per coin ----------
    drift = {}
    for coin in bars:
        rets = []
        for w in bars[coin]:
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(c)
            for i in range(0, n, H):
                if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. grid cases in regime, and bets ----------
    xs, ys, days = [], [], []
    bet_moves, bet_days = [], []
    for coin in sorted(bars):
        d = drift.get(coin, np.nan)
        for w in sorted(bars[coin], key=wkey):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            dstr = ts.dt.strftime("%Y-%m-%d").to_numpy()
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            n = len(c)

            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (rt[i] == "rising" and ra[i] == "agitated"):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0 and np.isfinite(f[i]) and np.isfinite(d)):
                    continue
                xs.append(float(f[i]))
                ys.append(c[i + H] / c[i] - 1.0 - d)
                days.append(dstr[i])

            # bets
            side = 0
            ref = 0.0
            bet_flags = np.zeros(n, dtype=bool)
            for i in range(n):
                v = f[i]
                if not np.isfinite(v) or v == 0:
                    side = 0
                    ref = 0.0
                    continue
                s = 1 if v > 0 else -1
                a = abs(v)
                if s != side:
                    side = s
                    ref = 0.0
                if a - ref >= BAND:
                    bet_flags[i] = True
                    ref = a
                else:
                    ref = min(ref, a)
            for g in range(0, n, H):
                for i in range(g, min(g + H, n)):
                    if bet_flags[i]:
                        if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0 and np.isfinite(d):
                            sgn = 1.0 if f[i] > 0 else -1.0
                            bet_moves.append(sgn * (c[i + H] / c[i] - 1.0 - d))
                            bet_days.append(dstr[i])
                        break

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    n_pos = int((x > 0).sum())
    n_days = int(len(set(days)))

    slope, tval = None, None
    if n_cases >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(n_cases), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        slope = float(beta[1])
        dser = pd.Series(days)
        groups = dser.factorize()[0]
        G = int(groups.max() + 1)
        meat = np.zeros((2, 2))
        for gi in range(G):
            m = groups == gi
            sg = X[m].T @ e[m]
            meat += np.outer(sg, sg)
        if G > 1 and n_cases > 2:
            cfac = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
            V = cfac * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    bm = np.asarray(bet_moves, dtype=float)
    bet_mean = float(bm.mean()) if len(bm) else None
    sup_pass = bool(bet_mean is not None and bet_mean > 0)

    counts = {
        "grid cases in the regime": n_cases,
        "grid cases in the regime with forecast above 0": n_pos,
        "days of the grid cases": n_days,
        "bets (one per grid cell)": int(len(bm)),
    }

    if n_cases < 100 or n_pos < 30:
        status = "not observable"
        decided_by = ("The plan's minimum of 100 grid cases in the regime, of which at least 30 with a forecast above 0, "
                      "is not reached (%d cases, %d above 0)." % (n_cases, n_pos))
    elif slope is None or tval is None:
        status = "inconclusive"
        decided_by = "The slope or its t could not be computed (no spread in the forecast or too few days), so neither rule is met."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided_by = "The slope is positive with t >= 2 and the bets' mean unusual 5-bar move is above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided_by = "The slope is positive with t >= 2 but the bets' mean unusual move is not above 0 (inconclusive rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided_by = "The slope is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, day-clustered errors", "value": tval} if tval is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "mean unusual 5-bar move over bets (forecast rises >= 2, one per grid cell) above 0",
            "value": bet_mean,
            "passed": sup_pass if bet_mean is not None else False,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
