import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    PERIOD = 6
    PIERCE_COL = "debug_info.components.pierce.last_history_value"

    def _prep(df):
        df = df.copy()
        df = df.sort_values("timestamp").reset_index(drop=True)
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        for c in ["open", "high", "low", "close", "forecast"]:
            df[c] = pd.to_numeric(df[c], errors="coerce")
        df["forecast"] = df["forecast"].fillna(0.0)
        return df

    def _situation(df):
        # Sweep-and-reclaim: low below the prior 6-bar low, close at or above it.
        prior_low = df["low"].shift(1).rolling(PERIOD, min_periods=PERIOD).min()
        sit = (df["low"] < prior_low) & (df["close"] >= prior_low)
        computable = prior_low.notna() & df["low"].notna() & df["close"].notna()
        # The first bars of a window have no prior 6 bars in the record:
        # there, fall back to the recorded raw pierce depth (> 0).
        if PIERCE_COL in df.columns:
            pv = pd.to_numeric(df[PIERCE_COL], errors="coerce")
            fallback = pv > 0
            sit = sit.where(computable, fallback)
        else:
            sit = sit.where(computable, False)
        return sit.fillna(False).astype(bool)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = _prep(df)
            d["_sit"] = _situation(d)
            prepared[coin][w] = d
            active = d["forecast"] != 0
            n_active += int(active.sum())
            n_agree += int((active & d["_sit"] & (d["forecast"] > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90

    main_name = "mean excess 3-bar return of long sweep-and-reclaim bets over the coin's mean 3-bar return"
    threshold = "confirm: mean > 0 with t >= 2 (day-clustered); reject: mean < 0 with t <= -2"
    reading = ("A case is a holding-period bet (a rise of the long forecast of at least 2 points from its lowest "
               "level since the last bet, from 0 after a flat) on a bar where the sweep-and-reclaim situation holds, "
               "the first such bet in each 3-bar grid cell of its window; the coin's mean 3-bar return pools the "
               "non-overlapping grid returns of all its windows; the day-clustered t uses a D/(D-1) correction; the "
               "median split puts forecasts above the median in the larger half and the rest in the smaller half; "
               "the plan's 'fewer than 100 cases over at least 50 days' is applied as a minimum count giving "
               "'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} bars with a non-zero forecast are long bars "
                           "where the low pierced the prior 6-bar low and the close reclaimed it (needs 90 %)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in prepared.items():
        # coin's normal drift: mean non-overlapping 3-bar return over all its windows
        grid_rets = []
        for w, d in wins.items():
            c = d["close"].values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, d in wins.items():
            f = d["forecast"].values
            c = d["close"].values
            sit = d["_sit"].values
            ts = d["timestamp"]
            n = len(d)
            low_ref = 0.0
            taken_cells = set()
            for i in range(n):
                fi = f[i]
                is_bet = False
                if fi > 0:
                    if fi - low_ref >= BAND:
                        is_bet = True
                        low_ref = fi
                    else:
                        low_ref = min(low_ref, fi)
                else:
                    low_ref = 0.0
                if not is_bet or not sit[i]:
                    continue
                cell = i // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H])) or c[i] == 0:
                    continue
                r = c[i + H] / c[i] - 1.0
                case_rows.append({
                    "coin": coin, "window": w,
                    "day": ts.iloc[i].floor("D"),
                    "forecast": float(fi),
                    "excess": r - drift,
                })

    cases = pd.DataFrame(case_rows, columns=["coin", "window", "day", "forecast", "excess"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["excess"] - mean_ex
        day_sums = dev.groupby(cases["day"]).sum().values
        var_mean = (n_days / (n_days - 1)) * float(np.sum(day_sums ** 2)) / (n_cases ** 2)
        if var_mean > 0:
            t_val = float(mean_ex / np.sqrt(var_mean))

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = float(cases["forecast"].median())
        big = cases.loc[cases["forecast"] > med, "excess"]
        small = cases.loc[cases["forecast"] <= med, "excess"]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val}
                      if t_val is not None else None),
        "threshold": threshold,
    }
    support = {"name": "mean excess return, larger-forecast half minus smaller-forecast half",
               "value": sup_val, "passed": sup_pass}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = (f"The plan's minimum of 100 cases over at least 50 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed (no spread in the excess returns), so |t| < 2 is not exceeded."
    elif mean_ex > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean excess return is above 0 with t >= 2 and the larger-forecast half beats the smaller half."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the larger-forecast half does not beat the smaller half."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean excess return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "|t| < 2: the mean excess return cannot be told from 0."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
