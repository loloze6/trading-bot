import numpy as np
import pandas as pd


def measure(bars):
    MKT = "debug_info.components.market_fall.last_history_value"
    GAP = "debug_info.components.behind_group.last_history_value"

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    def _day_key(ts):
        try:
            if pd.api.types.is_numeric_dtype(ts):
                v = _num(ts)
                unit = "ms" if np.nanmax(np.abs(v.values)) > 1e11 else "s"
                d = pd.to_datetime(v, unit=unit, utc=True)
            else:
                d = pd.to_datetime(ts, utc=True)
            return d.dt.floor("D").astype(str)
        except Exception:
            return ts.astype(str)

    # ---------- pass 1: coin mean daily return over all its windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = _num(df["close"]).reset_index(drop=True)
            r = c.shift(-1) / c - 1.0
            rets.append(r.dropna())
        if rets:
            allr = pd.concat(rets)
            allr = allr[np.isfinite(allr)]
            coin_mean[coin] = float(allr.mean()) if len(allr) else np.nan
        else:
            coin_mean[coin] = np.nan

    # ---------- pass 2: situation check and cases ----------
    n_active = 0
    n_agree = 0
    cases = []  # (day, forecast, position, excess)
    for coin, wins in bars.items():
        cm = coin_mean.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = _num(df["forecast"]).fillna(0.0)
            close = _num(df["close"])
            # price-based fallback for the situation
            lr_coin = np.log(close / close.shift(1))
            other_cols = [c for c in df.columns if c.startswith("other_close_")]
            if other_cols:
                oth = pd.concat(
                    [np.log(_num(df[c]) / _num(df[c]).shift(1)) for c in other_cols], axis=1
                )
                oth = oth.replace([np.inf, -np.inf], np.nan)
                oth_mean = oth.mean(axis=1, skipna=True)
            else:
                oth_mean = pd.Series(np.nan, index=df.index)
            sit_price = (oth_mean < 0) & (lr_coin < oth_mean)

            m = _num(df[MKT]) if MKT in df.columns else pd.Series(np.nan, index=df.index)
            g = _num(df[GAP]) if GAP in df.columns else pd.Series(np.nan, index=df.index)
            have = m.notna() & g.notna()
            # others' average = (12*mkt - coin)/11 with coin = mkt + gap  ->  mkt - gap/11
            others_avg = m - g / 11.0
            sit_comp = (others_avg < 0) & (g < 0)
            situation = np.where(have, sit_comp, sit_price.fillna(False))
            situation = pd.Series(situation, index=df.index).astype(bool)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            # cases for the criterion
            pos = _num(df["postRebalance_current_allocation"])
            nxt = close.shift(-1) / close - 1.0
            days = _day_key(df["timestamp"])
            sel = (fc > 0) & nxt.notna() & np.isfinite(nxt) & pos.notna()
            if not np.isfinite(cm):
                continue
            for i in np.where(sel.values)[0]:
                ex = float(nxt.iloc[i]) - cm
                cases.append((days.iloc[i], float(fc.iloc[i]), float(pos.iloc[i]), ex))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9) if n_active > 0 else True

    main_name = "position x (next-day return - coin mean daily return), summed per day, on forecast > 0 bars"
    thr = "confirm t >= 2 over >= 100 days with supporting check > 0; reject t <= -2 over >= 100 days"
    reading = ("Position is postRebalance_current_allocation; the coin's mean daily return is the mean of all its "
               "within-window 1-day close-to-close returns; days are UTC calendar days of the bar timestamp; the top "
               "and bottom halves are the upper and lower floor(n/2) pooled cases sorted by forecast (middle case "
               "dropped when n is odd); the situation is read from the raw components (others' average = mkt - gap/11 "
               "< 0 and gap < 0), from prices where they are missing.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the other coins' "
                           "average one-day move is below 0 and the coin is below the market."),
            "reading": reading,
        }

    if cases:
        cdf = pd.DataFrame(cases, columns=["day", "fc", "pos", "ex"])
        cdf["gain"] = cdf["pos"] * cdf["ex"]
        daily = cdf.groupby("day")["gain"].sum()
        n_days = int(len(daily))
        mean_val = float(daily.mean())
        sd = float(daily.std(ddof=1)) if n_days > 1 else np.nan
        t = float(mean_val / (sd / np.sqrt(n_days))) if (n_days > 1 and sd > 0) else None
        srt = cdf.sort_values("fc", kind="mergesort").reset_index(drop=True)
        h = len(srt) // 2
        if h >= 1:
            support = float(srt["ex"].iloc[-h:].mean() - srt["ex"].iloc[:h].mean())
        else:
            support = None
        n_cases = int(len(cdf))
    else:
        n_days, mean_val, t, support, n_cases = 0, None, None, None, 0

    sup_pass = (support > 0) if support is not None else None
    sit = {"agreement": agreement, "passed": True}
    mm = {"name": main_name, "value": mean_val,
          "statistic": ({"name": "t of the mean over days", "value": t} if t is not None else None),
          "threshold": thr}
    sc = {"name": "mean next-day excess return, top half of forecast minus bottom half",
          "value": support, "passed": sup_pass}
    counts = {"days": n_days, "cases": n_cases}

    if n_days < 100:
        status = "not observable"
        decided = f"Fewer than 100 distinct days with a position ({n_days})."
    elif t is None:
        status = "inconclusive"
        decided = "The t over days could not be computed (zero dispersion)."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main measure has t >= 2 over at least 100 days and the supporting check is above 0."
    elif t >= 2:
        status = "inconclusive"
        decided = "A confirming t whose supporting check is 0 or below is inconclusive."
    elif t <= -2:
        status = "rejected"
        decided = "The main measure has t <= -2 over at least 100 days."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": mm,
        "supporting_check": sc,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
