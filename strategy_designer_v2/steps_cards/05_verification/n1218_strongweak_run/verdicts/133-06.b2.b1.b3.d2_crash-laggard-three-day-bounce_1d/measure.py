import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MKT_THR = -0.05

    def wkey(w):
        try:
            return int(str(w).lstrip("w"))
        except Exception:
            return 0

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    per_window = {}
    for coin in sorted(bars):
        for w in sorted(bars[coin], key=wkey):
            df = bars[coin][w].reset_index(drop=True).copy()
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            # recomputed market move: mean one-bar log move of the coin and the other coins
            moves = [np.log(close / close.shift(1))]
            k = 1
            while f"other_close_{k}" in df.columns:
                oc = pd.to_numeric(df[f"other_close_{k}"], errors="coerce").astype(float)
                moves.append(np.log(oc / oc.shift(1)))
                k += 1
            mv = pd.concat(moves, axis=1)
            mkt_re = mv.mean(axis=1, skipna=True)
            rel_re = moves[0] - mkt_re
            # raw values recorded by the engine where present, recomputed elsewhere
            c_mkt = "debug_info.components.crash.last_history_value"
            c_rel = "debug_info.components.lag.last_history_value"
            mkt = pd.to_numeric(df[c_mkt], errors="coerce") if c_mkt in df.columns else pd.Series(np.nan, index=df.index)
            rel = pd.to_numeric(df[c_rel], errors="coerce") if c_rel in df.columns else pd.Series(np.nan, index=df.index)
            mkt = mkt.where(mkt.notna(), mkt_re)
            rel = rel.where(rel.notna(), rel_re)
            situ = (mkt <= MKT_THR) & (rel < 0.0)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())
            per_window[(coin, w)] = (df, close, fc)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean excess 3-bar return of cases (coin return minus its normal 3-bar drift)"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and check passing; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "distinct crash days carrying cases": 0},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the market's one-day "
                           "move is at or below -5% and the coin lags it" if n_active > 0
                           else "The forecast is never non-zero, so the book never takes the plan's situation."),
            "reading": "Situation taken from the recorded raw component values (market move and coin-against-market), "
                       "recomputed from closes where missing; expected side long.",
        }

    # ---------- 2. criterion ----------
    # normal drift per coin: mean non-overlapping 3-bar return over all windows
    drift = {}
    for coin in bars:
        rets = []
        for w in bars[coin]:
            if (coin, w) not in per_window:
                continue
            _, close, _ = per_window[(coin, w)]
            c = close.values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, forecast, excess)
    for (coin, w), (df, close, fc) in per_window.items():
        f = fc.values
        c = close.values
        n = len(f)
        ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
        # bets on the long side: rise of the forecast of at least the band from its lowest level since the last bet
        bet = np.zeros(n, dtype=bool)
        ref = 0.0
        for i in range(n):
            if f[i] <= 0:
                ref = 0.0
                continue
            if f[i] - ref >= BAND:
                bet[i] = True
                ref = f[i]
            else:
                ref = min(ref, f[i])
        for start in range(0, n, H):
            idx = [i for i in range(start, min(start + H, n)) if bet[i]]
            if not idx:
                continue
            i = idx[0]
            if i + H >= n or not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                continue
            if not np.isfinite(drift.get(coin, np.nan)):
                continue
            ex = (c[i + H] / c[i] - 1.0) - drift[coin]
            day = ts.iloc[i].normalize() if pd.notna(ts.iloc[i]) else None
            cases.append((str(day), float(f[i]), float(ex)))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)
    counts = {"distinct crash days carrying cases": n_days, "cases": n_cases}

    mean_ex = None
    t = None
    if n_cases > 0:
        ex = np.array([e for _, _, e in cases])
        mean_ex = float(ex.mean())
        dev = pd.Series(ex - mean_ex, index=[d for d, _, _ in cases]).groupby(level=0).sum()
        G = len(dev)
        if G > 1:
            se = np.sqrt(G / (G - 1) * float((dev.values ** 2).sum())) / n_cases
            t = float(mean_ex / se) if se > 0 else None

    # supporting check
    sc_val = None
    sc_pass = None
    if n_cases > 0:
        fv = np.array([x for _, x, _ in cases])
        ev = np.array([e for _, _, e in cases])
        med = np.median(fv)
        hi = ev[fv > med]
        lo = ev[fv < med]
        if len(hi) > 0 and len(lo) > 0:
            sc_val = float(hi.mean() - lo.mean())
            sc_pass = bool(sc_val > 0)
        else:
            sc_pass = False

    reading = ("A case is the first bet (forecast rise of at least 2 points on the long side) in each 3-bar grid cell "
               "of a window, its return taken from the bet bar's close; the t sums deviations per UTC day with a "
               "G/(G-1) correction; the plan's 'fewer than 30 distinct crash days' is applied as the minimum count; "
               "cases at the median forecast are left out of the supporting check.")

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct crash days carry cases, fewer than the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither confirm nor reject is met."
    elif mean_ex > 0 and t >= 2 and sc_pass:
        status = "confirmed"
        decided = "The mean excess 3-bar return is positive with t >= 2 and the supporting check passes."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess 3-bar return is negative with t <= -2."
    elif mean_ex > 0 and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails (above-median forecasts do not earn more)."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess 3-bar return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t} if t is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean excess return above-median forecast minus below-median",
            "value": sc_val,
            "passed": sc_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
