import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    RAW = "debug_info.components.break_depth.last_history_value"

    def prep(df):
        df = df.copy()
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.sort_values("timestamp").reset_index(drop=True)
        return df

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepped = {}
    for coin, wins in bars.items():
        prepped[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = prep(df)
            prepped[coin][w] = df
            close = df["close"].astype(float)
            high = df["high"].astype(float)
            prior_high = high.shift(1).rolling(6, min_periods=6).max()
            situ = close > prior_high
            computable = prior_high.notna()
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                # Use the recorded raw value where the price history in the window is too short.
                fallback = raw > 0
                situ = situ.where(computable, fallback)
                computable = computable | raw.notna()
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            active = (fc != 0) & computable
            n_active += int(active.sum())
            n_agree += int((active & situ.astype(bool) & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean unusual move over 3 bars per case, long direction, before costs"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and top-minus-bottom half > 0; reject: mean < 0 with t <= -2"
    reading_txt = (
        "Situation taken as close above the max high of the 6 prior rows of the same window (raw break_depth > 0 where "
        "fewer than 6 prior rows exist), long side; a case is the first bet bar (forecast rise >= 2 points from its low "
        "since the last bet, from 0 after flat) in each 3-row grid cell of a window; forecast size is the forecast at "
        "that bar, halves are the lower and upper floor(n/2) cases by forecast with the median case left out when n is "
        "odd; t clusters deviations by the signal bar's UTC day; the plan's minimum of 100 cases on 60 days is applied "
        "as 'not observable'."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"independent cases": 0, "distinct days": 0, "active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the close is above "
                           "the prior 6-bar high, as the plan's situation requires."
                           if agreement is not None else
                           "No active bar was found to check against the plan's situation."),
            "reading": reading_txt,
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in prepped.items():
        # coin's normal drift: mean non-overlapping 3-bar return over all windows
        all_r = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            idx = np.arange(0, len(c) - H, H)
            if len(idx):
                r = c[idx + H] / c[idx] - 1.0
                all_r.extend(r[np.isfinite(r)].tolist())
        if len(all_r) == 0:
            continue
        drift = float(np.mean(all_r))

        for w, df in wins.items():
            c = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = df["timestamp"].values
            n = len(df)
            # bets
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND:
                    bet[i] = True
                    ref = f
                else:
                    ref = min(ref, f)
            for start in range(0, n, H):
                cell = np.where(bet[start:start + H])[0]
                if len(cell) == 0:
                    continue
                i = start + int(cell[0])
                if i + H >= n:
                    continue
                r = c[i + H] / c[i] - 1.0
                if not np.isfinite(r):
                    continue
                case_rows.append({
                    "u": r - drift,
                    "f": float(fc[i]),
                    "day": pd.Timestamp(ts[i]).tz_localize(None).normalize() if pd.Timestamp(ts[i]).tzinfo is None
                    else pd.Timestamp(ts[i]).tz_convert("UTC").tz_localize(None).normalize(),
                })

    cases = pd.DataFrame(case_rows)
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"independent cases": n_cases, "distinct days": n_days}

    mean_u = float(cases["u"].mean()) if n_cases else None
    t = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["u"] - mean_u
        S = dev.groupby(cases["day"]).sum().values
        D = len(S)
        var = (S ** 2).sum() / (n_cases ** 2) * (D / (D - 1))
        if var > 0:
            t = float(mean_u / np.sqrt(var))

    diff = None
    if n_cases >= 2:
        srt = cases.sort_values("f", kind="mergesort").reset_index(drop=True)
        k = n_cases // 2
        bottom = srt.iloc[:k]["u"]
        top = srt.iloc[n_cases - k:]["u"]
        if k > 0:
            diff = float(top.mean() - bottom.mean())
    sup_pass = None if diff is None else bool(diff > 0)

    main = {"name": main_name, "value": mean_u,
            "statistic": None if t is None else {"name": "t of the mean, cases summed per day", "value": t},
            "threshold": thr}
    sup = {"name": "top-half minus bottom-half forecast mean unusual move", "value": diff, "passed": sup_pass}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan's minimum of 100 independent cases on 60 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed, which meets neither the confirm nor the reject rule."
    elif mean_u > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 and the top-half minus bottom-half difference is above 0."
        else:
            status = "inconclusive"
            decided = "A positive t >= 2 whose top-half minus bottom-half difference is not above 0 is inconclusive."
    elif mean_u < 0 and t <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_txt,
    }
