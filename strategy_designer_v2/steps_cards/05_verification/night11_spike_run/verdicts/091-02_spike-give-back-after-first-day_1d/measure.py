import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    RAW = "debug_info.components.rise_usual_moves.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            regime = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            close = pd.to_numeric(df["close"], errors="coerce").values
            # price-based sign of yesterday's return as fallback where raw is missing
            prev_ret = np.full(len(df), np.nan)
            if len(df) > 2:
                prev_ret[2:] = close[1:-1] / close[:-2] - 1.0
            rise = np.where(np.isnan(raw), prev_ret > 0, raw > 0)
            falling = regime != "chop"
            situation = falling & rise
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    sit = {"agreement": float(agreement), "passed": passed}

    main_name = "mean unusual move per short case over 3 bars (fall positive), drift removed"
    main_thr = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2"
    check_name = "larger-half minus smaller-half mean unusual move, by forecast size"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a nonzero forecast are short bars after a rise day "
                          "(positive raw value) in the falling profile, as the Fidelity's situation requires.",
            "reading": "The falling market is read from the recorded regime (not 'chop'), the rise from the raw "
                       "component value being positive, and the expected side is short.",
        }

    # ---------- 2. cases ----------
    cases = []  # (coin, day, unusual, size)
    for coin, wins in bars.items():
        # normal drift over all windows of the coin, non-overlapping grid
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                r = c[i + H] / c[i] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").values
            s = np.maximum(-fc, 0.0)
            bet = np.zeros(len(s), dtype=bool)
            ref = 0.0
            for i in range(len(s)):
                if s[i] <= 0:
                    ref = 0.0
                    continue
                if s[i] - ref >= BAND:
                    bet[i] = True
                    ref = s[i]
                else:
                    ref = min(ref, s[i])
            for start in range(0, len(s), H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= len(c):
                    continue
                r = c[t + H] / c[t] - 1.0
                if not np.isfinite(r):
                    continue
                cases.append((coin, days[t], -(r - drift), float(abs(fc[t]))))

    n = len(cases)
    n_days = len(set(cc[1] for cc in cases))
    counts = {"cases": int(n), "distinct days": int(n_days)}

    mean_u = None
    t_main = None
    if n >= 2:
        x = np.array([cc[2] for cc in cases])
        d = np.array([cc[1] for cc in cases])
        mean_u = float(x.mean())
        dev = pd.Series(x - mean_u).groupby(pd.Series(d)).sum().values
        D = len(dev)
        if D > 1:
            se = np.sqrt(D / (D - 1.0) * np.sum(dev ** 2)) / n
            t_main = float(mean_u / se) if se > 0 else None

    diff = None
    t_check = None
    if n >= 4:
        order = sorted(range(n), key=lambda i: (cases[i][3], i))
        half = n // 2
        small = np.array([cases[i][2] for i in order[:half]])
        large = np.array([cases[i][2] for i in order[n - half:]])
        diff = float(large.mean() - small.mean())
        tt = stats.ttest_ind(large, small, equal_var=False)
        t_check = float(tt.statistic) if np.isfinite(tt.statistic) else None

    reading = ("A case is the first short bet (forecast magnitude rising >= 2 from its lowest level on the short side "
               "since the last bet) in each 3-bar grid cell from each window's first row, its return taken from that "
               "bar's close; drift is per coin over all its windows; the main t sums deviations per day with a "
               "D/(D-1) factor; halves are by rank of |forecast| (middle case dropped if odd); the falling profile is "
               "the recorded regime not 'chop'; a minimum count not reached gives 'not observable'.")

    main = {"name": main_name, "value": mean_u,
            "statistic": {"name": "t (cases of one day pooled)", "value": t_main} if t_main is not None else None,
            "threshold": main_thr}

    check_pass = None
    if diff is not None and t_check is not None:
        check_pass = bool(diff > 0 and t_check >= 1.5)
    sup = {"name": check_name + " (Welch t %s)" % (None if t_check is None else round(t_check, 3)),
           "value": diff, "passed": check_pass}

    if n < 100 or n_days < 60:
        status = "not observable"
        decided = "The plan's minimum of 100 cases on at least 60 distinct days is not reached (%d cases, %d days)." % (n, n_days)
    elif t_main is None:
        status = "inconclusive"
        decided = "The main t could not be computed, so neither the confirm nor the reject rule is met."
    elif (mean_u < 0 and t_main <= -2):
        status = "rejected"
        decided = "Reject rule: the mean unusual move is negative with t <= -2 (cases rise more than the drift)."
    elif (diff is not None and t_check is not None and diff < 0 and t_check <= -1.5):
        status = "rejected"
        decided = "Reject rule: the larger-minus-smaller difference is negative with Welch t <= -1.5."
    elif mean_u > 0 and t_main >= 2 and check_pass:
        status = "confirmed"
        decided = "Confirm rule: mean unusual move positive with t >= 2 and the check's difference positive with Welch t >= 1.5."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the results meet neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
