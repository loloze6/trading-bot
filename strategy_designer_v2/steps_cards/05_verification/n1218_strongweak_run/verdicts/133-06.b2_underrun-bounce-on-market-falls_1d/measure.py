import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    TOL = 1e-12
    GAP_COL = "debug_info.components.under.last_history_value"
    MKT_COL = "debug_info.components.fall.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            r0 = np.log(close / close.shift(1))
            rets = [r0]
            k = 1
            while f"other_close_{k}" in df.columns:
                oc = pd.to_numeric(df[f"other_close_{k}"], errors="coerce")
                rets.append(np.log(oc / oc.shift(1)))
                k += 1
            mkt_re = pd.concat(rets, axis=1).mean(axis=1, skipna=True)
            gap_re = r0 - mkt_re

            gap = pd.to_numeric(df[GAP_COL], errors="coerce") if GAP_COL in df.columns else pd.Series(np.nan, index=df.index)
            mkt = pd.to_numeric(df[MKT_COL], errors="coerce") if MKT_COL in df.columns else pd.Series(np.nan, index=df.index)
            gap = gap.where(gap.notna(), gap_re)
            mkt = mkt.where(mkt.notna(), mkt_re)

            others_sum = 11.0 * mkt - gap  # = 11 x others' average move
            situation = (gap < 0) & (others_sum <= TOL)

            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            agree = active & situation.fillna(False) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    threshold_txt = "confirm: t >= 2 and supporting check passes; reject: t <= -2; else inconclusive; minimum 50 cases over at least 30 distinct days"
    main_name = "mean 2-bar excess return over holding the coin, cases with forecast > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("No active bars in the record." if agreement is None else
                           f"Only {agreement:.3f} of the bars with a non-zero forecast are long bars where the coin's 1-day move against the market is below 0 and the other coins' average move is at or below 0 (needs 0.90)."),
            "reading": "The situation was rebuilt from the recorded raw values of 'under' (gap) and 'fall' (market move), falling back to log returns of the coin and its 11 others where not recorded; others' average = (11 x market - gap) / 11.",
        }

    # ---------- 2. Criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        coin_all = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_all.append(r)
                if np.isfinite(fc[t]) and fc[t] > 0 and not pd.isna(ts[t]):
                    coin_cases.append((r, float(fc[t]), ts[t].strftime("%Y-%m-%d")))
        if len(coin_all) == 0:
            continue
        drift = float(np.mean(coin_all))
        for r, f, d in coin_cases:
            case_rows.append({"excess": r - drift, "forecast": f, "day": d})

    cases = pd.DataFrame(case_rows, columns=["excess", "forecast", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t_stat = None
    if n_cases >= 2:
        dev = cases["excess"] - mean_ex
        per_day = dev.groupby(cases["day"]).sum()
        G = len(per_day)
        if G >= 2:
            var_sum = float((per_day ** 2).sum()) * G / (G - 1)
            se = np.sqrt(var_sum) / n_cases
            if se > 0:
                t_stat = float(mean_ex / se)

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = cases["forecast"].median()
        top = cases.loc[cases["forecast"] > med, "excess"]
        bot = cases.loc[cases["forecast"] <= med, "excess"]
        if len(top) > 0 and len(bot) > 0:
            sup_val = float(top.mean() - bot.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": {"name": "t of the mean, cases of one day taken together", "value": t_stat} if t_stat is not None else None,
        "threshold": threshold_txt,
    }
    supporting = {"name": "mean excess of top-half forecast cases minus bottom-half", "value": sup_val, "passed": sup_pass}

    if n_cases < 50 or n_days < 30:
        status = "not observable"
        decided = f"Minimum not reached: {n_cases} cases over {n_days} distinct days (needs at least 50 cases over at least 30 days)."
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed."
    elif t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean excess return has a t of 2 or more and the top-half cases beat the bottom-half cases."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "The t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    elif t_stat <= -2:
        status = "rejected"
        decided = "The mean excess return has a t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are bars at grid positions 0, 2, 4, ... of each window with forecast > 0 and a close two bars later in the same window, the holding drift is the coin's mean 2-bar return on that same grid over all its windows, the day t sums deviations per UTC calendar day with a G/(G-1) correction, and the top half is the cases with forecast strictly above the cases' median (the rest bottom half)."),
    }
