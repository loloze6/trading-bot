import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    LOOKBACK = 20

    # ---------- collect per-window frames ----------
    frames = []  # (coin, window, df)
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        for win in sorted(wins.keys(), key=lambda w: (len(str(w)), str(w))):
            df = wins[win]
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            if "timestamp" in d.columns:
                d = d.sort_values("timestamp", kind="mergesort")
            d = d.reset_index(drop=True)
            for c in ("close", "forecast"):
                d[c] = pd.to_numeric(d[c], errors="coerce")
            d["forecast"] = d["forecast"].fillna(0.0)
            frames.append((coin, win, d))

    # ---------- 1. situation check ----------
    # Situation (Fidelity): close above its close of 20 bars earlier (20-bar return > 0), side long.
    n_active_eval = 0
    n_agree = 0
    n_active_total = 0
    n_active_unknown = 0
    for coin, win, d in frames:
        close = d["close"].values
        fc = d["forecast"].values
        n = len(d)
        up20 = np.full(n, np.nan)
        if n > LOOKBACK:
            up20[LOOKBACK:] = close[LOOKBACK:] / close[:-LOOKBACK] - 1.0
        active = fc != 0
        n_active_total += int(active.sum())
        known = active & ~np.isnan(up20)
        n_active_unknown += int((active & np.isnan(up20)).sum())
        n_active_eval += int(known.sum())
        n_agree += int((known & (up20 > 0) & (fc > 0)).sum())

    if n_active_eval > 0:
        agreement = n_agree / n_active_eval
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True  # nothing active to contradict the plan

    reading = (
        "Situation computed from closes inside each window (close[t]/close[t-20]-1 > 0, long side), active bars "
        "within the first 20 rows of a window (where it cannot be computed without crossing windows) left out "
        "of the agreement; cases pooled over all coins and windows, thirds formed by rank of the forecast "
        "(stable order, n//3 cases in the top and bottom thirds); the coin's mean 5-bar return taken on the "
        "same non-overlapping grid over all its windows; 'closed below the prior close' compares close[t] with "
        "close[t-1] in the same window; the plan's minimum of 30 cases per third is applied as 'not observable'."
    )

    main_name = "mean excess 5-bar return, top third minus bottom third of forecast"
    threshold = "Welch t >= 2 confirms (with supporting check), t <= -2 rejects, otherwise inconclusive"
    sup_name = "mean excess 5-bar return of top-third cases whose signal day closed below the prior close > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active_total),
                       "active bars checked": int(n_active_eval),
                       "active bars in situation on long side": int(n_agree)},
            "decided_by": (
                f"Only {agreement:.1%} of the active bars are bars with a positive 20-day return and a positive "
                "(long) forecast, below the 90% needed: the config's forecast is not limited to the plan's situation and side."
            ),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin's all-window mean 5-bar return (non-overlapping grid per window)
    coin_rets = {}
    cases = []
    for coin, win, d in frames:
        close = d["close"].values
        fc = d["forecast"].values
        n = len(d)
        ts = d["timestamp"].values if "timestamp" in d.columns else np.arange(n)
        for t in range(0, n, H):
            if t + H >= n:
                continue
            c0, c1 = close[t], close[t + H]
            if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                continue
            r = c1 / c0 - 1.0
            coin_rets.setdefault(coin, []).append(r)
            if fc[t] != 0:
                if t >= 1 and np.isfinite(close[t - 1]):
                    down_day = bool(close[t] < close[t - 1])
                else:
                    down_day = None
                cases.append({"coin": coin, "win": str(win), "ts": str(ts[t]), "pos": t,
                              "forecast": float(fc[t]), "ret": float(r), "down": down_day})

    coin_mean = {c: float(np.mean(v)) for c, v in coin_rets.items() if len(v) > 0}
    for cs in cases:
        cs["excess"] = cs["ret"] - coin_mean[cs["coin"]]

    n_cases = len(cases)
    k = n_cases // 3
    order = sorted(range(n_cases), key=lambda i: (cases[i]["forecast"], cases[i]["coin"],
                                                   cases[i]["win"], cases[i]["pos"]))
    bottom = [cases[i] for i in order[:k]]
    top = [cases[i] for i in order[n_cases - k:]] if k > 0 else []

    top_ex = np.array([c["excess"] for c in top], dtype=float)
    bot_ex = np.array([c["excess"] for c in bottom], dtype=float)
    sup_vals = np.array([c["excess"] for c in top if c["down"] is True], dtype=float)

    counts = {
        "independent cases (non-zero forecast, 5-bar grid)": int(n_cases),
        "cases in top third": int(len(top_ex)),
        "cases in bottom third": int(len(bot_ex)),
        "top-third cases with a down signal day": int(len(sup_vals)),
    }

    sup_value = float(np.mean(sup_vals)) if len(sup_vals) > 0 else None
    sup_passed = (sup_value is not None) and (sup_value > 0)
    supporting = {"name": sup_name, "value": sup_value, "passed": bool(sup_passed) if sup_value is not None else False}

    sit = {"agreement": float(agreement) if agreement is not None else None, "passed": True}

    if len(top_ex) < 30 or len(bot_ex) < 30:
        diff = float(top_ex.mean() - bot_ex.mean()) if len(top_ex) > 0 and len(bot_ex) > 0 else None
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": diff, "statistic": None, "threshold": threshold},
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": (f"The plan needs at least 30 independent cases in each third; the record gives "
                           f"{len(top_ex)} in the top and {len(bot_ex)} in the bottom third."),
            "reading": reading,
        }

    diff = float(top_ex.mean() - bot_ex.mean())
    tstat = stats.ttest_ind(top_ex, bot_ex, equal_var=False).statistic
    tstat = float(tstat) if np.isfinite(tstat) else None

    if tstat is None:
        status = "inconclusive"
        decided = "The Welch t could not be computed (no spread in the excess returns), so it meets neither the confirm nor the reject rule."
    elif tstat >= 2 and sup_passed:
        status = "confirmed"
        decided = f"Top-minus-bottom Welch t = {tstat:.2f} >= 2 and the supporting check passes: the confirm rule."
    elif tstat >= 2:
        status = "inconclusive"
        decided = f"Welch t = {tstat:.2f} >= 2 but the supporting check fails: inconclusive by the plan's rule."
    elif tstat <= -2:
        status = "rejected"
        decided = f"Top-minus-bottom Welch t = {tstat:.2f} <= -2: the reject rule."
    else:
        status = "inconclusive"
        decided = f"Welch t = {tstat:.2f} lies between -2 and 2: inconclusive by the plan's rule."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": diff,
                         "statistic": {"name": "Welch t", "value": tstat} if tstat is not None else None,
                         "threshold": threshold},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
