import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.stretch_age.last_history_value"

    # ---------- 1. Situation check ----------
    # The situation is the falling, agitated stretch: both runs (close below its 200-day mean,
    # 90-day swing above its past-year median) have lasted at least 20 days. The stretch_age
    # raw value is min(run1, run2) - 19, so the situation holds when raw >= 1. Expected side: long.
    active_n = 0
    agree_n = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            active = fc != 0
            situ = np.where(np.isnan(raw), False, raw >= 1 - 1e-9)
            ok = active & situ & (fc > 0)
            active_n += int(active.sum())
            agree_n += int(ok.sum())

    agreement = float(agree_n / active_n) if active_n > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "Welch t of older-half minus younger-half mean 5-bar excess return (split at median stretch_age)"
    threshold = "confirm: t >= 2 and older-half mean excess > 0; reject: t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active_bars": int(active_n)},
            "decided_by": ("No active bars: the book never takes a position." if agreement is None else
                           f"Only {agreement:.1%} of active bars are long bars of the falling, agitated stretch "
                           "(stretch_age raw >= 1), below the 90% required."),
            "reading": "Situation taken as stretch_age raw value >= 1 (both runs at least 20 days) with a positive forecast.",
        }

    # ---------- 2. Criterion ----------
    # Coin's mean 5-bar return over all its windows (grid positions 0, 5, 10, ...)
    coin_mean = {}
    cases = []  # (coin, raw, ret)
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values if RAW in df.columns
                   else np.full(len(df), np.nan))
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if (trend[t] == "falling" and agit[t] == "agitated"
                        and np.isfinite(fc[t]) and fc[t] > 0 and np.isfinite(raw[t])):
                    cases.append((coin, float(raw[t]), r))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    rows = [(c, a, r - coin_mean[c]) for c, a, r in cases if np.isfinite(coin_mean.get(c, np.nan))]
    if rows:
        ages = np.array([x[1] for x in rows])
        med = float(np.median(ages))
        older = [x for x in rows if x[1] > med]
        younger = [x for x in rows if x[1] <= med]
    else:
        med = None
        older, younger = [], []

    o_ex = np.array([x[2] for x in older], dtype=float)
    y_ex = np.array([x[2] for x in younger], dtype=float)
    o_coins = len(set(x[0] for x in older))
    y_coins = len(set(x[0] for x in younger))

    counts = {
        "grid cases": len(rows),
        "older half cases": int(len(o_ex)),
        "younger half cases": int(len(y_ex)),
        "older half coins": int(o_coins),
        "younger half coins": int(y_coins),
    }
    reading = ("Cases are grid bars (positions 0,5,10,... of each window) with regime_trend 'falling', "
               "regime_agitation 'agitated' and forecast > 0; the older half is stretch_age raw strictly above "
               "the median and the younger half at or below it; the 3-coin minimum is applied to each half.")

    o_mean = float(np.mean(o_ex)) if len(o_ex) else None
    y_mean = float(np.mean(y_ex)) if len(y_ex) else None
    diff = (o_mean - y_mean) if (o_mean is not None and y_mean is not None) else None

    if len(o_ex) < 30 or len(y_ex) < 30 or o_coins < 3 or y_coins < 3:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": diff, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "older half mean excess 5-bar return > 0", "value": o_mean,
                                 "passed": None if o_mean is None else bool(o_mean > 0)},
            "counts": counts,
            "decided_by": "The plan's minimum of 30 grid cases in each half over at least 3 coins is not reached.",
            "reading": reading,
        }

    t_stat = float(stats.ttest_ind(o_ex, y_ex, equal_var=False).statistic)
    sup_pass = bool(o_mean > 0)

    if np.isfinite(t_stat) and t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Welch t >= 2 (older minus younger) and the older half's mean excess return is above 0."
    elif np.isfinite(t_stat) and t_stat <= -2:
        status = "rejected"
        decided = "Welch t <= -2: older stretches are followed by smaller 5-bar excess returns than younger ones."
    elif np.isfinite(t_stat) and t_stat >= 2:
        status = "inconclusive"
        decided = "Welch t >= 2 but the older half's mean excess return is not above 0."
    else:
        status = "inconclusive"
        decided = "Welch t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": diff,
                         "statistic": {"name": "Welch t", "value": t_stat if np.isfinite(t_stat) else None},
                         "threshold": threshold},
        "supporting_check": {"name": "older half mean excess 5-bar return > 0", "value": o_mean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
