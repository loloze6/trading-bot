import numpy as np
import pandas as pd


def measure(bars):
    H = 15
    RAW = "debug_info.components.dist20.last_history_value"

    # ---------- 1. Situation check: close above its 20-day SMA, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            # Fallback when the component is not recorded: rebuild it from this window's closes only.
            sma = close.rolling(20, min_periods=20).mean()
            recomputed = (close / sma - 1.0) * 100.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "cluster-by-date t of the slope of excess 15-bar return on forecast (rising calm grid)"
    thr_words = "confirm if t >= 2 (with top-minus-bottom third > 0); reject if t <= -2"
    sup_name = "mean excess 15-bar return, top third by forecast minus bottom third (zeros included)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars: the config never takes the plan's long position above the 20-day SMA."
                           if n_active == 0 else
                           "Fewer than 90 % of the bars with a non-zero forecast are long bars with the close above "
                           "its 20-day SMA, the plan's situation and side."),
            "reading": "Situation = raw dist20 (last_history_value, recomputed from the window's closes if missing) > 0, side long (forecast > 0).",
        }

    # ---------- 2. Criterion ----------
    rows = []
    coin_all_returns = {}
    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            n = len(d)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                rets_all.append(r)
                if rt[t] == "rising" and ra[t] == "calm" and np.isfinite(fc[t]):
                    rows.append({"coin": coin, "date": ts.iloc[t].strftime("%Y-%m-%d"),
                                 "fc": float(fc[t]), "ret": float(r)})
        coin_all_returns[coin] = float(np.mean(rets_all)) if rets_all else np.nan

    S = pd.DataFrame(rows, columns=["coin", "date", "fc", "ret"])
    if len(S):
        S["mean"] = S["coin"].map(coin_all_returns)
        S["ex"] = S["ret"] - S["mean"]
        S = S.dropna(subset=["fc", "ex"]).reset_index(drop=True)

    pos = S[S["fc"] > 0] if len(S) else S
    n_pos = int(len(pos))
    n_pos_dates = int(pos["date"].nunique()) if n_pos else 0
    n_cases = int(len(S))
    n_dates = int(S["date"].nunique()) if n_cases else 0

    # slope t, cases on the same date summed into one piece of evidence (date-clustered SE)
    slope = None
    tval = None
    if n_cases >= 3:
        x = S["fc"].values
        y = S["ex"].values
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = float(y.mean() - b * x.mean())
            e = y - a - b * x
            sc = pd.Series(xc * e).groupby(S["date"].values).sum().values
            G = len(sc)
            if G > 1:
                var = float(np.sum(sc ** 2)) / sxx ** 2 * G / (G - 1)
                if var > 0:
                    slope = b
                    tval = b / np.sqrt(var)

    # supporting check
    diff = None
    if n_cases >= 3:
        k = n_cases // 3
        order = S.sort_values(["fc", "date", "coin"], kind="mergesort").reset_index(drop=True)
        if k > 0:
            diff = float(order["ex"].iloc[-k:].mean() - order["ex"].iloc[:k].mean())
    sup_pass = None if diff is None else bool(diff > 0)

    counts = {
        "in-regime grid cases with a forecast above 0": n_pos,
        "distinct dates of those cases": n_pos_dates,
        "in-regime grid cases (all)": n_cases,
        "distinct dates (all in-regime cases)": n_dates,
    }

    if n_pos < 100 or n_pos_dates < 30:
        status = "not observable"
        decided = ("Fewer than 100 in-regime grid cases with a forecast above 0, or fewer than 30 distinct dates: "
                   f"{n_pos} cases on {n_pos_dates} dates.")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third minus bottom-third difference is positive."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: a larger distance above the average is followed by a smaller excess rise."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check (top minus bottom third > 0) fails."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": None if slope is None else float(slope),
            "statistic": None if tval is None else {"name": "slope t, date-clustered", "value": float(tval)},
            "threshold": thr_words,
        },
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Grid = rows 0,15,30,... of each window with a full 15-bar forward return; the coin's mean is the "
                    "mean of all its grid 15-bar returns over all windows; same-date cases are combined by summing "
                    "their score contributions per date (date-clustered sandwich SE with G/(G-1)); thirds are the "
                    "floor(n/3) lowest and highest cases by forecast, ties broken by date then coin; the plan's "
                    "'fewer than 100 cases / 30 dates' rule is treated as the minimum count giving 'not observable'."),
    }
