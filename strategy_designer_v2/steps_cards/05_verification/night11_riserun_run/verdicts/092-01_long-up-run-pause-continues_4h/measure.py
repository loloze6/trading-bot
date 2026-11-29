import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 18
    BAND = 2.0
    LHV = "debug_info.components.run_len.last_history_value"

    def to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            mx = float(np.nanmax(s.values)) if len(s) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def prior_up_run(close):
        # count of consecutive rising closes ending at t-1, on bars where close[t] < close[t-1]
        c = close.values.astype(float)
        n = len(c)
        up = np.zeros(n, dtype=bool)
        up[1:] = c[1:] > c[:-1]
        run = np.zeros(n, dtype=float)  # run of up bars ending at t
        for i in range(1, n):
            run[i] = run[i - 1] + 1 if up[i] else 0
        cnt = np.full(n, np.nan)
        for i in range(1, n):
            if c[i] < c[i - 1]:
                cnt[i] = min(run[i - 1], 30)
            else:
                cnt[i] = 0.0
        return cnt

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            cnt = prior_up_run(df["close"])
            lhv = pd.to_numeric(df[LHV], errors="coerce").values if LHV in df.columns else np.full(len(df), np.nan)
            # first bar of a window: prior close not in record, use the recorded raw value
            sit_cnt = np.where(np.isnan(cnt), lhv, cnt)
            sit = np.nan_to_num(sit_cnt, nan=0.0) >= 1
            act = fc != 0
            n_active += int(act.sum())
            n_agree += int((act & sit & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    main_name = "mean unusual 18-bar move per case (long, minus coin's mean 18-bar return)"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    sup_name = "mean unusual move of runs >= 4 up bars minus runs of 1-2 up bars (Welch t)"
    reading = ("Situation = close below previous close after >= 1 consecutive rising closes (recomputed from closes in the window, "
               "the recorded raw count on a window's first bar), long side; cases = forecast bets (rise >= 2 points from its lowest "
               "level since the last bet, from 0 after flat), the first bet per 18-bar grid cell of each window, needing 18 bars ahead "
               "in the window; run length from the recorded raw count; day-clustered t with D/(D-1) correction; the plan's "
               "minimum counts lead to 'not observable' as instructed.")

    if agreement is None:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "No active bars: the minimum of 100 cases on 30 distinct days is not reached.",
            "reading": reading,
        }

    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {},
            "decided_by": (f"Only {agreement:.1%} of the active bars are long bets on the first down bar ending an up run, "
                           "below the 90 % the plan's situation requires."),
            "reading": reading,
        }

    # ---------- cases ----------
    cases = []  # (coin, day, ret, runlen)
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            n = len(df)
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] != 0:
                    grid_rets.append(close[p + H] / close[p] - 1)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = to_time(df["timestamp"])
            cnt = prior_up_run(df["close"])
            lhv = pd.to_numeric(df[LHV], errors="coerce").values if LHV in df.columns else np.full(n, np.nan)
            runlen = np.where(np.isnan(lhv), cnt, lhv)
            low = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND:
                    bet[i] = True
                    low = f
                else:
                    low = min(low, f)
            seen = set()
            for i in np.where(bet)[0]:
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H])) or close[i] == 0:
                    continue
                r = close[i + H] / close[i] - 1
                coin_cases.append((coin, ts.iloc[i].date().isoformat(), r, runlen[i]))
        if coin_cases and grid_rets:
            drift = float(np.mean(grid_rets))
            for (c, d, r, rl) in coin_cases:
                cases.append((c, d, r - drift, rl))

    n_cases = len(cases)
    days = sorted(set(c[1] for c in cases))
    n_days = len(days)
    x = np.array([c[2] for c in cases], dtype=float)
    rl = np.array([c[3] for c in cases], dtype=float)

    mean = float(np.mean(x)) if n_cases else None
    tval = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(x - mean).groupby([c[1] for c in cases]).sum().values
        var = (n_days / (n_days - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        tval = float(mean / se) if se > 0 else None

    long_g = x[np.isfinite(rl) & (rl >= 4)]
    short_g = x[np.isfinite(rl) & (rl >= 1) & (rl <= 2)]
    diff = None
    welch = None
    sup_pass = None
    if len(long_g) >= 1 and len(short_g) >= 1:
        diff = float(np.mean(long_g) - np.mean(short_g))
        sup_pass = bool(diff > 0)
        if len(long_g) >= 2 and len(short_g) >= 2:
            tt = stats.ttest_ind(long_g, short_g, equal_var=False)
            welch = float(tt.statistic) if np.isfinite(tt.statistic) else None

    counts = {"cases": int(n_cases), "distinct days": int(n_days),
              "cases runs >= 4": int(len(long_g)), "cases runs 1-2": int(len(short_g))}

    if n_cases < 100 or n_days < 30:
        status = "not observable"
        decided = f"The minimum of 100 cases on at least 30 distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif tval is not None and mean > 0 and tval >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 and runs of 4+ up bars beat runs of 1-2: confirm rule."
    elif tval is not None and mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2: reject rule."
    else:
        status = "inconclusive"
        if tval is not None and mean > 0 and tval >= 2:
            decided = "t >= 2 but the longer runs do not beat the shorter ones: inconclusive rule."
        else:
            decided = "The t of the mean unusual move is between -2 and 2: inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": ({"name": "t of the mean, cases of one day grouped", "value": tval}
                                       if tval is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": sup_name + (f" (Welch t = {welch:.3f})" if welch is not None else ""),
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
