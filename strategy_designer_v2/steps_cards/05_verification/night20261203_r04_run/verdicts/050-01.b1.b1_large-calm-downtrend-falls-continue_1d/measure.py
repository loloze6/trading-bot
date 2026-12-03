import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    FC = "forecast"
    RAW = "debug_info.components.scaled_fall.last_history_value"

    def _wk_fall(df):
        # raw component value: recorded where the slot was active, else recomputed from prices in the window
        close = df["close"].astype(float)
        r7 = close / close.shift(7) - 1.0
        vol = close.pct_change().rolling(30).std() * np.sqrt(7.0)
        recomputed = r7 / vol.replace(0.0, np.nan)
        if RAW in df.columns:
            rec = pd.to_numeric(df[RAW], errors="coerce")
            return rec.where(rec.notna(), recomputed)
        return recomputed

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df[FC], errors="coerce").fillna(0.0).values
            val = _wk_fall(df).values
            active = fc != 0
            situ = np.where(np.isnan(val), False, val <= -1.0 + 1e-9)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean excess short 5-bar return of the short bets (coin return minus its normal 5-bar drift, negated)"
    main_thr = "confirm: mean > 0 with day-clustered t >= 2 and check > 0; reject: mean < 0 with t <= -2"
    reading = ("Situation checked as the raw wk_fall value <= -1 with a negative forecast (the regime is left to the regime "
               "columns); a case is the first short bet (forecast falling at least 2 points below its least-negative level "
               "since the last short bet, reset at flat or long) in each 5-bar grid cell of a window, its return taken from "
               "that bet's close to 5 bars later inside the window; the coin's drift is the mean of its non-overlapping 5-bar "
               "returns on the grid of all its windows; the t clusters cases by UTC date with a G/(G-1) correction; the "
               "check splits cases into absolute forecast above the median versus at or below it.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "independent case-days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with the 7-day "
                           "volatility-scaled return at most -1, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, ret, absfc)
    for coin, wins in bars.items():
        # normal drift of the coin over all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df[FC], errors="coerce").fillna(0.0).values
            c = df["close"].astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            # short bets
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                f = fc[i]
                if f >= 0:
                    ref = 0.0
                    continue
                m = -f
                if m - ref >= BAND - 1e-12:
                    bet[i] = True
                    ref = m
                else:
                    ref = min(ref, m)
            # one per grid cell
            for start in range(0, n, H):
                idx = np.where(bet[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H])) or c[t] == 0:
                    continue
                r = c[t + H] / c[t] - 1.0
                cases.append((coin, ts.iloc[t].strftime("%Y-%m-%d"), -(r - drift), abs(fc[t])))

    n_cases = len(cases)
    days = sorted(set(cd[1] for cd in cases))
    n_days = len(days)
    counts = {"independent case-days": int(n_days), "cases": int(n_cases)}

    mean = None
    tstat = None
    check_val = None
    check_pass = None
    if n_cases > 0:
        x = np.array([cd[2] for cd in cases], dtype=float)
        d = np.array([cd[1] for cd in cases])
        mean = float(x.mean())
        dev = x - mean
        S = pd.Series(dev).groupby(d).sum().values
        G = len(S)
        if G > 1:
            var = (G / (G - 1.0)) * float(np.sum(S ** 2)) / (n_cases ** 2)
            se = np.sqrt(var)
            tstat = float(mean / se) if se > 0 else None
        a = np.array([cd[3] for cd in cases], dtype=float)
        med = float(np.median(a))
        big = x[a > med]
        small = x[a <= med]
        if len(big) > 0 and len(small) > 0:
            check_val = float(big.mean() - small.mean())
            check_pass = bool(check_val > 0)
        else:
            check_pass = False

    if n_days < 30:
        status = "not observable"
        decided = f"Fewer than 30 independent case-days in total ({n_days}), the plan's minimum count."
    elif tstat is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tstat >= 2 and check_pass:
        status = "confirmed"
        decided = "The mean excess short return is above 0 with t >= 2 and the larger-minus-smaller half difference is above 0."
    elif mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "The mean excess short return is below 0 with t <= -2: the coin reverses upward after large scaled falls."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check (larger half minus smaller half) is at or below 0."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": None if tstat is None else {"name": "t of the mean, cases of each day taken together", "value": tstat},
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "mean excess short return, larger half of |forecast| minus smaller half",
            "value": check_val,
            "passed": check_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
