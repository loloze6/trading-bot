import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "depth"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP
    MIN_DAYS = 30

    def _parse_comp(x):
        if x is None:
            return np.nan
        if isinstance(x, float) and np.isnan(x):
            return np.nan
        d = x
        if isinstance(x, str):
            try:
                d = json.loads(x)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _recorded_raw(df):
        if FLAT_COL in df.columns:
            return pd.to_numeric(df[FLAT_COL], errors="coerce")
        if "debug_info.components" in df.columns:
            return df["debug_info.components"].apply(_parse_comp).astype(float)
        return pd.Series(np.nan, index=df.index)

    def _price_raw(df):
        low = pd.to_numeric(df["low"], errors="coerce")
        close = pd.to_numeric(df["close"], errors="coerce")
        prior_low = low.shift(1).rolling(20, min_periods=20).min()
        return (close / prior_low - 1.0) * 100.0

    # ---------- pass 1: per-coin mean daily return over all windows ----------
    coin_mean = {}
    prepared = []
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            ret1 = close.shift(-1) / close - 1.0  # inside the window only
            all_rets.append(ret1.dropna().values)
            prepared.append((coin, w, df, ret1))
        allr = np.concatenate(all_rets) if all_rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---------- situation check + case collection ----------
    n_active = 0
    n_agree = 0
    case_rows = []
    for coin, w, df, ret1 in prepared:
        rec = _recorded_raw(df)
        pr = _price_raw(df)
        raw = rec.where(rec.notna(), pr)
        fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)

        active = fc != 0
        situation = raw < 0
        n_active += int(active.sum())
        n_agree += int((active & situation & (fc > 0)).sum())

        regime = df["regime"].astype(str) if "regime" in df.columns else pd.Series("", index=df.index)
        trend = df["regime_trend"].astype(str) if "regime_trend" in df.columns else pd.Series("", index=df.index)
        is_case = (regime == "mean_reversion") & (trend == "choppy")
        ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
        cm = coin_mean.get(coin, np.nan)
        for i in np.where(is_case.values)[0]:
            r = ret1.iloc[i]
            if pd.isna(r) or pd.isna(cm) or pd.isna(ts.iloc[i]):
                continue
            case_rows.append({
                "coin": coin,
                "day": ts.iloc[i].normalize(),
                "excess": float(r - cm),
                "depth": float(-raw.iloc[i]) if pd.notna(raw.iloc[i]) else np.nan,
            })

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess next-day return on mean_reversion bars in the choppy profile (cases summed per day)"
    threshold = "confirm: mean > 0 with t >= 2 on >= 30 days and depth slope > 0; reject: mean < 0 with t <= -2 on >= 30 days"
    reading = ("Cases are bars with regime 'mean_reversion' and regime_trend 'choppy'; the coin's mean daily return is "
               "over all its windows; the depth slope is an OLS of each coin-bar case's next-day excess return on the "
               "depth below the prior 20-day low (minus last_history_value, recomputed from prices where unrecorded); "
               "the t is the ordinary t of the mean over per-day summed excess returns.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars whose close is below the "
                           "prior 20-day low (agreement %s)." % (
                               "n/a, no active bar" if agreement is None else "%.3f" % agreement)),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "excess", "depth"])
    if len(cases):
        daily = cases.groupby("day")["excess"].sum()
    else:
        daily = pd.Series(dtype=float)
    n_days = int(len(daily))
    n_cases = int(len(cases))

    mean = float(daily.mean()) if n_days > 0 else None
    t = None
    if n_days > 1:
        sd = float(daily.std(ddof=1))
        if sd > 0:
            t = float(mean / (sd / np.sqrt(n_days)))

    slope = None
    sub = cases.dropna(subset=["excess", "depth"])
    if len(sub) >= 3 and sub["depth"].nunique() > 1:
        slope = float(stats.linregress(sub["depth"].values, sub["excess"].values).slope)
    slope_ok = None if slope is None else bool(slope > 0)

    counts = {"days with a case": n_days, "cases (coin-bars)": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 days with a case (%d), so the plan's minimum count is not reached." % n_days
    elif mean is not None and t is not None and mean > 0 and t >= 2 and slope_ok is True:
        status = "confirmed"
        decided = "Mean excess next-day return above 0 with t >= 2 on at least 30 days, and depth slope above 0."
    elif mean is not None and t is not None and mean < 0 and t <= -2:
        status = "rejected"
        decided = "Mean excess next-day return below 0 with t <= -2 on at least 30 days."
    else:
        status = "inconclusive"
        if t is not None and t >= 2 and mean is not None and mean > 0:
            decided = "Positive mean with t >= 2 but the depth slope is not above 0."
        else:
            decided = "The t of the mean excess next-day return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": None if t is None else {"name": "t of the mean (per-day sums)", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {"name": "slope of next-day excess return on depth below the prior 20-day low",
                             "value": slope, "passed": slope_ok},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
