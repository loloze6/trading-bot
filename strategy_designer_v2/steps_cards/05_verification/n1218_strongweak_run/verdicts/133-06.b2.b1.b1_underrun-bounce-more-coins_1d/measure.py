import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    GAP_COL = "debug_info.components.gap_behind.last_history_value"
    MM_COL = "debug_info.components.mkt_fall.last_history_value"

    # ---------- 1. Situation check ----------
    # Fidelity: coin's one-day move below the other coins' average, on a day the other coins fell; side: long.
    n_active = 0
    n_agree = 0
    per_coin_frames = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            coin_lr = np.log(close / close.shift(1))
            other_cols = [c for c in d.columns if c.startswith("other_close_")]
            if other_cols:
                oc = d[other_cols].apply(pd.to_numeric, errors="coerce")
                olr = np.log(oc / oc.shift(1))
                others_avg = olr.mean(axis=1, skipna=True)
            else:
                others_avg = pd.Series(np.nan, index=d.index)

            gap_raw = pd.to_numeric(d[GAP_COL], errors="coerce") if GAP_COL in d.columns else pd.Series(np.nan, index=d.index)
            mm_raw = pd.to_numeric(d[MM_COL], errors="coerce") if MM_COL in d.columns else pd.Series(np.nan, index=d.index)

            # coin under the group: recorded gap component (< 0), else from prices
            under = gap_raw < 0
            under_px = coin_lr < others_avg
            under = under.where(gap_raw.notna(), under_px)
            # others fell: from the other coins' closes; if not computable, fall back on the recorded market move < 0
            fell = others_avg < 0
            fell = fell.where(others_avg.notna(), mm_raw < 0)
            situation = under.fillna(False).astype(bool) & fell.fillna(False).astype(bool)

            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            d["_fc"] = fc
            d["_close"] = close
            per_coin_frames.setdefault(coin, []).append(d)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean next-day return minus the coin's mean daily return, on bars with forecast > 0"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and Spearman > 0; reject: mean < 0 with day-clustered t <= -2"
    reading = ("Situation read as gap component < 0 (coin under the group) and mean one-day log move of the other coins "
               "in the record < 0 (others fell), long side; next-day return uses the next row of the same window, the "
               "coin's mean daily return is over all its in-window one-day returns, the day-clustered t sums each "
               "calendar day's deviations into one observation, and the 100-day minimum gives 'not observable' when unmet.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct days with a case": None},
            "decided_by": ("Fewer than 90% of the active bars are long bars where the coin lagged the other coins' "
                           "average on a day the others fell" if n_active > 0 else "No active bars in the record"),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, frames in per_coin_frames.items():
        all_rets = []
        for d in frames:
            r = d["_close"].shift(-1) / d["_close"] - 1.0
            all_rets.append(r.dropna().values)
        allr = np.concatenate(all_rets) if all_rets else np.array([])
        if len(allr) == 0:
            continue
        mu = float(np.mean(allr))
        for d in frames:
            nxt = d["_close"].shift(-1) / d["_close"] - 1.0
            mask = (d["_fc"] > 0) & nxt.notna()
            if not mask.any():
                continue
            ts = pd.to_datetime(d.loc[mask, "timestamp"], utc=True).dt.floor("D")
            for t, f, x in zip(ts.values, d.loc[mask, "_fc"].values, nxt[mask].values):
                rows.append((t, float(f), float(x) - mu))

    if not rows:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "Spearman(forecast, next-day excess return) > 0", "value": None, "passed": None},
            "counts": {"distinct days with a case": 0, "cases": 0},
            "decided_by": "The plan's minimum of 100 distinct days with a case is not reached (0).",
            "reading": reading,
        }

    cases = pd.DataFrame(rows, columns=["day", "fc", "ex"])
    n = len(cases)
    n_days = int(cases["day"].nunique())
    mean_ex = float(cases["ex"].mean())

    day_sums = cases.groupby("day").agg(s=("ex", "sum"), k=("ex", "size"))
    resid = day_sums["s"].values - day_sums["k"].values * mean_ex
    if n_days > 1:
        var = (n_days / (n_days - 1.0)) * float(np.sum(resid ** 2)) / (n ** 2)
        se = float(np.sqrt(var))
        t = float(mean_ex / se) if se > 0 else None
    else:
        t = None

    if n >= 3 and cases["fc"].nunique() > 1 and cases["ex"].nunique() > 1:
        rho = float(stats.spearmanr(cases["fc"].values, cases["ex"].values).correlation)
        if not np.isfinite(rho):
            rho = None
    else:
        rho = None
    sup_pass = (rho is not None and rho > 0)

    counts = {"distinct days with a case": n_days, "cases": int(n)}

    if n_days < 100:
        status = "not observable"
        decided = f"The plan's minimum of 100 distinct days with a case is not reached ({n_days})."
    elif t is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean excess next-day return is positive with day-clustered t >= 2 and the Spearman correlation is above 0."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "Mean excess next-day return is negative with day-clustered t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting Spearman correlation is not above 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The day-clustered t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": {"name": "day-clustered t", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "Spearman(forecast, next-day excess return) > 0",
            "value": rho,
            "passed": sup_pass if rho is not None else None,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
