import json
import numpy as np
import pandas as pd


def _get_component(dbg, comp_id, key="last_history_value"):
    if dbg is None:
        return np.nan
    if isinstance(dbg, float) and np.isnan(dbg):
        return np.nan
    if isinstance(dbg, str):
        try:
            dbg = json.loads(dbg)
        except Exception:
            return np.nan
    if not isinstance(dbg, dict):
        return np.nan
    c = dbg.get(comp_id)
    if c is None and "components" in dbg and isinstance(dbg["components"], dict):
        c = dbg["components"].get(comp_id)
    if not isinstance(c, dict):
        return np.nan
    v = c.get(key)
    try:
        return float(v)
    except Exception:
        return np.nan


def _stretch_series(df):
    col = "debug_info.components.stretch.last_history_value"
    if col in df.columns:
        rec = pd.to_numeric(df[col], errors="coerce")
    elif "debug_info.components" in df.columns:
        rec = df["debug_info.components"].apply(lambda d: _get_component(d, "stretch"))
        rec = pd.to_numeric(rec, errors="coerce")
    else:
        rec = pd.Series(np.nan, index=df.index)
    close = df["close"].astype(float)
    sma = close.rolling(20, min_periods=20).mean()
    usual = close.pct_change().rolling(20, min_periods=20).std() * close
    calc = (close - sma) / usual.replace(0, np.nan)
    return rec.where(rec.notna(), calc)


def _vol_ratio(df):
    v = df["volume"].astype(float)
    short = v.rolling(5, min_periods=5).mean()
    long = v.shift(5).rolling(30, min_periods=30).mean()
    return short / long.replace(0, np.nan)


def _clustered_t(x, groups):
    x = np.asarray(x, float)
    n = len(x)
    if n < 2:
        return np.nan
    m = x.mean()
    s = pd.Series(x - m).groupby(np.asarray(groups)).sum().values
    g = len(s)
    if g < 2:
        return np.nan
    var = (g / (g - 1.0)) * np.sum(s ** 2) / n ** 2
    if var <= 0:
        return np.nan
    return float(m / np.sqrt(var))


def measure(bars):
    H = 10
    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    n_unknown = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            vr = _vol_ratio(df)
            st = _stretch_series(df)
            active = fc != 0
            known = vr.notna() & st.notna()
            sit = (vr > 1.0) & (st >= 2.0 - 1e-9) & (fc > 0)
            n_unknown += int((active & ~known).sum())
            act_known = active & known
            n_active += int(act_known.sum())
            n_agree += int((act_known & sit).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9) or n_active == 0
    reading_check = ("situation check: the 5-bar volume ratio is recomputed from volumes within each window "
                     "(mean of last 5 bars over the mean of the 30 before), the stretch is read from the recorded "
                     "last_history_value (recomputed only where missing), and active bars whose values cannot be "
                     f"computed for lack of in-window history ({n_unknown}) are left out of the share")
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("fewer than 90 % of the active bars are long bars with the 5-day volume above the prior "
                           "30-day mean and the close at least 2 usual moves above its 20-day SMA"),
            "reading": reading_check,
        }

    # ---------- criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for p in range(0, len(df) - H, H):
                if not (np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0):
                    continue
                r = close[p + H] / close[p] - 1.0
                all_rets.append(r)
                if np.isfinite(fc[p]) and fc[p] > 0:
                    coin_cases.append((r, float(fc[p]), ts.iloc[p].floor("D")))
        if not all_rets:
            continue
        hold = float(np.mean(all_rets))
        for r, f, d in coin_cases:
            case_rows.append({"coin": coin, "excess": r - hold, "forecast": f, "day": d})

    cases = pd.DataFrame(case_rows, columns=["coin", "excess", "forecast", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t = _clustered_t(cases["excess"].values, cases["day"].values) if n_cases else np.nan
    t_val = None if (t is None or not np.isfinite(t)) else float(t)

    sup_val, sup_pass = None, None
    if n_cases:
        med = cases["forecast"].median()
        hi = cases.loc[cases["forecast"] > med, "excess"]
        lo = cases.loc[cases["forecast"] <= med, "excess"]
        if len(hi) and len(lo):
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)

    main = {
        "name": "mean excess 10-bar forward return over holding on grid bars with forecast > 0",
        "value": mean_ex,
        "statistic": {"name": "t of the mean, cases of one day taken together", "value": t_val} if t_val is not None else None,
        "threshold": "positive with t >= 2 to confirm, negative with t <= -2 to reject, at least 30 independent cases",
    }
    sup = {"name": "mean excess above median forecast minus at or below median",
           "value": sup_val, "passed": sup_pass}
    counts = {"independent cases (days)": n_days, "cases (coin-grid bars)": n_cases}

    reading = (reading_check + "; independent cases are the distinct days the cases fall on (cases of one day taken "
               "together, as the t), the t uses deviations summed per day, and holding is each coin's mean 10-bar "
               "return on the same non-overlapping grid of all its windows.")

    if n_days < 30:
        status = "not observable"
        decided = f"fewer than 30 independent cases ({n_days} days), the plan's minimum count."
    elif t_val is not None and mean_ex > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "mean excess positive with t >= 2 over at least 30 independent cases, and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the supporting check (further above the mean, larger rise) fails."
    elif t_val is not None and mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "mean excess negative with t <= -2 over at least 30 independent cases."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
