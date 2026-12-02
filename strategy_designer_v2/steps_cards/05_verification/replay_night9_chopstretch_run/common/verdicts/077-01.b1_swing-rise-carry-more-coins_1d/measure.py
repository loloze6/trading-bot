import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 7          # horizon in bars
    BAND = 2.0     # a case: a forecast rise of at least 2 points
    GATE = 2.0     # the situation: swing-scaled 14-day return >= 2
    MIN_DAYS = 30  # the plan's minimum count of days with cases

    def _get_vsr_recorded(df):
        col = "debug_info.components.vsr.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                val = np.nan
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    comp = d.get("vsr")
                    if isinstance(comp, str):
                        try:
                            comp = json.loads(comp)
                        except Exception:
                            comp = None
                    if isinstance(comp, dict):
                        x = comp.get("last_history_value")
                        try:
                            val = float(x) if x is not None else np.nan
                        except Exception:
                            val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    def _vsr_from_prices(close):
        r1 = close.pct_change()
        vol = r1.rolling(30, min_periods=30).std()
        r14 = close / close.shift(14) - 1.0
        return r14 / (vol * np.sqrt(14.0))

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            vsr = _get_vsr_recorded(df)
            vsr = vsr.where(vsr.notna(), _vsr_from_prices(close))
            prepared[(coin, w)] = (df, close, fc)
            active = fc != 0
            n_active += int(active.sum())
            ok = active & (fc > 0) & (vsr >= GATE - 1e-9)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean unusual 7-day move per case (return minus coin's normal 7-day drift)"
    thr = "mean > 0 with day-clustered t >= 2 to confirm; mean < 0 with t <= -2 to reject; at least 30 days with cases"
    sup_name = "mean unusual move of cases at/above median forecast minus below median"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"days with cases": None, "cases": None},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are long bars where the "
                           "14-day swing-scaled return is at least 2, as the plan's situation requires."),
            "reading": "Situation taken as vsr last_history_value >= 2.0 (recomputed from closes where not recorded) with a positive forecast.",
        }

    # ---------- 2. normal drift per coin ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w in wins.keys():
            if (coin, w) not in prepared:
                continue
            _, close, _ = prepared[(coin, w)]
            c = close.values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. cases ----------
    cases = []  # (day, unusual, forecast)
    for (coin, w), (df, close, fc) in prepared.items():
        f = fc.values
        c = close.values
        n = len(f)
        bets = np.zeros(n, dtype=bool)
        low = 0.0
        for i in range(n):
            if f[i] > 0:
                if f[i] - low >= BAND - 1e-12:
                    bets[i] = True
                    low = f[i]
                else:
                    low = min(low, f[i])
            else:
                low = 0.0
        if "regime_trend" in df.columns and "regime_agitation" in df.columns:
            in_reg = ((df["regime_trend"].astype(str) == "choppy") &
                      (df["regime_agitation"].astype(str) == "calm")).values
        else:
            in_reg = np.ones(n, dtype=bool)
        ts = pd.to_datetime(df["timestamp"], utc=True)
        seen_cells = set()
        for i in range(n):
            if not bets[i] or not in_reg[i]:
                continue
            cell = i // H
            if cell in seen_cells:
                continue
            seen_cells.add(cell)
            if i + H >= n:
                continue
            if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                continue
            if not np.isfinite(drift.get(coin, np.nan)):
                continue
            u = (c[i + H] / c[i] - 1.0) - drift[coin]
            cases.append((ts.iloc[i].strftime("%Y-%m-%d"), float(u), float(f[i])))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)

    mean_u = None
    t_val = None
    if n_cases > 0:
        u_arr = np.array([u for _, u, _ in cases])
        mean_u = float(u_arr.mean())
        if n_days >= 2:
            dev = pd.Series(u_arr - mean_u, index=[d for d, _, _ in cases])
            s_day = dev.groupby(level=0).sum().values
            var_mean = (s_day ** 2).sum() / (n_cases ** 2) * n_days / (n_days - 1)
            se = np.sqrt(var_mean)
            t_val = float(mean_u / se) if se > 0 else None

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        fvals = np.array([fv for _, _, fv in cases])
        u_arr = np.array([u for _, u, _ in cases])
        med = np.median(fvals)
        hi = u_arr[fvals >= med]
        lo = u_arr[fvals < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    # ---------- 4. decision ----------
    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} days with cases, fewer than the plan's minimum of 30."
    elif mean_u is not None and t_val is not None and mean_u > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean unusual move above 0 with t >= 2 over at least 30 days with cases, and the larger-forecast cases show the larger mean unusual move."
        else:
            status = "inconclusive"
            decided = "t is 2 or more but the cases at or above the median forecast do not show the larger mean unusual move."
    elif mean_u is not None and t_val is not None and mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2 over at least 30 days with cases."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day taken together", "value": t_val},
            "threshold": thr,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": {"days with cases": int(n_days), "cases": int(n_cases)},
        "decided_by": decided,
        "reading": ("A case is the first long bet (forecast rise >= 2 from its lowest level since the last bet, reset at flat) "
                    "in each 7-bar grid cell of its window, kept only on choppy-calm bars per the record's regime columns and "
                    "only when 7 bars follow in the window, with the drift the mean of the coin's non-overlapping 7-bar returns "
                    "over all its windows and the day-clustered t using a D/(D-1) correction."),
    }
