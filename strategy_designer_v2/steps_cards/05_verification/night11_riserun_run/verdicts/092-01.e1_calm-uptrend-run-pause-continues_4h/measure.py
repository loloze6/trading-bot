import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 18
    BAND = 2.0
    MIN_CASES = 100
    MIN_DAYS = 30
    RUN_COL = "debug_info.components.run_len.last_history_value"

    def to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            unit = "ms" if np.nanmax(np.abs(v.values)) > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            rl = (pd.to_numeric(df[RUN_COL], errors="coerce").values.astype(float)
                  if RUN_COL in df.columns else np.full(len(df), np.nan))
            n = len(close)
            sit = np.zeros(n, dtype=bool)
            for t in range(n):
                if t >= 2 and np.isfinite(close[t]) and np.isfinite(close[t - 1]) and np.isfinite(close[t - 2]):
                    # the first down bar after an unbroken run of rising bars (run length >= 1)
                    sit[t] = (close[t] < close[t - 1]) and (close[t - 1] > close[t - 2])
                elif t == 1 and np.isfinite(close[t]) and np.isfinite(close[t - 1]):
                    sit[t] = (close[t] < close[t - 1]) and np.isfinite(rl[t]) and rl[t] >= 1
                else:
                    sit[t] = np.isfinite(rl[t]) and rl[t] >= 1
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    if agreement is not None and agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation, long": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long positions on the first "
                           "down bar after a run of rising bars, as the plan's Fidelity requires."),
            "reading": "The situation is recomputed from closes (down close after a rising close), with the recorded run length used only where the prices before a window's first bars are missing.",
        }
    sit_check = {"agreement": (float(agreement) if agreement is not None else None),
                 "passed": True}

    # ---------- 2. criterion ----------
    case_moves, case_days, case_runs = [], [], []
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 18-bar returns over all the coin's windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            rl = (pd.to_numeric(df[RUN_COL], errors="coerce").values.astype(float)
                  if RUN_COL in df.columns else np.full(len(df), np.nan))
            ts = to_time(df["timestamp"]).reset_index(drop=True)
            n = len(c)
            # long bets: a rise of the forecast of at least the band from its lowest long level since the last bet
            bet = np.zeros(n, dtype=bool)
            base = 0.0
            for t in range(n):
                f = fc[t]
                if f <= 0:
                    base = 0.0
                    continue
                if f - base >= BAND:
                    bet[t] = True
                    base = f
                else:
                    base = min(base, f)
            # once per 18-bar grid cell: the first bet of the cell
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n or not (np.isfinite(c[t]) and np.isfinite(c[t + H])) or c[t] <= 0:
                    continue
                r = c[t + H] / c[t] - 1.0
                case_moves.append(r - drift)
                tt = ts.iloc[t]
                case_days.append(str(tt.date()) if pd.notna(tt) else "nat")
                case_runs.append(rl[t])

    x = np.array(case_moves, dtype=float)
    days = np.array(case_days)
    runs = np.array(case_runs, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(np.unique(days))) if n_cases else 0

    mean = float(np.mean(x)) if n_cases else None
    t_main = None
    if n_cases >= 2 and n_days >= 2:
        dev = x - mean
        s = pd.Series(dev).groupby(days).sum().values
        se = np.sqrt(np.sum(s ** 2) * n_days / (n_days - 1)) / n_cases
        t_main = float(mean / se) if se > 0 else None

    diff, welch_t = None, None
    ok = np.isfinite(runs)
    if ok.sum() >= 2:
        med = float(np.median(runs[ok]))
        longer = x[ok & (runs > med)]
        shorter = x[ok & (runs <= med)]
        if len(longer) >= 1 and len(shorter) >= 1:
            diff = float(np.mean(longer) - np.mean(shorter))
        if len(longer) >= 2 and len(shorter) >= 2:
            tt = stats.ttest_ind(longer, shorter, equal_var=False)
            welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
    supp_pass = (diff > 0) if diff is not None else None

    main = {
        "name": "mean unusual 18-bar move per long case, before costs",
        "value": mean,
        "statistic": ({"name": "t of the mean, cases of one day pooled", "value": t_main}
                      if t_main is not None else None),
        "threshold": "confirm: mean > 0 with t >= 2; reject: t <= -2",
    }
    supp = {"name": "mean unusual move, longer-run half minus shorter-run half",
            "value": diff, "passed": supp_pass,
            "welch_t": welch_t}
    supp = {"name": supp["name"] + (f" (Welch t {welch_t:.3f})" if welch_t is not None else ""),
            "value": diff, "passed": supp_pass}
    counts = {"cases": n_cases, "distinct days": n_days}
    reading = ("Cases are the first long bet (forecast rise >= 2 from its lowest long level since the last bet) "
               "in each 18-bar grid cell of a window, whose 18-bar return stays inside the window; the longer-run half is "
               "run_len strictly above the median and the shorter-run half at or below it; the day-pooled t sums "
               "deviations from the mean per UTC day of the signal bar with a D/(D-1) correction.")

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {"status": "not observable", "situation_check": sit_check, "main_measure": main,
                "supporting_check": supp, "counts": counts,
                "decided_by": f"The plan's minimum of {MIN_CASES} cases on {MIN_DAYS} distinct days is not reached "
                              f"({n_cases} cases on {n_days} days).",
                "reading": reading}

    if (t_main is not None and t_main <= -2) or (welch_t is not None and welch_t <= -2):
        status = "rejected"
        decided = ("Reject: the mean unusual move has t <= -2, or the longer-run half minus the shorter-run half "
                   "has Welch t <= -2.")
    elif mean is not None and mean > 0 and t_main is not None and t_main >= 2 and supp_pass:
        status = "confirmed"
        decided = ("Confirm: the mean unusual move is above 0 with t >= 2 and the longer-run half beats the "
                   "shorter-run half.")
    else:
        status = "inconclusive"
        if t_main is not None and t_main >= 2 and mean > 0:
            decided = "Inconclusive: main t >= 2 but the longer-run half does no better than the shorter-run half."
        else:
            decided = "Inconclusive: the main t lies between -2 and 2 and no reject rule is met."

    return {"status": status, "situation_check": sit_check, "main_measure": main,
            "supporting_check": supp, "counts": counts, "decided_by": decided, "reading": reading}
