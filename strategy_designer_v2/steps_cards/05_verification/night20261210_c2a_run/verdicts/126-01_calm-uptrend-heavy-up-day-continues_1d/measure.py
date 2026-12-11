import json
import math

import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30
    COMP = "burst"

    # ---------- helpers ----------
    def to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            mx = np.nanmax(v.values) if len(v) else 0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def comp_raw(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").values.astype(float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].values
            for i, v in enumerate(vals):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            if x is not None:
                                out[i] = float(x)
                        except Exception:
                            pass
        return out

    def window_sort_key(w):
        try:
            return int(str(w).lstrip("w"))
        except Exception:
            return str(w)

    # ---------- pass over the record ----------
    n_active = 0
    n_active_known = 0
    n_agree = 0
    cases = []  # dicts: coin, day, ret, forecast
    coin_grid_returns = {}

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        grid_rets = []
        coin_cases = []
        for w in sorted(wins.keys(), key=window_sort_key):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            vol = pd.to_numeric(df["volume"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            ts = to_time(df["timestamp"])
            n = len(df)

            # --- situation: up close and volume above prior 30-bar mean (bar excluded)
            raw = comp_raw(df)
            prior_mean = pd.Series(vol).shift(1).rolling(30, min_periods=30).mean().values
            vr_re = vol / prior_mean - 1.0
            burst = np.where(np.isfinite(raw), raw, vr_re)
            prev_close = np.concatenate([[np.nan], close[:-1]])
            up = close > prev_close
            known = np.isfinite(burst) & np.isfinite(prev_close) & np.isfinite(close)
            situation = known & up & (burst > 0)

            active = fc != 0
            n_active += int(active.sum())
            ak = active & known
            n_active_known += int(ak.sum())
            n_agree += int((ak & situation & (fc > 0)).sum())

            # --- coin's 5-bar returns on the window's grid (holding the coin)
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)

            # --- bets: forecast rises >= band on the long side from its low since last bet
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            prev_f = 0.0
            for i in range(n):
                f = fc[i]
                if f > 0:
                    if prev_f <= 0:
                        ref = 0.0
                    if f - ref >= BAND:
                        bet[i] = True
                        ref = f
                    else:
                        ref = min(ref, f)
                else:
                    ref = 0.0
                prev_f = f

            # --- one case per 5-bar grid cell (the first bet in the cell)
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if not idx:
                    continue
                i = idx[0]
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                t = ts.iloc[i]
                day = str(t.date()) if pd.notna(t) else "%s_%s_%d" % (coin, w, i)
                coin_cases.append({"coin": coin, "day": day,
                                   "ret": close[i + H] / close[i] - 1.0,
                                   "forecast": float(fc[i]), "time": str(t)})
        drift = float(np.mean(grid_rets)) if grid_rets else np.nan
        coin_grid_returns[coin] = drift
        for c in coin_cases:
            if np.isfinite(drift):
                c["excess"] = c["ret"] - drift
                cases.append(c)

    # ---------- situation check ----------
    agreement = (n_agree / n_active_known) if n_active_known > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)
    situation_check = {"agreement": None if agreement is None else float(agreement), "passed": passed}

    main_name = "mean 5-bar excess return of the cases over the coin's mean 5-bar return, before costs"
    main_thr = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; else inconclusive"
    reading_base = ("A case is the first bet (forecast rise of >= 2 points from its low since the last bet, "
                    "reset at flat) in each 5-bar grid cell of its window, cases without 5 bars left in the "
                    "window are dropped, the median split ranks cases by forecast (ties by time) into equal "
                    "lower and upper halves leaving the middle case out when odd, the day-clustered t uses "
                    "per-day sums of deviations with a D/(D-1) correction, and situation bars whose prior close "
                    "or 30-bar volume mean is not in the record are left out of the agreement.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars checked": int(n_active_known)},
            "decided_by": ("Only %.1f%% of the active bars are up-close bars with volume above the prior 30-bar "
                           "mean held long, below the 90%% required by the plan's situation."
                           % (100.0 * agreement)),
            "reading": reading_base,
        }

    # ---------- main measure ----------
    N = len(cases)
    days = sorted(set(c["day"] for c in cases))
    D = len(days)
    counts = {"cases": int(N), "distinct days": int(D)}

    mean_ex = None
    t_stat = None
    if N > 0:
        x = np.array([c["excess"] for c in cases], dtype=float)
        mean_ex = float(x.mean())
        if D >= 2:
            dev = pd.Series(x - mean_ex).groupby([c["day"] for c in cases]).sum().values
            var = (D / (D - 1.0)) * float(np.sum(dev ** 2)) / (N ** 2)
            se = math.sqrt(var) if var > 0 else 0.0
            if se > 0:
                t_stat = float(mean_ex / se)

    # ---------- supporting check ----------
    diff = None
    if N >= 2:
        order = sorted(range(N), key=lambda k: (cases[k]["forecast"], cases[k]["time"], cases[k]["coin"]))
        half = N // 2
        lower = [cases[k]["excess"] for k in order[:half]]
        upper = [cases[k]["excess"] for k in order[N - half:]]
        if lower and upper:
            diff = float(np.mean(upper) - np.mean(lower))
    supp_pass = None if diff is None else bool(diff > 0)
    supporting = {"name": "upper-half minus lower-half mean excess return (median forecast split)",
                  "value": diff, "passed": supp_pass}

    main = {"name": main_name, "value": mean_ex,
            "statistic": None if t_stat is None else {"name": "t of the mean, cases of one day summed", "value": t_stat},
            "threshold": main_thr}

    # ---------- decision ----------
    if N < MIN_CASES or D < MIN_DAYS:
        status = "not observable"
        if N < MIN_CASES:
            decided = "Fewer than 30 cases (%d), the plan's minimum count, so the data cannot show the idea." % N
        else:
            decided = "Cases fall on fewer than 30 distinct days (%d), the plan's minimum count." % D
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t-statistic cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_stat >= 2 and supp_pass:
        status = "confirmed"
        decided = "The mean excess return is above 0 with t >= 2 and the upper-half minus lower-half difference is above 0."
    elif mean_ex < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean excess return is below 0 with t <= -2."
    elif t_stat >= 2 and mean_ex > 0:
        status = "inconclusive"
        decided = "t >= 2 but the upper-half minus lower-half difference is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t-statistic lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
