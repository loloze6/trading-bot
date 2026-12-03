import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.dip_depth.last_history_value"

    # ---------- 1. Situation check ----------
    # Plan situation: close below its 5-day highest close (raw depth < 0). Expected side: short.
    # The regime is not part of this check.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # Fallback when the component is not recorded: rebuild it from prices inside the window.
            hi5 = close.rolling(5, min_periods=5).max()
            vol30 = close.pct_change().rolling(30, min_periods=30).std()
            rebuilt = (close - hi5) / hi5 / vol30
            raw = raw.where(raw.notna(), rebuilt)
            # The depth's sign does not depend on the volatility scale.
            below_high = (raw < 0) | (raw.isna() & (close < hi5))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & below_high & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    threshold_txt = "mean gain > 0 with t >= 2 (confirm, with the deeper half lower); mean gain < 0 with t <= -2 (reject)"
    main_name = "mean short gain vs holding: (-forecast/10) x -(5-bar return - coin mean 5-bar return)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"independent cases (days)": 0, "active bars": int(n_active)},
            "decided_by": ("No active bar in the record." if agreement is None else
                           f"Only {agreement:.1%} of the active bars are short bars with the close below its 5-day high close, "
                           "under the 90% required: the config does not do what the plan's Fidelity says."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_returns = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_returns.append(r)
                if trend[t] == "rising" and agit[t] == "calm" and np.isfinite(fc[t]) and fc[t] < 0:
                    coin_cases.append((ts.iloc[t].floor("D"), fc[t], r))
        if len(coin_grid_returns) == 0:
            continue
        mu = float(np.mean(coin_grid_returns))
        for day, f, r in coin_cases:
            ex = r - mu
            gain = (-f / 10.0) * (-ex)
            rows.append({"coin": coin, "day": day, "forecast": f, "excess": ex, "gain": gain})

    cases = pd.DataFrame(rows, columns=["coin", "day", "forecast", "excess", "gain"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_gain = None
    t_stat = None
    if n_cases > 0:
        mean_gain = float(cases["gain"].mean())
        if n_days >= 2:
            dev = (cases["gain"] - mean_gain).groupby(cases["day"]).sum().values
            var = (n_days / (n_days - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            if se > 0:
                t_stat = float(mean_gain / se)

    # Supporting check: split at the median forecast.
    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = cases["forecast"].median()
        deep = cases.loc[cases["forecast"] <= med, "excess"]
        shallow = cases.loc[cases["forecast"] > med, "excess"]
        if len(deep) > 0 and len(shallow) > 0:
            sup_val = float(deep.mean() - shallow.mean())
            sup_pass = bool(sup_val < 0)

    counts = {"independent cases (days)": n_days, "cases (coin-bars)": n_cases}

    reading = ("Cases are the grid bars (positions 0,5,10,... of each window, with t+5 inside the window) in rising calm "
               "with forecast < 0, the coin mean is its mean non-overlapping 5-bar return over all its windows, the "
               "reported mean is over cases with a t whose deviations are summed per UTC day (the workflow's 'how sure' t), "
               "the deeper half is forecast <= the median and the shallower half forecast > it (supporting value = deeper "
               "minus shallower mean excess return), and fewer than 30 days is reported as 'not observable'.")

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent cases (days), fewer than the plan's minimum of 30."
    elif mean_gain is not None and t_stat is not None and mean_gain > 0 and t_stat >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The mean gain is above 0 with t >= 2 and the deeper half's mean excess return is below the shallower half's."
    elif mean_gain is not None and t_stat is not None and mean_gain < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean gain is below 0 with t <= -2: deeper dips recover."
    else:
        status = "inconclusive"
        if t_stat is not None and t_stat >= 2 and mean_gain is not None and mean_gain > 0:
            decided = "t >= 2 but the deeper half is not lower than the shallower half, which the plan calls inconclusive."
        else:
            decided = "The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_gain,
            "statistic": None if t_stat is None else {"name": "t of the mean, cases of one day summed", "value": t_stat},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "deeper-half minus shallower-half mean excess 5-bar return (must be < 0)",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
