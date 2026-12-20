import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    PERIOD = 10
    BREADTH_MIN = 0.2
    MIN_DAYS = 30

    def other_close_cols(df):
        cols = [c for c in df.columns if c.startswith("other_close_")]
        return sorted(cols, key=lambda c: int(c.split("_")[-1]))

    def rebuild(df):
        """Rebuild the 10-day breadth (run's coins incl. this coin) and the 10-day gap to the leaders."""
        close = pd.to_numeric(df["close"], errors="coerce").astype(float)
        oc = other_close_cols(df)
        others = df[oc].apply(pd.to_numeric, errors="coerce").astype(float) if oc else pd.DataFrame(index=df.index)
        # breadth
        allc = pd.concat([close.rename("self"), others], axis=1)
        r1 = allc / allc.shift(1) - 1.0
        up = (r1 > 0).sum(axis=1).astype(float)
        dn = (r1 < 0).sum(axis=1).astype(float)
        cnt = r1.notna().sum(axis=1).astype(float)
        net = (up - dn) / cnt.replace(0, np.nan)
        breadth = net.rolling(PERIOD, min_periods=PERIOD).mean()
        # gap
        own_mv = np.log(close / close.shift(PERIOD))
        if oc:
            oth_mv = np.log(others / others.shift(PERIOD))
            arr = oth_mv.values
            top = np.full(len(df), np.nan)
            for i in range(len(df)):
                v = arr[i][~np.isnan(arr[i])]
                if v.size == 0:
                    continue
                k = max(1, int(np.ceil(v.size / 3.0)))
                top[i] = np.mean(np.sort(v)[::-1][:k])
            gap = pd.Series(top, index=df.index) - own_mv
        else:
            gap = pd.Series(np.nan, index=df.index)
        return breadth, gap

    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    grid_rows = []  # per coin data on the 5-bar grid
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            breadth, gap_rb = rebuild(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            gcol = "debug_info.components.gap.last_history_value"
            graw = pd.to_numeric(df[gcol], errors="coerce") if gcol in df.columns else pd.Series(np.nan, index=df.index)
            gap_for_check = graw.where(graw.notna(), gap_rb)
            reg = df["regime"].astype(str) if "regime" in df.columns else pd.Series("", index=df.index)
            in_breadth = (breadth >= BREADTH_MIN - 1e-12).where(breadth.notna(), reg == "trending")
            situation = in_breadth.astype(bool) & (gap_for_check > 0)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                grid_rows.append({
                    "coin": coin,
                    "day": ts.iloc[i],
                    "ret": c1 / c0 - 1.0,
                    "fc": fc.iloc[i],
                    "regime": reg.iloc[i],
                    "breadth": breadth.iloc[i],
                    "gap": gap_rb.iloc[i],
                })

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "forecast-weighted mean 5-bar excess return (vs coin's normal 5-bar drift), in-regime grid bars with forecast > 0"
    main_thr = "confirm: > 0 with t >= 2 over >= 30 independent days; reject: < 0 with t <= -2"
    supp_name = "gap-weighted mean excess 5-bar return, in-regime gap>0 minus out-of-regime gap>0 (Welch t)"
    reading = ("Breadth is rebuilt over the coin plus its other-coin columns (up/down by daily close change, mean of 10 days), "
               "falling back to the recorded regime where 10 days of history are missing for the situation check; "
               "'top third' of the other coins is the ceil(n/3) largest 10-day log moves; the main t clusters weighted "
               "deviations by day; the supporting groups use the rebuilt breadth and gap, and the Welch t uses each group's "
               "weighted-mean standard error; fewer than 30 independent days is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation, long": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars with breadth >= 0.2 and "
                           "the coin behind the top third of the other coins over 10 days, as the Fidelity's situation states."),
            "reading": reading,
        }

    g = pd.DataFrame(grid_rows)
    if len(g) == 0:
        g = pd.DataFrame(columns=["coin", "day", "ret", "fc", "regime", "breadth", "gap"])
    drift = g.groupby("coin")["ret"].mean() if len(g) else pd.Series(dtype=float)
    g["excess"] = g["ret"] - g["coin"].map(drift) if len(g) else []

    # ---------------- main measure ----------------
    m = g[(g["regime"] == "trending") & (pd.to_numeric(g["fc"], errors="coerce") > 0)].copy() if len(g) else g
    m = m[m["excess"].notna()] if len(m) else m
    n_cases = int(len(m))
    n_days = int(m["day"].nunique()) if n_cases else 0
    main_val = None
    main_t = None
    if n_cases > 0:
        w = m["fc"].astype(float).values
        x = m["excess"].astype(float).values
        sw = w.sum()
        mean = float((w * x).sum() / sw)
        main_val = mean
        d = pd.Series(w * (x - mean)).groupby(m["day"].values).sum().values
        K = len(d)
        if K > 1:
            se = np.sqrt((d ** 2).sum() * K / (K - 1)) / sw
            main_t = float(mean / se) if se > 0 else None

    # ---------------- supporting check ----------------
    s = g[g["excess"].notna() & g["gap"].notna() & g["breadth"].notna() & (g["gap"] > 0)] if len(g) else g
    A = s[s["breadth"] >= BREADTH_MIN] if len(s) else s
    B = s[s["breadth"] < BREADTH_MIN] if len(s) else s

    def wstats(grp):
        if len(grp) == 0:
            return None, None
        w = grp["gap"].astype(float).values
        x = grp["excess"].astype(float).values
        sw = w.sum()
        mu = (w * x).sum() / sw
        n = len(x)
        if n < 2:
            return mu, None
        var = (w ** 2 * (x - mu) ** 2).sum() / sw ** 2 * n / (n - 1)
        return mu, var

    muA, vA = wstats(A)
    muB, vB = wstats(B)
    diff = None
    welch_t = None
    if muA is not None and muB is not None:
        diff = float(muA - muB)
        if vA is not None and vB is not None and (vA + vB) > 0:
            welch_t = float(diff / np.sqrt(vA + vB))
    supp_passed = None if diff is None else bool(diff > 0)

    # ---------------- decision ----------------
    counts = {"independent days with a positive forecast": n_days,
              "in-regime grid cases with forecast > 0": n_cases,
              "in-regime grid bars with gap > 0": int(len(A)),
              "out-of-regime grid bars with gap > 0": int(len(B))}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent days with a positive forecast, fewer than the plan's minimum of 30."
    elif main_val is not None and main_t is not None and main_val > 0 and main_t >= 2 and supp_passed is True:
        status = "confirmed"
        decided = "The main measure is above 0 with t >= 2 over at least 30 independent days and the supporting difference is above 0."
    elif main_val is not None and main_t is not None and main_val < 0 and main_t <= -2:
        status = "rejected"
        decided = "The main measure is below 0 with t <= -2 over at least 30 independent days."
    elif main_t is not None and main_t < 2 and welch_t is not None and welch_t <= -2:
        status = "rejected"
        decided = "The main measure has t < 2 and the supporting difference has Welch t <= -2 (laggards do better outside broad rises)."
    else:
        status = "inconclusive"
        decided = "The result meets neither the confirm nor the reject rule (any other result is inconclusive)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {"name": main_name,
                         "value": main_val,
                         "statistic": None if main_t is None else {"name": "t of the weighted mean, cases summed per day", "value": main_t},
                         "threshold": main_thr},
        "supporting_check": {"name": supp_name, "value": diff, "passed": supp_passed,
                             "welch_t": welch_t},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
