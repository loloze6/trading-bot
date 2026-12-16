import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "down_vol_share"
    HORIZON = 1
    MIN_DAYS = 100

    def _get_comp_value(df, key):
        # Return a float Series with the component's recorded value, NaN where missing.
        flat = f"debug_info.components.{COMP}.{key}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" not in df.columns:
            return out
        vals = []
        for v in df["debug_info.components"].values:
            x = np.nan
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    y = c.get(key)
                    try:
                        x = float(y) if y is not None else np.nan
                    except Exception:
                        x = np.nan
            vals.append(x)
        return pd.Series(vals, index=df.index, dtype=float)

    def _recompute_raw(df, period=10):
        # Share of the last `period` bars' volume traded on down closes, minus 0.5 (centred form).
        close = pd.to_numeric(df["close"], errors="coerce")
        vol = pd.to_numeric(df["volume"], errors="coerce")
        down = (close.diff() < 0).astype(float)
        dv = (vol * down).rolling(period, min_periods=period).sum()
        tv = vol.rolling(period, min_periods=period).sum()
        share = dv / tv.replace(0, np.nan)
        return share - 0.5

    # ---- 1. coin mean daily return over all windows (holding the coin) ----
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            df = df.sort_values("timestamp")
            c = pd.to_numeric(df["close"], errors="coerce").values
            r = c[HORIZON:] / c[:-HORIZON] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---- 2. situation check + collect cases ----
    n_active = 0
    n_agree = 0
    recomputed_any = False
    case_rows = []  # (day, value, forecast, excess)

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _get_comp_value(df, "last_history_value")
            if raw.isna().any():
                active_missing = (fc != 0) & raw.isna()
                if active_missing.any():
                    rec = _recompute_raw(df)
                    raw = raw.where(~raw.isna(), rec)
                    recomputed_any = True

            active = fc != 0
            n_active += int(active.sum())
            # situation: down-day volume share above half (centred raw > 0), expected side short
            agree = active & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

            # cases for the criterion
            close = pd.to_numeric(df["close"], errors="coerce")
            nxt = close.shift(-HORIZON) / close - 1.0
            trend = df["regime_trend"].astype(str).str.strip().str.lower()
            agit = df["regime_agitation"].astype(str).str.strip().str.lower()
            rc = (trend == "rising") & (agit == "calm")
            mu = coin_mean.get(coin, np.nan)
            sel = rc & (fc < 0) & nxt.notna() & np.isfinite(mu)
            if sel.any():
                ts = pd.to_datetime(df.loc[sel, "timestamp"], utc=True)
                excess = (nxt[sel] - mu).values
                f = fc[sel].values
                for d, fv, ex in zip(ts.dt.floor("D").values, f, excess):
                    case_rows.append((d, (fv / 10.0) * ex, fv, ex))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    threshold_txt = ("confirm if t >= 2 over at least 100 days with correlation > 0; "
                     "reject if t <= -2 over at least 100 days")
    main_name = "mean of (forecast/10) x (next-day return minus coin mean daily return), summed per day"

    reading = ("Situation taken as the recorded raw centred down-day volume share above 0 with a negative forecast"
               + (" (raw recomputed from prices as share of 10-day volume on closes below the previous close, minus 0.5, where not recorded)" if recomputed_any else "")
               + "; days are UTC calendar days of the bar's timestamp, the 100-day minimum counts distinct days with a "
               "rising calm case having a next-day return, and the correlation is Pearson over the case bars.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are short bars where down days carried "
                           "more than half of the past-10-day volume, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---- 3. main measure ----
    if case_rows:
        cdf = pd.DataFrame(case_rows, columns=["day", "val", "fc", "ex"])
        daily = cdf.groupby("day")["val"].sum()
        n_days = int(len(daily))
        n_cases = int(len(cdf))
    else:
        cdf = pd.DataFrame(columns=["day", "val", "fc", "ex"])
        daily = pd.Series(dtype=float)
        n_days = 0
        n_cases = 0

    mean_val = float(daily.mean()) if n_days > 0 else None
    if n_days > 1:
        sd = float(daily.std(ddof=1))
        t = float(mean_val / (sd / np.sqrt(n_days))) if sd > 0 else None
    else:
        t = None

    corr = None
    if n_cases > 2:
        f = cdf["fc"].astype(float).values
        e = cdf["ex"].astype(float).values
        if np.std(f) > 0 and np.std(e) > 0:
            corr = float(stats.pearsonr(f, e)[0])
    corr_pass = (corr > 0) if corr is not None else None

    counts = {"distinct days holding a nonzero forecast": n_days, "cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days hold a nonzero forecast in the rising calm regime, below the plan's minimum of 100."
    elif t is None:
        status = "inconclusive"
        decided = "The t-statistic could not be computed (zero dispersion across days), so neither confirm nor reject is met."
    elif t >= 2:
        if corr_pass:
            status = "confirmed"
            decided = "The main measure's t is 2 or more over at least 100 days and the forecast/excess-return correlation is above 0."
        else:
            status = "inconclusive"
            decided = "The main measure's t is 2 or more but the supporting correlation is not above 0, which the plan calls inconclusive."
    elif t <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less over at least 100 days: shorts on a heavy down-day share lose against holding."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": ({"name": "t of the mean across days", "value": t} if t is not None else None),
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "correlation of forecast with next-day excess return above 0",
            "value": corr,
            "passed": corr_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
