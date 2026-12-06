import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    THRESH = -2.0
    STRETCH_COL = "debug_info.components.stretch.last_history_value"

    def to_time(s):
        if np.issubdtype(s.dtype, np.number):
            v = s.astype(float)
            unit = "ms" if np.nanmax(np.abs(v.values)) > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def recompute_stretch(close):
        sma = close.rolling(20, min_periods=20).mean()
        vol = close.pct_change().rolling(20, min_periods=20).std()
        return (close / sma - 1.0) / vol

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            close = pd.to_numeric(df["close"], errors="coerce")
            if STRETCH_COL in df.columns:
                st = pd.to_numeric(df[STRETCH_COL], errors="coerce")
            else:
                st = pd.Series(np.nan, index=df.index)
            st = st.where(st.notna(), recompute_stretch(close))
            active = f != 0
            n_active += int(active.sum())
            agree = active & (st <= THRESH) & (f < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean signed unusual 10-bar move of short cases (return minus normal 10-bar drift, signed short)"
    thr_words = "confirm: mean > 0 with t >= 2 and deep-minus-shallow > 0; reject: mean < 0 with t <= -2; at least 30 independent cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("no active bars in the record" if n_active == 0 else
                           f"only {agreement:.1%} of active bars are short bars with the 20-day SMA stretch at most -2 usual moves, below the 90% required"),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    # normal 10-bar drift per coin over all windows (non-overlapping grid)
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, signed unusual move, |forecast|)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            days = to_time(df["timestamp"]).dt.floor("D").values
            n = len(df)
            # bets (holding-period definition)
            side, ref = 0, 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                s = int(np.sign(f[i]))
                a = abs(f[i])
                if s == 0:
                    side, ref = 0, 0.0
                    continue
                if s != side:
                    side, ref = s, 0.0
                if a - ref >= BAND:
                    bet[i] = True
                    ref = a
                else:
                    ref = min(ref, a)
            # one case per 10-bar grid cell: the first short bet in the cell
            for start in range(0, n, H):
                for i in range(start, min(start + H, n)):
                    if bet[i] and f[i] < 0:
                        if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0:
                            r = c[i + H] / c[i] - 1.0
                            cases.append((days[i], -(r - drift[coin]), abs(f[i])))
                        break

    n_cases = len(cases)
    counts = {"independent cases": int(n_cases)}
    mean_v, t_v, diff, sup_pass = None, None, None, None
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "x", "absf"])
        mean_v = float(cdf["x"].mean())
        dev = cdf["x"] - mean_v
        g = dev.groupby(cdf["day"]).sum()
        G = len(g)
        counts["days with cases"] = int(G)
        if G > 1:
            se = np.sqrt(G / (G - 1.0) * float((g ** 2).sum())) / n_cases
            t_v = float(mean_v / se) if se > 0 else None
        med = cdf["absf"].median()
        deep = cdf.loc[cdf["absf"] > med, "x"]
        shallow = cdf.loc[cdf["absf"] < med, "x"]
        if len(deep) > 0 and len(shallow) > 0:
            diff = float(deep.mean() - shallow.mean())
            sup_pass = bool(diff > 0)
        else:
            sup_pass = False

    if n_cases < 30:
        status = "not observable"
        decided = f"only {n_cases} independent cases, fewer than the plan's minimum of 30"
    elif t_v is None:
        status = "inconclusive"
        decided = "t could not be computed (fewer than two days of cases or zero spread), so neither confirm nor reject applies"
    elif mean_v > 0 and t_v >= 2 and sup_pass:
        status = "confirmed"
        decided = "the mean signed unusual move is positive with t >= 2 over at least 30 cases and deep-minus-shallow is above 0"
    elif mean_v < 0 and t_v <= -2:
        status = "rejected"
        decided = "the mean signed unusual move is negative with t <= -2 over at least 30 cases: prices rose after far-below stretches"
    elif t_v >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the deep-minus-shallow difference is not above 0"
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2"

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_v,
            "statistic": None if t_v is None else {"name": "t of the mean, cases of one day summed", "value": t_v},
            "threshold": thr_words,
        },
        "supporting_check": {"name": "deep minus shallow mean signed unusual move (|forecast| vs cases' median)",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first short bet (forecast rise of at least 2 on its side) in each 10-bar grid cell of a window, "
                    "the 30 independent cases are counted as these cases, the drift is the coin's mean non-overlapping 10-bar return "
                    "over all its windows, and cases exactly at the median |forecast| belong to neither group."),
    }
