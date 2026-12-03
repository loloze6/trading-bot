import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.low_close.last_history_value"
    MIN_BARS = 300
    MIN_DAYS = 100

    frames = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d = d.reset_index(drop=True)
            d["coin"] = coin
            d["window"] = w
            close = pd.to_numeric(d["close"], errors="coerce")
            high = pd.to_numeric(d["high"], errors="coerce")
            low = pd.to_numeric(d["low"], errors="coerce")
            # next-day return inside the window only
            d["r_next"] = close.shift(-1) / close - 1.0
            d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce")
            # raw close location toward the low: recorded value, else recomputed from prices
            rng = high - low
            recomputed = np.where(rng > 0, (high - close) / rng, np.nan)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), pd.Series(recomputed, index=d.index))
            else:
                raw = pd.Series(recomputed, index=d.index)
            d["raw"] = raw
            d["ts"] = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            d["day"] = d["ts"].dt.floor("D")
            d["in_regime"] = (d["regime_trend"].astype(str) == "choppy") & (
                d["regime_agitation"].astype(str) == "calm"
            )
            coin_rows.append(d[["coin", "window", "forecast", "raw", "r_next", "day", "in_regime"]])
        if not coin_rows:
            continue
        cd = pd.concat(coin_rows, ignore_index=True)
        # coin's mean daily return over all windows together
        mu = cd["r_next"].dropna().mean()
        cd["mu"] = mu
        cd["x"] = cd["r_next"] - mu
        frames.append(cd)

    threshold_txt = "confirm: mean g > 0 with t >= 2 and supporting check passing; reject: mean g < 0 with t <= -2"
    main_name = "mean forecast-weighted de-drifted next-day return g"
    reading = ("Situation check: active bars (forecast != 0) must have a close below the day's high (raw close "
               "location > 0) and a negative forecast, the regime being left to the regime columns; the minimum "
               "counts are taken on the main measure's cases (choppy-calm bars with non-zero forecast and a next-day "
               "return in the window), the thirds are cut by rank on all choppy-calm bars with a next-day return "
               "pooled over coins, and the t sums the deviations of one UTC day before the standard error.")

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"regime bars": 0, "distinct days": 0},
            "decided_by": "No bars in the record; the minimum of 300 regime bars on 100 days is not reached.",
            "reading": reading,
        }

    allb = pd.concat(frames, ignore_index=True)

    # ---- situation check ----
    active = allb[allb["forecast"].fillna(0) != 0]
    n_active = len(active)
    if n_active > 0:
        ok = (active["raw"] > 0) & (active["forecast"] < 0)
        agreement = float(ok.mean())
    else:
        agreement = None
    passed = True if agreement is None else bool(agreement >= 0.90)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"regime bars": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the active bars are bars with a close below the day's high held short: "
                           "the forecast does not follow the plan's short on the close's location toward the low."),
            "reading": reading,
        }

    # ---- main measure ----
    reg = allb[allb["in_regime"] & allb["r_next"].notna() & allb["forecast"].notna()].copy()
    cases = reg[reg["forecast"] != 0].copy()
    cases = cases[cases["day"].notna()]
    cases["g"] = (cases["forecast"] / 10.0) * cases["x"]
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_g = float(cases["g"].mean()) if n_cases else None
    t_g = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["g"] - mean_g
        s_day = dev.groupby(cases["day"]).sum()
        D = len(s_day)
        var_mean = (D / (D - 1.0)) * float((s_day ** 2).sum()) / (n_cases ** 2)
        if var_mean > 0:
            t_g = float(mean_g / np.sqrt(var_mean))

    # ---- supporting check ----
    sup = None
    sup_pass = None
    diff = None
    welch_t = None
    if len(reg) >= 3:
        r2 = reg.sort_values("forecast", kind="mergesort").reset_index(drop=True)
        n = len(r2)
        k = n // 3
        low_third = r2.iloc[:k]["x"].dropna()          # most negative forecasts (closes nearest the low)
        high_third = r2.iloc[n - k:]["x"].dropna()     # least negative forecasts (closes nearest the high)
        if len(low_third) >= 2 and len(high_third) >= 2:
            diff = float(low_third.mean() - high_third.mean())
            tt = stats.ttest_ind(low_third.values, high_third.values, equal_var=False)
            welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(diff < 0)
    sup = {"name": "de-drifted next-day return, most negative third minus least negative third (Welch t "
                   + ("%.3f" % welch_t if welch_t is not None else "n/a") + ")",
           "value": diff, "passed": sup_pass}

    counts = {"regime bars": n_cases, "distinct days": n_days}
    main = {"name": main_name, "value": mean_g,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_g} if t_g is not None else None),
            "threshold": threshold_txt}

    if n_cases < MIN_BARS or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("Minimum not reached: %d regime bars on %d distinct days, against at least 300 bars on 100 days."
                   % (n_cases, n_days))
    elif t_g is None:
        status = "inconclusive"
        decided = "The t of g could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_g > 0 and t_g >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "Confirm rule met: mean g above 0 with t >= 2 and the low-third minus high-third difference below 0."
    elif mean_g < 0 and t_g <= -2:
        status = "rejected"
        decided = "Reject rule met: mean g below 0 with t <= -2 (lower closes followed by relative rises)."
    elif t_g >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: t >= 2 but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the t of g lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
