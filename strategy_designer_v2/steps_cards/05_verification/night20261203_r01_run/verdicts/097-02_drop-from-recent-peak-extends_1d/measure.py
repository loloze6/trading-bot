import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    COMP = "drop_in_ranges"
    COL_FLAT = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_nested(v):
        if v is None:
            return np.nan
        if isinstance(v, float) and np.isnan(v):
            return np.nan
        d = v
        if isinstance(v, str):
            try:
                d = json.loads(v)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            x = c.get("last_history_value")
            try:
                return float(x) if x is not None else np.nan
            except Exception:
                return np.nan
        x = d.get(COMP + ".last_history_value")
        try:
            return float(x) if x is not None else np.nan
        except Exception:
            return np.nan

    def _raw_series(df):
        if COL_FLAT in df.columns:
            raw = pd.to_numeric(df[COL_FLAT], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_nested).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        return raw.reset_index(drop=True)

    # ---------- 1. situation check (all bars, all coins, all windows) ----------
    n_active = 0
    n_agree = 0
    coin_returns = {}   # coin -> list of grid 10-bar returns (all windows)
    grid_rows = []      # candidate grid cases

    for coin, wins in bars.items():
        coin_returns.setdefault(coin, [])
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).reset_index(drop=True)
            raw = _raw_series(df)
            # price version of the situation: close below the highest close of the 5 prior bars
            prior_high = close.shift(1).rolling(5, min_periods=5).max()
            price_situ = (close < prior_high)
            situ = pd.Series(np.where(raw.notna(), raw > 0, price_situ), index=df.index).astype(bool)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

            ts = pd.to_datetime(df["timestamp"], utc=True)
            trend = df["regime_trend"].astype(str).reset_index(drop=True)
            agit = df["regime_agitation"].astype(str).reset_index(drop=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close.iloc[i], close.iloc[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_returns[coin].append(r)
                grid_rows.append({
                    "coin": coin,
                    "day": ts.iloc[i].floor("D"),
                    "f": float(fc.iloc[i]),
                    "r": r,
                    "regime_ok": (trend.iloc[i] == "rising") and (agit.iloc[i] == "agitated"),
                })

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else agreement >= 0.9

    threshold_txt = "confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2"
    reading = ("Situation = recorded raw drop > 0 (price rebuild where missing) with forecast < 0; grid = rows 0,10,20,... "
               "of each window with a full 10-bar return; coin mean 10-bar return over all its windows' grid; "
               "main t = mean over cases with standard error from per-day summed deviations; deeper half = |forecast| "
               "strictly above the median; the plan's minimum (30 cases on 30 distinct days) is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of the bars with a nonzero forecast are short bars where the close is below its "
                           "prior 5-day closing high, under the 90%% required." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_returns.items()}
    cases = [g for g in grid_rows if g["regime_ok"] and g["f"] != 0]
    for g in cases:
        g["ex"] = g["r"] - coin_mean[g["coin"]]
        g["val"] = (g["f"] / 10.0) * g["ex"]
    cdf = pd.DataFrame(cases, columns=["coin", "day", "f", "r", "regime_ok", "ex", "val"])
    cdf = cdf.dropna(subset=["val"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"grid cases with a nonzero forecast": n_cases, "distinct days": n_days}

    main_name = "mean of (forecast/10) x excess 10-bar return on regime grid cases"
    mean_val = None
    t_val = None
    if n_cases > 0:
        mean_val = float(cdf["val"].mean())
        dev = cdf["val"] - mean_val
        S = dev.groupby(cdf["day"]).sum()
        D = len(S)
        if D > 1:
            var_mean = float((S ** 2).sum()) / (n_cases ** 2) * D / (D - 1)
            if var_mean > 0:
                t_val = mean_val / np.sqrt(var_mean)

    # supporting check
    sup_val = None
    sup_t = None
    sup_pass = None
    if n_cases > 0:
        a = cdf["f"].abs()
        med = float(a.median())
        deep = cdf.loc[a > med, "ex"].values
        shallow = cdf.loc[a <= med, "ex"].values
        if len(deep) >= 2 and len(shallow) >= 2:
            sup_val = float(np.mean(deep) - np.mean(shallow))
            tt = stats.ttest_ind(deep, shallow, equal_var=False)
            sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(sup_val < 0)
        elif len(deep) >= 1 and len(shallow) >= 1:
            sup_val = float(np.mean(deep) - np.mean(shallow))
            sup_pass = bool(sup_val < 0)

    main = {
        "name": main_name,
        "value": mean_val,
        "statistic": ({"name": "t of the mean (cases of a day summed)", "value": float(t_val)}
                      if t_val is not None and np.isfinite(t_val) else None),
        "threshold": threshold_txt,
    }
    support = {
        "name": "excess 10-bar return, deeper half minus shallower half (Welch t %s)"
                % ("%.2f" % sup_t if sup_t is not None else "n/a"),
        "value": sup_val,
        "passed": sup_pass,
    }

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = ("The minimum of 30 grid cases with a nonzero forecast on at least 30 distinct days is not reached "
                   "(%d cases, %d days)." % (n_cases, n_days))
    elif t_val is None or not np.isfinite(t_val):
        status = "inconclusive"
        decided = "The main measure's t cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_val > 0 and t_val >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The main mean is positive with t >= 2 and the deeper half falls more than the shallower half."
    elif mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "The main mean is negative with t <= -2: shorts sized by the drop lose against holding the coin."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The main t is >= 2 but the deeper half does not fall more than the shallower half."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
