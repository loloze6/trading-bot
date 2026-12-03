import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    PUSH_MIN = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30
    EPS = 1e-9

    def _to_dict(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def _recorded_push(df):
        n = len(df)
        out = np.full(n, np.nan)
        flat = "debug_info.components.push_size.last_history_value"
        if flat in df.columns:
            out = pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].tolist()
            for i, v in enumerate(col):
                if not np.isnan(out[i]):
                    continue
                d = _to_dict(v)
                if not d:
                    continue
                c = d.get("push_size")
                if isinstance(c, str):
                    c = _to_dict(c)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x)
                    except Exception:
                        pass
        return out

    def _recomputed_push(close):
        low3 = close.rolling(3, min_periods=3).min()
        vol = close.pct_change().rolling(30, min_periods=30).std()
        return ((close - low3) / low3 / vol).to_numpy(dtype=float)

    # ---------- situation check + collection ----------
    n_active = 0
    n_agree = 0
    cases = []  # (coin, day, fwd_ret, forecast)
    drift_by_coin = {}

    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            cvals = close.to_numpy(dtype=float)
            n = len(df)

            # normal drift grid (positions 0, H, 2H, ...)
            for t in range(0, n - H, H):
                a, b = cvals[t], cvals[t + H]
                if np.isfinite(a) and np.isfinite(b) and a != 0:
                    coin_grid_rets.append(b / a - 1.0)

            # situation check
            rec = _recorded_push(df)
            rcp = _recomputed_push(close)
            push = np.where(np.isfinite(rec), rec, rcp)
            for t in range(n):
                if fc[t] != 0:
                    n_active += 1
                    if fc[t] > 0 and np.isfinite(push[t]) and push[t] >= PUSH_MIN - EPS:
                        n_agree += 1

            # bets: rise of the long forecast of at least the band from its
            # lowest level since the last bet (from 0 after a flat)
            base = 0.0
            prev_pos = False
            taken_cells = set()
            for t in range(n):
                f = fc[t]
                if f > 0:
                    if not prev_pos:
                        base = 0.0
                    if f - base >= BAND - EPS:
                        cell = t // H
                        if cell not in taken_cells:
                            taken_cells.add(cell)
                            if t + H < n:
                                a, b = cvals[t], cvals[t + H]
                                if np.isfinite(a) and np.isfinite(b) and a != 0:
                                    coin_cases.append(
                                        (ts.iloc[t].normalize(), b / a - 1.0, f))
                        base = f
                    else:
                        base = min(base, f)
                    prev_pos = True
                else:
                    base = 0.0
                    prev_pos = False

        drift = float(np.mean(coin_grid_rets)) if coin_grid_rets else np.nan
        drift_by_coin[coin] = drift
        for day, r, f in coin_cases:
            if np.isfinite(drift):
                cases.append((coin, day, r - drift, f))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean excess 3-bar return of cases over the coin's normal 3-bar drift"
    threshold = "confirm: mean > 0 with t >= 2 and larger-forecast half beats smaller; reject: mean < 0 with t <= -2"
    reading = ("Situation checked as push_size (recorded last_history_value, recomputed from closes where missing) >= 2 with "
               "forecast > 0, regime left to the record; cases are long bets (forecast rise >= 2 from its low since the last bet, "
               "from 0 after flat), first per 3-bar cell of each window, not further filtered by regime columns; t clusters "
               "deviations by UTC day with a D/(D-1) correction; halves are forecast > median versus forecast <= median; "
               "the plan's 30-case/30-day minimum is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "days": None},
            "decided_by": ("Only %.1f%% of bars with a nonzero forecast are long bars where the close stands at least 2 "
                           "30-day swings above its 3-day closing low, below the 90%% needed." % (100 * agreement)),
            "reading": reading,
        }

    n_cases = len(cases)
    days = sorted(set(c[1] for c in cases))
    n_days = len(days)

    mean_x = None
    t_stat = None
    supp_val = None
    supp_pass = None
    if n_cases > 0:
        x = np.array([c[2] for c in cases], dtype=float)
        f = np.array([c[3] for c in cases], dtype=float)
        d = [c[1] for c in cases]
        mean_x = float(np.mean(x))
        e = x - mean_x
        sums = pd.Series(e).groupby(pd.Series(d)).sum().to_numpy(dtype=float)
        D = len(sums)
        if D > 1:
            var_mean = (D / (D - 1.0)) * float(np.sum(sums ** 2)) / (n_cases ** 2)
            if var_mean > 0:
                t_stat = float(mean_x / np.sqrt(var_mean))
        med = float(np.median(f))
        hi = x[f > med]
        lo = x[f <= med]
        if len(hi) > 0 and len(lo) > 0:
            supp_val = float(np.mean(hi) - np.mean(lo))
            supp_pass = bool(supp_val > 0)
        else:
            supp_pass = False

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The plan's minimum of %d cases on %d separate days is not reached (%d cases on %d days)."
                   % (MIN_CASES, MIN_DAYS, n_cases, n_days))
    elif t_stat is not None and mean_x > 0 and t_stat >= 2 and supp_pass:
        status = "confirmed"
        decided = "Confirm: the mean excess 3-bar return is positive with t >= 2 and the larger-forecast half beats the smaller half."
    elif t_stat is not None and mean_x < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Reject: the mean excess 3-bar return is negative with t <= -2."
    else:
        status = "inconclusive"
        if t_stat is not None and t_stat >= 2 and not supp_pass:
            decided = "Inconclusive: t >= 2 but the larger-forecast half does not beat the smaller half."
        else:
            decided = "Inconclusive: the t of the mean excess 3-bar return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_x,
            "statistic": None if t_stat is None else {"name": "t of the mean, cases clustered by day", "value": t_stat},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess return, larger-forecast half minus smaller half (> 0)",
            "value": supp_val,
            "passed": supp_pass,
        },
        "counts": {"cases": int(n_cases), "days": int(n_days)},
        "decided_by": decided,
        "reading": reading,
    }
