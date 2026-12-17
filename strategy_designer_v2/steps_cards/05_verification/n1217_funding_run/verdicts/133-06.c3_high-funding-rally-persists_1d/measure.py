import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    FC = "forecast"
    LHV = "debug_info.components.funding_above_usual.last_history_value"

    def _ts(df):
        return pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

    # ---------------- 1. Situation check ----------------
    # Situation (Fidelity): 1-day return > 0 AND funding far above its own 90-day prior mean; side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df[FC], errors="coerce").fillna(0.0).values.astype(float)
            fr = (pd.to_numeric(df["funding_rate"], errors="coerce")
                  if "funding_rate" in df.columns else pd.Series(np.nan, index=df.index))
            # gap = today's funding minus the mean of up to 90 prior bars of the same window
            prior_mean = fr.shift(1).rolling(90, min_periods=1).mean()
            gap = (fr - prior_mean).values.astype(float)
            prev_close = np.concatenate([[np.nan], close[:-1]])
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                if not np.isfinite(prev_close[i]) or not np.isfinite(close[i]):
                    continue  # first bar of a window: the day's move cannot be read
                g = gap[i]
                if not np.isfinite(g):
                    continue
                n_active += 1
                rose = close[i] > prev_close[i]
                funding_above = g > 0
                long_side = fc[i] > 0
                if rose and funding_above and long_side:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean unusual 5-day move after a long bet (return minus coin's normal 5-day drift)"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    reading = ("The situation is checked as a positive 1-day close-to-close move and funding above the mean of "
               "up to 90 prior bars of the same window (the 2-sd size of the gap is not rechecked because the gap's "
               "history before each window is not recorded), with a positive forecast; a case is the first long bet "
               "(forecast rise of >= 2 points from its lowest level since the last bet, from 0 after a flat) in each "
               "5-bar grid cell from each window's first row; the t clusters deviations by calendar day; the plan's "
               "'fewer than 30 distinct case days' minimum is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "distinct case days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the coin rose on the day "
                           "while funding sat above its 90-day prior mean with a long forecast, so the config does not "
                           "trade the plan's situation on its side."),
            "reading": reading,
        }

    # ---------------- 2. Criterion ----------------
    # Coin's normal 5-day drift: mean of non-overlapping 5-bar returns over all windows.
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            for p in range(0, len(close) - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, forecast, unusual)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df[FC], errors="coerce").fillna(0.0).values.astype(float)
            days = _ts(df).dt.floor("D")
            n = len(df)
            # long bets
            is_bet = np.zeros(n, dtype=bool)
            low = 0.0
            on_long = False
            for i in range(n):
                f = fc[i]
                if f > 0:
                    if not on_long:
                        on_long = True
                        low = 0.0
                    low = min(low, f) if low != 0.0 or f < 0 else low
                    if f - low >= BAND:
                        is_bet[i] = True
                        low = f
                    else:
                        low = min(low, f) if low > 0 else low
                else:
                    on_long = False
                    low = 0.0
            # one case per 5-bar grid cell
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if is_bet[i]]
                if not idx:
                    continue
                i = idx[0]
                if i + H >= n:
                    continue
                a, b = close[i], close[i + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                unusual = (b / a - 1.0) - drift[coin]
                d = days.iloc[i]
                if pd.isna(d):
                    continue
                cases.append((d, float(fc[i]), float(unusual)))

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "fc", "u"])
        n_days = int(cdf["day"].nunique())
        mean_u = float(cdf["u"].mean())
    else:
        cdf = None
        n_days = 0
        mean_u = None

    t_val = None
    if n_cases > 0 and n_days >= 2:
        dev = cdf["u"] - mean_u
        D = dev.groupby(cdf["day"]).sum().values
        var = (np.sum(D ** 2) * n_days / (n_days - 1)) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_val = float(mean_u / se)

    rho = None
    sup_passed = None
    if n_cases >= 3:
        r = stats.spearmanr(cdf["fc"].values, cdf["u"].values).correlation
        if r is not None and np.isfinite(r):
            rho = float(r)
            sup_passed = bool(rho > 0)
        else:
            sup_passed = False
    elif n_cases > 0:
        sup_passed = False

    counts = {"distinct case days": int(n_days), "cases": int(n_cases), "active bars checked": int(n_active)}

    if n_days < 30:
        status = "not observable"
        decided_by = f"Fewer than 30 distinct case days ({n_days}), the plan's minimum, so the data could not show the idea."
    elif t_val is None:
        status = "inconclusive"
        decided_by = "The t of the mean unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2 and sup_passed:
        status = "confirmed"
        decided_by = "The mean unusual 5-day move is above 0 with t >= 2 and the Spearman correlation is above 0 (confirm rule)."
    elif mean_u > 0 and t_val >= 2:
        status = "inconclusive"
        decided_by = "t >= 2 but the supporting Spearman check fails, which the plan calls inconclusive."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided_by = "The mean unusual 5-day move is below 0 with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided_by = "The t lies between -2 and +2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, cases summed per day", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "Spearman(forecast at signal bar, unusual 5-day move) > 0",
            "value": rho,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
