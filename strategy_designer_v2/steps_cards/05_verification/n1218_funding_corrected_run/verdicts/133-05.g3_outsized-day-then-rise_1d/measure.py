import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    UP = "debug_info.components.move_up.last_history_value"
    DN = "debug_info.components.move_down.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation: the day's move is not zero, up or down. Its size is |rise| + |fall| in 20-day std units.
    # Expected side: long (the outcome is a rise).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            ret1 = close / close.shift(1) - 1.0

            up = pd.to_numeric(df[UP], errors="coerce") if UP in df.columns else pd.Series(np.nan, index=df.index)
            dn = pd.to_numeric(df[DN], errors="coerce") if DN in df.columns else pd.Series(np.nan, index=df.index)
            size = up.abs() + dn.abs()
            have_raw = up.notna() & dn.notna()

            # Where the components were not recorded, recompute the move from prices.
            situation = pd.Series(False, index=df.index)
            situation[have_raw] = size[have_raw] > 0
            no_raw = ~have_raw
            situation[no_raw] = ret1[no_raw].notna() & (ret1[no_raw] != 0)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    threshold_txt = "confirm if t >= 2 (top minus bottom), reject if t <= -2, otherwise inconclusive; at least 300 grid cases in each group"
    main_name = "top third minus bottom third of forecast: mean excess 5-bar return"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on the long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars with a non-zero daily move "
                           "carrying a positive (long) forecast, as the plan's Fidelity requires."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_rows.append((coin, w, t, float(fc[t]) if np.isfinite(fc[t]) else np.nan, c1 / c0 - 1.0))
        if not coin_rows:
            continue
        r = np.array([x[4] for x in coin_rows], dtype=float)
        coin_mean = float(np.mean(r))  # coin's mean 5-bar return over all its windows (same grid)
        for (c, w, t, f, ret) in coin_rows:
            rows.append((c, w, t, f, ret - coin_mean))

    cases = pd.DataFrame(rows, columns=["coin", "window", "pos", "forecast", "excess"])
    cases = cases.dropna(subset=["forecast", "excess"])
    # deterministic order before ranking (stable tie-break)
    cases = cases.sort_values(["coin", "window", "pos"], kind="mergesort").reset_index(drop=True)
    cases = cases.sort_values("forecast", kind="mergesort").reset_index(drop=True)

    N = len(cases)
    k = N // 3
    bottom = cases["excess"].iloc[:k].values if k > 0 else np.array([])
    top = cases["excess"].iloc[N - k:].values if k > 0 else np.array([])

    counts = {"grid cases": int(N), "top third cases": int(len(top)), "bottom third cases": int(len(bottom))}
    reading = ("Thirds are formed by ranking all pooled grid cases by forecast (stable tie-break by coin, window, "
               "position) and taking the lowest and highest floor(N/3) cases; the coin's mean 5-bar return is the mean "
               "over its non-overlapping 5-bar grid returns of all its windows.")

    if len(top) < 300 or len(bottom) < 300:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 300 grid cases in the top or bottom third, the plan's minimum per group.",
            "reading": reading,
        }

    diff = float(np.mean(top) - np.mean(bottom))
    t_stat, _ = stats.ttest_ind(top, bottom, equal_var=False)
    t_stat = float(t_stat)

    if t_stat >= 2:
        status = "confirmed"
        decided = "The top third's excess 5-bar return exceeds the bottom third's with Welch t >= 2."
    elif t_stat <= -2:
        status = "rejected"
        decided = "The top third's excess 5-bar return is below the bottom third's with Welch t <= -2."
    else:
        status = "inconclusive"
        decided = "Welch t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": diff,
            "statistic": {"name": "Welch t", "value": t_stat},
            "threshold": threshold_txt,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
