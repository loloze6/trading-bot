import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    AG = "debug_info.components.agitation.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_uncomputable = 0
    case_rows = []  # (coin, day, next_ret, agitation)
    drift = {}

    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float).values
            r1 = np.full(len(c), np.nan)
            if len(c) > 1:
                r1[1:] = c[1:] / c[:-1] - 1.0
            rets_all.append(r1[1:])
        allr = np.concatenate(rets_all) if rets_all else np.array([])
        allr = allr[np.isfinite(allr)]
        drift[coin] = float(allr.mean()) if len(allr) else np.nan

        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float).values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            n = len(c)
            prev = np.full(n, np.nan)
            prev[1:] = c[:-1]
            c60 = np.full(n, np.nan)
            if n > 60:
                c60[60:] = c[:-60]
            up = c > prev
            trend60 = (c / c60 - 1.0) * 100.0
            falling = trend60 < -10.0
            computable = np.isfinite(prev) & np.isfinite(c60)
            ag = (pd.to_numeric(df[AG], errors="coerce").values
                  if AG in df.columns else np.full(n, np.nan))
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").astype("int64").values

            for i in range(n):
                if f[i] != 0:
                    if not computable[i]:
                        n_uncomputable += 1
                    else:
                        n_active += 1
                        if up[i] and falling[i] and f[i] < 0:
                            n_agree += 1
                if f[i] < 0 and i + 1 < n:
                    nr = c[i + 1] / c[i] - 1.0
                    if np.isfinite(nr) and np.isfinite(drift[coin]):
                        case_rows.append((coin, int(days[i]),
                                          -(nr - drift[coin]), ag[i]))

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    reading_sit = ("the falling profile is read as the config's veto, a 60-bar close-to-close change in percent "
                   "below -10, recomputed inside each window, and active bars without 60 prior bars in their "
                   "window are left out of the agreement")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active),
                       "active bars not checkable": int(n_uncomputable)},
            "decided_by": ("fewer than 90% of the active bars with a computable situation are up days "
                           "(close above prior close) in a falling coin (60-bar change below -10%) "
                           "with a short forecast"),
            "reading": reading_sit + ".",
        }

    # ---------- 2. criterion ----------
    cases = pd.DataFrame(case_rows, columns=["coin", "day", "x", "ag"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_x = float(cases["x"].mean()) if n_cases else None
    t_main = None
    if n_cases > 1:
        dev = cases["x"] - mean_x
        s = dev.groupby(cases["day"]).sum().values
        se = np.sqrt(np.sum(s ** 2)) / n_cases
        t_main = float(mean_x / se) if se > 0 else None

    cg = cases.dropna(subset=["ag"]).sort_values(["ag", "day", "coin"], kind="mergesort").reset_index(drop=True)
    k = len(cg) // 5
    diff = None
    welch = None
    if k >= 1:
        bot = cg["x"].values[:k]
        top = cg["x"].values[-k:]
        diff = float(top.mean() - bot.mean())
        if k >= 2:
            tt = stats.ttest_ind(top, bot, equal_var=False)
            welch = float(tt.statistic) if np.isfinite(tt.statistic) else None
    sup_pass = (diff > 0) if diff is not None else None

    counts = {"cases": n_cases, "distinct days": n_days,
              "cases in top fifth": int(k), "cases in bottom fifth": int(k)}

    reading = (reading_sit + "; each fifth is the floor(n/5) cases with the highest or lowest agitation "
               "(ties broken by day then coin), and the plan's minimum counts, which it calls inconclusive, "
               "give 'not observable' as the workflow requires.")

    main = {"name": "mean unusual move of the short over the next day (drift removed)",
            "value": mean_x,
            "statistic": ({"name": "t, cases on the same day taken together", "value": t_main}
                          if t_main is not None else None),
            "threshold": "above 0 with t >= 2 to confirm; below 0 with t <= -2 to reject"}
    sup = {"name": "top-fifth minus bottom-fifth mean unusual move by agitation"
                   + (f" (Welch t {welch:.3f})" if welch is not None else ""),
           "value": diff, "passed": sup_pass}

    if n_cases < 200 or n_days < 150 or k < 40:
        miss = []
        if n_cases < 200: miss.append(f"{n_cases} cases < 200")
        if n_days < 150: miss.append(f"{n_days} days < 150")
        if k < 40: miss.append(f"{k} cases per fifth < 40")
        status, decided = "not observable", "minimum count not reached: " + ", ".join(miss) + "."
    elif mean_x is not None and t_main is not None and mean_x > 0 and t_main >= 2 and diff is not None and diff > 0:
        status, decided = "confirmed", "the mean unusual move is above 0 with t >= 2 and the top-minus-bottom fifth difference is above 0."
    elif mean_x is not None and t_main is not None and mean_x < 0 and t_main <= -2:
        status, decided = "rejected", "the mean unusual move is below 0 with t <= -2: the rises carry on."
    elif welch is not None and welch <= -2:
        status, decided = "rejected", "the top-minus-bottom fifth difference has Welch t <= -2: the give-back shrinks with agitation."
    else:
        status = "inconclusive"
        if t_main is not None and mean_x is not None and mean_x > 0 and t_main >= 2:
            decided = "the main measure is positive with t >= 2 but the fifths difference is not above 0."
        else:
            decided = "the main t is between -2 and 2 and no reject rule holds."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
