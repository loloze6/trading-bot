import numpy as np
import pandas as pd


def _to_day(ts):
    s = pd.Series(ts)
    if pd.api.types.is_numeric_dtype(s):
        v = s.astype(float)
        med = float(np.nanmedian(v.values)) if len(v) > 0 else 0.0
        if med > 1e17:
            unit = "ns"
        elif med > 1e14:
            unit = "us"
        elif med > 1e11:
            unit = "ms"
        else:
            unit = "s"
        dt = pd.to_datetime(v, unit=unit, utc=True)
    else:
        dt = pd.to_datetime(s, utc=True)
    return dt.dt.floor("D").dt.strftime("%Y-%m-%d").values


def measure(bars):
    raw_col = "debug_info.components.market_fall.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    rows = []
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        coin_rets = []
        coin_frames = []
        for w in sorted(wins.keys(), key=lambda k: (len(str(k)), str(k))):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            if raw_col in df.columns:
                raw = pd.to_numeric(df[raw_col], errors="coerce").astype(float)
            else:
                raw = pd.Series(np.nan, index=df.index)
            if "market_return" in df.columns:
                mr = pd.to_numeric(df["market_return"], errors="coerce").astype(float)
                raw = raw.where(raw.notna(), mr)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & raw.notna() & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())

            nxt = close.shift(-1) / close - 1.0
            coin_rets.append(nxt.dropna().values)
            days = _to_day(df["timestamp"])
            coin_frames.append(pd.DataFrame({
                "coin": coin,
                "window": str(w),
                "pos": np.arange(len(df)),
                "day": days,
                "forecast": fc.values,
                "ret": nxt.values,
            }))
        if len(coin_frames) == 0:
            continue
        allr = np.concatenate(coin_rets) if len(coin_rets) > 0 else np.array([])
        mean_ret = float(np.mean(allr)) if len(allr) > 0 else np.nan
        cf = pd.concat(coin_frames, ignore_index=True)
        cf["excess"] = cf["ret"] - mean_ret
        rows.append(cf)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "forecast-weighted mean excess next-day return (forecast > 0)"
    thr = "confirm: > 0 with day-clustered t >= 2 and supporting check passing; reject: < 0 with day-clustered t <= -2"
    reading = ("Every bar with forecast > 0 and a next close in the same window is a case (horizon 1, so the grid is every bar); "
               "the coin's mean daily return is over all its windows; the day-clustered t uses weighted-mean residuals summed per UTC day "
               "with a G/(G-1) correction; the thirds are floor(n/3) cases from each end of all pooled cases sorted by forecast; "
               "the 100-day minimum counts distinct UTC days among the cases and, being a minimum count, gives 'not observable'; "
               "the situation is the raw market move (last_history_value, or market_return where missing) below 0 with forecast > 0.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are market-fall bars with a long forecast, "
                           "so the config does not trade the plan's situation on its side."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    if len(rows) > 0:
        data = pd.concat(rows, ignore_index=True)
    else:
        data = pd.DataFrame(columns=["coin", "window", "pos", "day", "forecast", "ret", "excess"])
    cases = data[(data["forecast"] > 0) & data["excess"].notna()].copy()
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases > 0 else 0

    counts = {"distinct market-fall days with forecast > 0": n_days, "cases (coin-bars with forecast > 0)": n_cases}

    wm = None
    t_val = None
    if n_cases > 0:
        f = cases["forecast"].values.astype(float)
        x = cases["excess"].values.astype(float)
        sf = float(np.sum(f))
        wm = float(np.sum(f * x) / sf)
        e = f * (x - wm) / sf
        g = pd.Series(e).groupby(cases["day"].values).sum().values
        G = len(g)
        if G > 1:
            var = float(np.sum(g ** 2)) * G / (G - 1.0)
            if var > 0:
                t_val = float(wm / np.sqrt(var))

    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        srt = cases.sort_values(["coin", "window", "pos"]).reset_index(drop=True)
        order = np.argsort(srt["forecast"].values, kind="mergesort")
        k = n_cases // 3
        bottom = srt["excess"].values[order[:k]]
        top = srt["excess"].values[order[-k:]]
        sup_val = float(np.mean(top) - np.mean(bottom))
        sup_pass = bool(sup_val > 0)

    stat = {"name": "day-clustered t", "value": t_val} if t_val is not None else None
    main = {"name": main_name, "value": wm, "statistic": stat, "threshold": thr}
    support = {"name": "top third minus bottom third mean excess return, by forecast",
               "value": sup_val, "passed": sup_pass}

    if n_days < 100:
        status = "not observable"
        decided = "Fewer than the plan's minimum of 100 distinct market-fall days with forecast > 0 (%d)." % n_days
    elif wm is None or t_val is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif wm > 0 and t_val >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The weighted mean excess return is above 0 with a day-clustered t of 2 or more, and the top third beats the bottom third."
    elif wm > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "A confirming t with a failed supporting check is inconclusive."
    elif wm < 0 and t_val <= -2:
        status = "rejected"
        decided = "The weighted mean excess return is below 0 with a day-clustered t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The day-clustered t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
