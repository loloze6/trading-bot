import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.fall_x_width.last_history_value"

    def to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = s.astype(float)
            med = np.nanmedian(np.abs(v.values)) if len(v) else 0
            unit = "s"
            if med > 1e17:
                unit = "ns"
            elif med > 1e14:
                unit = "us"
            elif med > 1e11:
                unit = "ms"
            dt = pd.to_datetime(v, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.strftime("%Y-%m-%d").values

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    case_rows = []  # (day, forecast, excess)

    for coin, wins in bars.items():
        # coin's mean daily return over all windows together
        all_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float)
            nxt = close.shift(-1) / close - 1.0  # inside this window only
            all_rets.append(nxt.dropna().values)
            per_win.append((d, close, nxt))
        if not per_win:
            continue
        allr = np.concatenate(all_rets) if all_rets else np.array([])
        coin_mean = float(np.mean(allr)) if len(allr) else np.nan

        for d, close, nxt in per_win:
            fc = pd.to_numeric(d["forecast"], errors="coerce").astype(float)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").astype(float)
            else:
                raw = pd.Series(np.nan, index=d.index)
            price_fall = close.diff() < 0
            fell = pd.Series(
                np.where(raw.notna(), raw > 0, price_fall), index=d.index
            ).astype(bool)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & fell & (fc > 0)).sum())

            # cases for the criterion
            rt = d["regime_trend"].astype(str).str.lower()
            ra = d["regime_agitation"].astype(str).str.lower()
            reg = (rt == "falling") & (ra == "agitated")
            m = reg & (fc > 0) & nxt.notna()
            if m.any() and np.isfinite(coin_mean):
                days = to_day(d["timestamp"])
                for i in np.where(m.values)[0]:
                    case_rows.append((days[i], float(fc.iloc[i]),
                                      float(nxt.iloc[i] - coin_mean)))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = ("slope t of next-day excess return on forecast, regime bars "
                 "with forecast > 0, clustered by day")
    threshold = "t >= 2 confirms (with positive mean excess); t <= -2 rejects"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None,
                             "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are down days "
                           "(positive fall-times-width reading) with a long forecast, "
                           "as the Fidelity's situation and long side require."
                           if n_active > 0 else
                           "No bar has a non-zero forecast, so the config never takes "
                           "the plan's situation."),
            "reading": "The situation is a down day (raw component > 0, or a lower close "
                       "where it is not recorded) with forecast > 0; regime is not checked here.",
        }

    # ---------- criterion ----------
    n_cases = len(case_rows)
    days_arr = np.array([r[0] for r in case_rows]) if n_cases else np.array([])
    n_days = int(len(np.unique(days_arr))) if n_cases else 0
    counts = {"cases with forecast > 0": int(n_cases),
              "distinct days": n_days}
    reading = ("The minimum is read as at least 100 cases (regime bars with forecast > 0 and "
               "a next-day return in the same window) and at least 50 distinct days; the "
               "slope's t uses OLS with an intercept and day-clustered standard errors "
               "(residual-weighted deviations summed per day, G/(G-1) correction), and the "
               "excess return subtracts the coin's mean next-day return over all its windows.")

    sup_name = "mean next-day excess return over cases with forecast > 0"

    if n_cases < 100 or n_days < 50:
        mean_ex = float(np.mean([r[2] for r in case_rows])) if n_cases else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None,
                             "statistic": None, "threshold": threshold},
            "supporting_check": {"name": sup_name, "value": mean_ex,
                                 "passed": (mean_ex > 0) if mean_ex is not None else None},
            "counts": counts,
            "decided_by": "The plan's minimum of 100 cases with forecast > 0 on at least "
                          "50 distinct days is not reached.",
            "reading": reading,
        }

    x = np.array([r[1] for r in case_rows], dtype=float)
    y = np.array([r[2] for r in case_rows], dtype=float)
    X = np.column_stack([np.ones(n_cases), x])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ (X.T @ y)
    u = y - X @ beta
    uniq, inv = np.unique(days_arr, return_inverse=True)
    G = len(uniq)
    scores = np.zeros((G, 2))
    np.add.at(scores, inv, X * u[:, None])
    meat = scores.T @ scores
    V = XtX_inv @ meat @ XtX_inv
    if G > 1:
        V = V * (G / (G - 1.0))
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    t = float(slope / se) if np.isfinite(se) and se > 0 else float("nan")

    mean_ex = float(np.mean(y))
    sup_pass = bool(mean_ex > 0)

    if np.isfinite(t) and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean next-day excess return is positive."
    elif np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif np.isfinite(t) and t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return is 0 or below."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": t if np.isfinite(t) else None,
                         "statistic": {"name": "slope t (day-clustered OLS)",
                                       "value": t if np.isfinite(t) else None},
                         "threshold": threshold},
        "supporting_check": {"name": sup_name, "value": mean_ex, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
