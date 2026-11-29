import numpy as np
import pandas as pd

COMP = "debug_info.components.low_prox.last_history_value"
H = 5


def _window_frame(df):
    d = df.copy()
    if "timestamp" in d.columns:
        d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
        d = d.sort_values("timestamp", kind="mergesort")
    return d.reset_index(drop=True)


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = {}
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            d = _window_frame(bars[coin][w])
            frames[(coin, w)] = d
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            raw = (pd.to_numeric(d[COMP], errors="coerce").values.astype(float)
                   if COMP in d.columns else np.full(len(d), np.nan))
            regime = d["regime"].astype(str).values if "regime" in d.columns else np.array([""] * len(d))
            n = len(d)
            # choppy profile: 60-bar price evolution within [-10, 10] %, recomputed from prices
            # where 60 earlier bars of the window exist; otherwise the detector's recorded regime
            choppy = np.zeros(n, dtype=bool)
            for i in range(n):
                if i >= 60 and np.isfinite(close[i]) and np.isfinite(close[i - 60]) and close[i - 60] > 0:
                    pe = (close[i] / close[i - 60] - 1.0) * 100.0
                    choppy[i] = (-10.0 <= pe <= 10.0)
                else:
                    choppy[i] = (regime[i] == "unknown")
            # graded closeness to the 30-day closing low: a recorded proximity 1/(1+D) > 0
            near = np.isfinite(raw) & (raw > 0) & (raw <= 1.0 + 1e-9)
            active = np.isfinite(fc) & (fc != 0)
            agree = active & near & choppy & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "mean short gain (-forecast/10) x -(5-day return - coin mean 5-day return)"
    threshold = "confirm t >= 2 over >= 100 cases with supporting difference < 0; reject t <= -2 over >= 100 cases"
    reading = ("Choppy profile taken as a 60-bar close change within +/-10 % (recomputed from the window's prices, "
               "the recorded regime 'unknown' where 60 earlier bars are missing) and closeness as any recorded proximity "
               "above 0; the coin's mean 5-day return is the mean over the non-overlapping 5-bar grid of all its windows; "
               "the day-grouped t sums deviations per calendar day with a G/(G-1) correction; thirds are split by rank of "
               "|forecast| (stable sort) into three near-equal groups; the plan's 'fewer than 100 cases' is reported as "
               "not observable per the workflow.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "cases": None},
            "decided_by": ("Only %.1f %% of the active bars are short bars in the choppy profile with a close graded "
                           "by closeness to its 30-day low, below the 90 %% the plan's situation needs." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin mean 5-day return over all windows (non-overlapping grid)
    coin_rets = {}
    cases = []
    for (coin, w), d in frames.items():
        close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
        fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
        ts = d["timestamp"] if "timestamp" in d.columns else pd.Series([pd.NaT] * len(d))
        n = len(d)
        for i in range(0, n, H):
            if i + H >= n:
                break
            c0, c1 = close[i], close[i + H]
            if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                continue
            r = c1 / c0 - 1.0
            coin_rets.setdefault(coin, []).append(r)
            if np.isfinite(fc[i]) and fc[i] < 0:
                t0 = ts.iloc[i]
                day = str(pd.Timestamp(t0).date()) if pd.notna(t0) else "%s_%s_%d" % (coin, w, i)
                cases.append((coin, day, fc[i], r))
    coin_mu = {c: float(np.mean(v)) for c, v in coin_rets.items() if len(v) > 0}

    rows = []
    for coin, day, f, r in cases:
        ex = r - coin_mu[coin]
        gain = (-f / 10.0) * (-ex)
        rows.append((day, f, ex, gain))
    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)

    mean_gain = None
    t_val = None
    if n_cases > 0:
        g = np.array([r[3] for r in rows])
        mean_gain = float(g.mean())
        dev = pd.Series(g - mean_gain).groupby([r[0] for r in rows]).sum().values
        G = len(dev)
        if G > 1:
            se = np.sqrt(np.sum(dev ** 2) * G / (G - 1)) / n_cases
            t_val = float(mean_gain / se) if se > 0 else None

    diff = None
    if n_cases >= 3:
        sizes = np.abs(np.array([r[1] for r in rows]))
        exs = np.array([r[2] for r in rows])
        order = np.argsort(sizes, kind="mergesort")
        parts = np.array_split(order, 3)
        diff = float(exs[parts[2]].mean() - exs[parts[0]].mean())
    sup_pass = (diff < 0) if diff is not None else None

    counts = {"cases": int(n_cases), "days": int(n_days)}

    if n_cases < 100:
        status = "not observable"
        decided = "Only %d grid cases with forecast below 0, fewer than the plan's minimum of 100." % n_cases
    elif t_val is not None and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean short gain has t >= 2 over at least 100 cases and the largest-minus-smallest third difference is below 0."
    elif t_val is not None and t_val <= -2:
        status = "rejected"
        decided = "The mean short gain has t <= -2 over at least 100 cases."
    elif t_val is not None and t_val >= 2:
        status = "inconclusive"
        decided = "The mean short gain has t >= 2 but the supporting difference is 0 or more."
    else:
        status = "inconclusive"
        decided = "The mean short gain's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_gain,
                         "statistic": ({"name": "day-grouped t of the mean", "value": t_val} if t_val is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess 5-day return, largest third minus smallest third by forecast size",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
