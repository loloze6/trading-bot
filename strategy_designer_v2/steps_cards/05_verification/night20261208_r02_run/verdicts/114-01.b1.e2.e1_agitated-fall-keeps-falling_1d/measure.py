import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 28
    RAW = "debug_info.components.fall28.last_history_value"

    # ---------- 1. Situation check: 28-day return negative, short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            recomputed = close / close.shift(H) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            agree = active & (fc < 0) & raw.notna() & (raw < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    if not passed:
        if n_active == 0:
            why = ("The forecast is never non-zero, so no active bar shows the plan's situation "
                   "(a 28-day fall, held short).")
        else:
            why = (f"Only {agreement:.1%} of the active bars have a negative 28-day return with a short "
                   "forecast, below the 90 % the plan's situation (a 28-day fall, held short) requires.")
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": why,
            "reading": "The situation is read as a negative 28-day return (raw fall28 value, or recomputed "
                       "from closes when missing) with a negative forecast; the regime is left out of this check.",
        }

    # ---------- 2. Criterion ----------
    # Coin holding: mean 28-bar return over all windows' non-overlapping grids
    grid_rows = []
    coin_rets = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy()
            agit = d["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                rets.append(r)
                grid_rows.append({
                    "coin": coin, "ret": r, "forecast": fc[p],
                    "agit": agit[p], "day": ts.iloc[p].floor("D"),
                })
        coin_rets[coin] = float(np.mean(rets)) if rets else np.nan

    g = pd.DataFrame(grid_rows, columns=["coin", "ret", "forecast", "agit", "day"])
    if len(g):
        g["mu"] = g["coin"].map(coin_rets)
        cases = g[(g["agit"] == "agitated") & g["forecast"].notna() & (g["forecast"] < 0)
                  & g["mu"].notna()].copy()
    else:
        cases = g.copy()
        cases["mu"] = []
    cases["x"] = -(cases["ret"] - cases["mu"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_val = None
    t_val = None
    if n_cases >= 1:
        mean_val = float(cases["x"].mean())
    if n_days >= 2:
        dev = cases["x"] - cases["x"].mean()
        S = dev.groupby(cases["day"]).sum().to_numpy()
        se = np.sqrt(n_days / (n_days - 1) * np.sum(S ** 2)) / n_cases
        if se > 0:
            t_val = float(mean_val / se)

    # Supporting check
    diff = None
    welch_t = None
    sup_passed = None
    if n_cases >= 2:
        med = cases["forecast"].median()
        deeper = cases.loc[cases["forecast"] <= med, "x"]
        shallower = cases.loc[cases["forecast"] > med, "x"]
        if len(deeper) >= 1 and len(shallower) >= 1:
            diff = float(deeper.mean() - shallower.mean())
            if len(deeper) >= 2 and len(shallower) >= 2:
                tt = stats.ttest_ind(deeper, shallower, equal_var=False)
                welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_passed = bool(diff > 0)

    counts = {"independent days carrying cases": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent days carry cases, fewer than the plan's minimum of 30."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the main measure cannot be computed (no spread across days), so neither rule is met."
    elif mean_val > 0 and t_val >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The mean short-signed excess return is above 0 with t >= 2 and the deeper-minus-shallower difference is above 0."
        else:
            status = "inconclusive"
            decided = "The main measure meets t >= 2 but the supporting difference is at or below 0 (or not computable), which the plan calls inconclusive."
    elif mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean short-signed excess return is below 0 with t <= -2: coins in agitated falls rose more than usual."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "mean short-signed 28-bar excess return over holding, agitated grid bars with forecast < 0",
            "value": mean_val,
            "statistic": {"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None,
            "threshold": "confirm: mean > 0 with t >= 2 (and supporting difference > 0); reject: mean < 0 with t <= -2",
        },
        "supporting_check": {
            "name": "deeper-fall half minus shallower half, mean short-signed excess return (Welch t "
                    + (f"{welch_t:.3f}" if welch_t is not None else "n/a") + ")",
            "value": diff,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": "The grid starts at each window's first row with the 28-bar return inside the window; holding is each coin's mean grid 28-bar return over all its windows; the t uses the mean over cases with a standard error from deviations summed per UTC day; the deeper half is forecast <= the median forecast, the shallower half forecast > it; and the plan's 'fewer than 30 independent days' rule is applied as a minimum count, giving 'not observable'.",
    }
