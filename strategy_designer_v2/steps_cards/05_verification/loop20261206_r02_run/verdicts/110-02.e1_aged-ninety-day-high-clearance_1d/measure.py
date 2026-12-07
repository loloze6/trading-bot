import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    BAND = 2.0
    PERIOD = 90
    MIN_CASES = 30
    MIN_DAYS = 30

    # ---------- helpers ----------
    def comp_value(df, cid, field="last_history_value"):
        flat = f"debug_info.components.{cid}.{field}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].reset_index(drop=True)
            for i, v in enumerate(col):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(cid)
                    if isinstance(c, str):
                        try:
                            c = json.loads(c)
                        except Exception:
                            c = None
                    if isinstance(c, dict) and c.get(field) is not None:
                        try:
                            out[i] = float(c.get(field))
                        except Exception:
                            pass
        return pd.Series(out)

    def recompute_age(close):
        # age "since": bars from the cleared prior-90 closing high to the clearing bar; 0 otherwise
        c = close.values
        n = len(c)
        age = np.full(n, np.nan)
        for t in range(n):
            if t < PERIOD:
                continue
            prior = c[t - PERIOD:t]
            if np.any(np.isnan(prior)) or np.isnan(c[t]):
                continue
            mx = prior.max()
            if c[t] > mx:
                j = np.where(prior == mx)[0][-1]
                age[t] = float(PERIOD - j)
            else:
                age[t] = 0.0
        return pd.Series(age)

    def clustered_t(values, days):
        values = np.asarray(values, float)
        n = len(values)
        if n < 2:
            return None
        m = values.mean()
        dev = pd.Series(values - m).groupby(np.asarray(days)).sum().values
        D = len(dev)
        if D < 2:
            return None
        var = (D / (D - 1.0)) * np.sum(dev ** 2) / n ** 2
        if var <= 0:
            return None
        return float(m / np.sqrt(var))

    # ---------- pass over the record ----------
    n_active = 0
    n_agree = 0
    case_rows = []
    coin_means = {}

    for coin, wins in bars.items():
        grid_rets = []
        prepared = []
        for w, df0 in wins.items():
            df = df0.reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).reset_index(drop=True)
            # coin's non-overlapping 20-bar returns, grid from each window's first row
            for p in range(0, len(df) - H, H):
                a, b = close.iloc[p], close.iloc[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)

            rec_age = comp_value(df, "peak_age", "last_history_value")
            need_fallback = rec_age.isna()
            age = rec_age.copy()
            if need_fallback.any():
                rc = recompute_age(close)
                age[need_fallback] = rc[need_fallback]

            # situation check: active bars must be clearing bars (age >= 1) with a long forecast
            active = fc != 0
            situ = age >= 1
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

            prepared.append((w, df, close, fc, age))
        coin_means[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

        for w, df, close, fc, age in prepared:
            # bets: rise of the long forecast by >= band from its lowest level since the last bet
            low = 0.0
            bets = []
            for t in range(len(fc)):
                f = fc.iloc[t]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND:
                    bets.append(t)
                    low = f
                else:
                    low = min(low, f)
            rt = df["regime_trend"].astype(str).reset_index(drop=True) if "regime_trend" in df.columns else None
            ra = df["regime_agitation"].astype(str).reset_index(drop=True) if "regime_agitation" in df.columns else None
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce").reset_index(drop=True)
            seen_cells = set()
            for t in bets:
                cell = t // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if rt is not None and ra is not None:
                    if not (rt.iloc[t] == "rising" and ra.iloc[t] == "calm"):
                        continue
                if t + H >= len(df):
                    continue
                a, b = close.iloc[t], close.iloc[t + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                cm = coin_means[coin]
                if not np.isfinite(cm):
                    continue
                case_rows.append({
                    "coin": coin, "window": w,
                    "day": ts.iloc[t].strftime("%Y-%m-%d") if pd.notna(ts.iloc[t]) else f"{coin}-{w}-{t}",
                    "excess": (b / a - 1.0) - cm,
                    "age": age.iloc[t],
                })

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean excess 20-bar forward return of cases over holding the coin"
    thr = "confirm: mean > 0 with day-pooled t >= 2 and age difference > 0; reject: t <= -2 or age-difference Welch t <= -2"
    reading = ("Situation = bars with recorded peak_age >= 1 (recomputed from closes where not recorded), side long; "
               "cases are long-side band rises of the forecast, first per 20-bar grid cell of each window, kept only on bars "
               "the record's regime columns read rising and calm and with close[t+20] in the window; the day-pooled t uses "
               "per-day summed deviations with a D/(D-1) correction; the plan's minimum of 30 cases and 30 days is applied "
               "as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of active bars are 90-day closing-high clearing bars with a long forecast "
                           "(below 90%): the config's forecast does not follow the plan's situation and side."),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["coin", "window", "day", "excess", "age"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t_main = clustered_t(cases["excess"].values, cases["day"].values) if n_cases else None

    diff = None
    welch_t = None
    sc = cases.dropna(subset=["age"])
    if len(sc) > 0:
        med = sc["age"].median()
        old = sc.loc[sc["age"] > med, "excess"].values
        young = sc.loc[sc["age"] <= med, "excess"].values
        if len(old) > 0 and len(young) > 0:
            diff = float(old.mean() - young.mean())
            if len(old) > 1 and len(young) > 1:
                r = stats.ttest_ind(old, young, equal_var=False)
                if np.isfinite(r.statistic):
                    welch_t = float(r.statistic)
    sup_passed = None if diff is None else bool(diff > 0)

    supporting = {"name": "mean excess return, older-than-median peak age minus at/below median",
                  "value": diff, "passed": sup_passed}
    main = {"name": main_name, "value": mean_ex,
            "statistic": None if t_main is None else {"name": "t of the mean, cases of one day pooled", "value": t_main},
            "threshold": thr}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = f"The plan's minimum is not reached: {n_cases} cases on {n_days} distinct days (needs 30 of each)."
    elif (t_main is not None and t_main <= -2) or (welch_t is not None and welch_t <= -2):
        status = "rejected"
        decided = "Reject rule met: the main t is <= -2 or the older-minus-younger difference has Welch t <= -2."
    elif mean_ex is not None and mean_ex > 0 and t_main is not None and t_main >= 2 and sup_passed:
        status = "confirmed"
        decided = "Confirm rule met: mean excess return > 0 with t >= 2 and older-minus-younger difference > 0."
    else:
        status = "inconclusive"
        decided = "Neither rule met: the main t is between -2 and 2, or t >= 2 with an age difference not above 0 (Welch t above -2)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
