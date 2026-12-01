import numpy as np
import pandas as pd


def measure(bars):
    # ---------- 1. Situation check (plan's Fidelity: up close after >= 2 consecutive down closes; side short) ----------
    n_active = 0
    n_agree = 0
    n_undetermined = 0

    # ---------- 2. Gather cases for the criterion ----------
    case_rows = []  # (day, excess_short_return, abs_forecast)

    for coin, windows in bars.items():
        # coin's mean daily (1-bar) return over all its windows, never across windows
        all_rets = []
        prepared = {}
        for w, df in windows.items():
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float).values
            nxt = np.full(len(close), np.nan)
            if len(close) > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0
            d["_ret_next"] = nxt
            all_rets.append(nxt[~np.isnan(nxt)])
            prepared[w] = d
        all_rets = np.concatenate(all_rets) if len(all_rets) else np.array([])
        coin_mean = float(np.mean(all_rets)) if all_rets.size else np.nan

        for w, d in prepared.items():
            close = d["close"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            n = len(close)
            up = np.zeros(n, dtype=bool)
            down = np.zeros(n, dtype=bool)
            if n > 1:
                up[1:] = close[1:] > close[:-1]
                down[1:] = close[1:] < close[:-1]
            for t in range(n):
                f = fc[t]
                if np.isnan(f) or f == 0:
                    continue
                # determine situation from prices inside the window
                if t < 3:
                    # not enough recorded closes to see an up close after two down closes
                    n_undetermined += 1
                    continue
                n_active += 1
                run = 0
                k = t - 1
                while k >= 1 and down[k] and run < 30:
                    run += 1
                    k -= 1
                situation = bool(up[t]) and run >= 2
                if situation and f < 0:
                    n_agree += 1

            # cases: forecast < 0, next bar's return inside window
            for t in range(n):
                f = fc[t]
                r = d["_ret_next"].values[t]
                if np.isnan(f) or f >= 0 or np.isnan(r) or np.isnan(coin_mean):
                    continue
                ex = -(r - coin_mean)
                day = d["timestamp"].iloc[t].normalize()
                case_rows.append((day, ex, abs(f)))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean next-bar return minus coin mean daily return, short direction, on forecast < 0 bars"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passing; reject: t <= -2"
    reading = ("Situation taken from closes inside each window (up close after >= 2 strictly lower closes in a row), "
               "active bars in a window's first 3 bars are left out of the agreement as undeterminable; t is the ordinary t "
               "of the per-day sums of the short-direction excess returns over case-days; top half of |forecast| is "
               "|forecast| above the pooled median, bottom half at or below it; the plan's fewer-than-30 case-days rule "
               "is applied as the minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars undeterminable": int(n_undetermined)},
            "decided_by": ("Fewer than 90 % of active bars are short forecasts on up closes ending a run of at least "
                           "2 down closes: the config's forecast does not follow the plan's situation and side."
                           if n_active > 0 else "No active bars: the forecast is never non-zero."),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["day", "ex", "absf"])
    n_cases = int(len(cases))
    if n_cases > 0:
        daily = cases.groupby("day")["ex"].sum()
        n_days = int(len(daily))
        mean_ex = float(cases["ex"].mean())
    else:
        daily = pd.Series(dtype=float)
        n_days = 0
        mean_ex = None

    t_stat = None
    if n_days >= 2:
        sd = float(daily.std(ddof=1))
        if sd > 0:
            t_stat = float(daily.mean() / (sd / np.sqrt(n_days)))

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = float(cases["absf"].median())
        top = cases.loc[cases["absf"] > med, "ex"]
        bot = cases.loc[cases["absf"] <= med, "ex"]
        if len(top) > 0 and len(bot) > 0:
            sup_val = float(top.mean() - bot.mean())
            sup_pass = bool(sup_val > 0)

    counts = {"independent case-days": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided_by = f"Fewer than 30 independent case-days ({n_days}): the plan's minimum is not reached."
    elif t_stat is None:
        status = "inconclusive"
        decided_by = "The t could not be computed (no spread in the daily sums): neither confirm nor reject is met."
    elif t_stat <= -2:
        status = "rejected"
        decided_by = "The mean short-direction excess return has t <= -2 (reject rule)."
    elif t_stat >= 2 and mean_ex is not None and mean_ex > 0:
        if sup_pass:
            status = "confirmed"
            decided_by = "The mean short-direction excess return is > 0 with t >= 2 and the top-half minus bottom-half difference is > 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided_by = "t >= 2 but the supporting check (top half minus bottom half of |forecast| > 0) fails (inconclusive rule)."
    else:
        status = "inconclusive"
        decided_by = "The t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "excess short return, top half minus bottom half of |forecast|",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
