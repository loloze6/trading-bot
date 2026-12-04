import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "close_low_location"
    MIN_DAYS = 100

    def _comp_raw(df):
        """Raw value of the component (last_history_value), NaN where not recorded."""
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and c.get("last_history_value") is not None:
                        try:
                            out[i] = float(c["last_history_value"])
                        except Exception:
                            pass
        return out

    # ---------- collect per-bar data, per coin ----------
    sit_active = 0
    sit_agree = 0
    cases = []  # (coin, day, forecast, fwd_ret)
    coin_rets = {}

    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            high = pd.to_numeric(df["high"], errors="coerce").to_numpy(dtype=float)
            low = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)

            # next-bar return inside this window only
            fwd = np.full(len(df), np.nan)
            if len(df) > 1:
                fwd[:-1] = close[1:] / close[:-1] - 1.0
            rets_all.append(fwd[np.isfinite(fwd)])

            # situation: close in the lower half of the day's own high-low range
            raw = _comp_raw(df)
            mid = (high + low) / 2.0
            price_low_half = close < mid
            low_half = np.where(np.isfinite(raw), raw < 0, price_low_half)

            active = np.isfinite(fc) & (fc != 0)
            sit_active += int(active.sum())
            sit_agree += int((active & low_half & (fc > 0)).sum())

            # cases of the main measure: regime bars with forecast > 0
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            in_reg = (rt == "choppy") & (ra == "agitated")
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").to_numpy()
            sel = in_reg & np.isfinite(fc) & (fc > 0) & np.isfinite(fwd)
            for i in np.where(sel)[0]:
                cases.append((coin, days[i], fc[i], fwd[i]))
        if rets_all:
            r = np.concatenate(rets_all)
            coin_rets[coin] = float(np.mean(r)) if len(r) else np.nan

    agreement = (sit_agree / sit_active) if sit_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean next-day excess return (vs coin's mean daily return) on choppy-agitated bars with forecast > 0"
    main_thr = "confirm: mean > 0 with day-pooled t >= 2; reject: mean < 0 with t <= -2"
    sup_name = "grading: excess return above-median forecast minus below-median, Welch t"
    reading = ("Cases are every choppy-agitated bar with forecast > 0 (the plan's words, not only forecast rises); "
               "the main t pools cases per UTC day (deviations summed per day, cluster SE with D/(D-1) correction); "
               "the grading split uses cases strictly above vs strictly below the median forecast; "
               "the plan's 100-day minimum, if unmet, gives 'not observable'; the situation uses the recorded raw "
               "value < 0 (close below the range's middle), else the prices.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(sit_active), "active bars in situation on long side": int(sit_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars closing in the lower "
                           "half of the day's range, as the plan's situation requires."),
            "reading": reading,
        }

    if cases:
        cdf = pd.DataFrame(cases, columns=["coin", "day", "fc", "fwd"])
        cdf["mu"] = cdf["coin"].map(coin_rets)
        cdf["ex"] = cdf["fwd"] - cdf["mu"]
        cdf = cdf[np.isfinite(cdf["ex"])]
    else:
        cdf = pd.DataFrame(columns=["coin", "day", "fc", "fwd", "mu", "ex"])

    n = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n else 0
    counts = {"distinct days with a case": n_days, "cases": n}

    mean_ex = float(cdf["ex"].mean()) if n else None
    t_main = None
    if n >= 2 and n_days >= 2:
        dev = cdf["ex"] - mean_ex
        S = dev.groupby(cdf["day"]).sum().to_numpy(dtype=float)
        se = np.sqrt(np.sum(S ** 2) * n_days / (n_days - 1)) / n
        if se > 0:
            t_main = float(mean_ex / se)

    # supporting check: grading
    t_sup = None
    if n >= 2:
        med = cdf["fc"].median()
        hi = cdf.loc[cdf["fc"] > med, "ex"].to_numpy(dtype=float)
        lo = cdf.loc[cdf["fc"] < med, "ex"].to_numpy(dtype=float)
        if len(hi) >= 2 and len(lo) >= 2:
            tt = stats.ttest_ind(hi, lo, equal_var=False)
            if np.isfinite(tt.statistic):
                t_sup = float(tt.statistic)
        counts["cases above median forecast"] = int(len(hi))
        counts["cases below median forecast"] = int(len(lo))
    sup_pass = None if t_sup is None else bool(t_sup >= 2.0)

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days with a case, under the plan's minimum of {MIN_DAYS}."
    elif t_main is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_main >= 2.0:
        if sup_pass:
            status = "confirmed"
            decided = "The mean excess return is positive with t >= 2 and the grading check's Welch t is >= 2."
        else:
            status = "inconclusive"
            decided = "A positive main measure with t >= 2 whose grading check fails (Welch t < 2) is inconclusive."
    elif mean_ex < 0 and t_main <= -2.0:
        status = "rejected"
        decided = "The mean excess return is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main measure has |t| < 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t_main is None else {"name": "t of the mean, cases pooled per day", "value": t_main},
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": t_sup, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
