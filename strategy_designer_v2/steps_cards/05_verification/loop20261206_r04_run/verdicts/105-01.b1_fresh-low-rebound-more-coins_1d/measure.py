import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.low_recency.last_history_value"
    POST = "debug_info.components.low_recency.post_pipeline_value"

    def raw_from_prices(low, i):
        # 30 minus the bars since the lowest low of the last 30 bars (current included), inside the window only
        if i < 29:
            return np.nan
        seg = low[i - 29:i + 1]
        if np.any(np.isnan(seg)):
            return np.nan
        # most recent occurrence of the minimum
        rev = seg[::-1]
        bars_since = int(np.argmin(rev))
        return float(30 - bars_since)

    # ---------- 1. Situation check ----------
    active_n = 0
    agree_n = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = (pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
                   if RAW in df.columns else np.full(len(df), np.nan))
            low = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            for i in range(len(df)):
                if not np.isfinite(fc[i]) or fc[i] == 0:
                    continue
                active_n += 1
                r = raw[i]
                if not np.isfinite(r):
                    r = raw_from_prices(low, i)
                # situation: a 30-day low exists with an age of 0..29 days (raw 1..30); side: long
                in_situation = np.isfinite(r) and 1 <= r <= 30
                if in_situation and fc[i] > 0:
                    agree_n += 1
    agreement = (agree_n / active_n) if active_n > 0 else None
    passed = (agreement is not None) and (agreement >= 0.9)

    threshold_txt = "confirm: slope t >= 2 with top third minus bottom third > 0; reject: slope t <= -2"
    main_name = "day-clustered t of slope of 5-day excess return on forecast"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(active_n)},
            "decided_by": ("Fewer than 90% of active bars are long bars where the 30-day low recency (1..30) holds"
                           if active_n > 0 else "The record has no active bar, so the config never takes the plan's long position"),
            "reading": "Situation = recorded (or price-rebuilt) BarsSinceLow raw value in 1..30 with a positive forecast; regime left to code.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    coin_rets = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            post = (pd.to_numeric(df[POST], errors="coerce").to_numpy(dtype=float)
                    if POST in df.columns else np.full(len(df), np.nan))
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                allr.append(r)
                if tr[i] == "falling" and ag[i] == "agitated" and np.isfinite(post[i]):
                    rows.append({"coin": coin, "day": ts.iloc[i].normalize(), "ret": r, "x": post[i]})
        coin_rets[coin] = float(np.mean(allr)) if allr else np.nan

    cases = pd.DataFrame(rows, columns=["coin", "day", "ret", "x"])
    if len(cases):
        cases["mu"] = cases["coin"].map(coin_rets)
        cases["y"] = cases["ret"] - cases["mu"]
        cases = cases.dropna(subset=["y", "x"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}

    reading = ("Grid = window rows 0,5,10,... with a full 5-bar forward return; coin mean = mean of all its grid 5-day returns over all windows; "
               "slope t uses a day-clustered (cases of a day summed) standard error with G/(G-1) correction; "
               "thirds by average percentile rank of the forecast (top > 2/3, bottom <= 1/3); "
               "the plan's 'below the minimum counts' is reported as not observable.")

    slope = None
    t = None
    sup_val = None
    sup_pass = None
    if n_cases >= 3 and cases["x"].nunique() > 1:
        x = cases["x"].to_numpy(dtype=float)
        y = cases["y"].to_numpy(dtype=float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        b = float(np.sum(xc * (y - y.mean())) / sxx)
        a = y.mean() - b * x.mean()
        e = y - a - b * x
        sc = pd.Series(xc * e).groupby(cases["day"].to_numpy()).sum().to_numpy()
        G = len(sc)
        if G > 1:
            var_b = (G / (G - 1)) * float(np.sum(sc ** 2)) / sxx ** 2
            if var_b > 0:
                t = b / np.sqrt(var_b)
        slope = b
        pr = cases["x"].rank(method="average", pct=True)
        top = cases.loc[pr > 2.0 / 3.0, "y"]
        bot = cases.loc[pr <= 1.0 / 3.0, "y"]
        if len(top) and len(bot):
            sup_val = float(top.mean() - bot.mean())
            sup_pass = bool(sup_val > 0)

    main = {"name": main_name,
            "value": None if slope is None else float(slope),
            "statistic": None if t is None else {"name": "day-clustered t of slope", "value": float(t)},
            "threshold": threshold_txt}
    support = {"name": "top third minus bottom third mean 5-day excess return",
               "value": sup_val, "passed": sup_pass}

    if n_cases < 100 or n_days < 40:
        status = "not observable"
        decided = f"The plan's minimum of 100 grid cases on 40 distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif t is None or not np.isfinite(t):
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top third minus the bottom third is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: rises grow as the low ages."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
