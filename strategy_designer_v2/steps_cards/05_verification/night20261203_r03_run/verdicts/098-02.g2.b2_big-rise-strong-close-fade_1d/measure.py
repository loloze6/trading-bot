import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    BAND = 2.0
    MIN_CASE_DAYS = 30
    RISE_COL = "debug_info.components.rise.last_history_value"
    LOC_COL = "debug_info.components.near_high.last_history_value"
    EPS = 1e-9

    def recompute_rise(df):
        c = df["close"].astype(float)
        r = c / c.shift(1) - 1.0
        sd = r.rolling(20, min_periods=20).std()
        return r / sd.replace(0, np.nan)

    def recompute_loc(df):
        hi = df["high"].astype(float)
        lo = df["low"].astype(float)
        rng = (hi - lo).replace(0, np.nan)
        return (df["close"].astype(float) - lo) / rng

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            rise = pd.to_numeric(df[RISE_COL], errors="coerce") if RISE_COL in df else pd.Series(np.nan, index=df.index)
            loc = pd.to_numeric(df[LOC_COL], errors="coerce") if LOC_COL in df else pd.Series(np.nan, index=df.index)
            rise = rise.where(rise.notna(), recompute_rise(df))
            loc = loc.where(loc.notna(), recompute_loc(df))
            situ = (rise >= 1.0 - EPS) & (loc >= 0.75 - EPS)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    main_name = "mean 2-day return after signal minus coin's normal 2-day drift, short-signed"
    main_thr = "confirm: mean > 0 with t >= 2 (and check < 0); reject: mean < 0 with t <= -2"
    check_name = "mean 2-day return of case cells minus other rising calm cells"

    if agreement is not None and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"independent case-days": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars where the day's rise is at least 1 usual move (20-day std) and the close sits in the top quarter of the day's range.",
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    case_rows = []      # (date, excess_short)
    case_cell_rets = []
    other_cell_rets = []

    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 2-bar returns over all windows
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            for i in range(0, len(c) - H, H):
                if c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    grid_rets.append(c[i + H] / c[i] - 1.0)
            prepared.append(df)
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))

        for df in prepared:
            c = df["close"].astype(float).values
            n = len(c)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values

            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                m = max(-fc[i], 0.0)
                if fc[i] >= 0:
                    ref = 0.0
                    continue
                if m - ref >= BAND - 1e-12:
                    bet[i] = True
                    ref = m
                else:
                    ref = min(ref, m)

            for start in range(0, n, H):
                idx = list(range(start, min(start + H, n)))
                bet_idx = [i for i in idx if bet[i]]
                if bet_idx:
                    t0 = bet_idx[0]
                    if t0 + H < n and c[t0] > 0 and np.isfinite(c[t0 + H]):
                        ret = c[t0 + H] / c[t0] - 1.0
                        case_rows.append((ts.iloc[t0].normalize(), -(ret - drift)))
                        case_cell_rets.append(ret)
                else:
                    if start + H < n and trend[start] == "rising" and agit[start] == "calm" \
                            and c[start] > 0 and np.isfinite(c[start + H]):
                        other_cell_rets.append(c[start + H] / c[start] - 1.0)

    n_cases = len(case_rows)
    if n_cases > 0:
        cdf = pd.DataFrame(case_rows, columns=["day", "x"])
        mean = float(cdf["x"].mean())
        cdf["dev"] = cdf["x"] - mean
        S = cdf.groupby("day")["dev"].sum().values
        G = len(S)
        if G > 1:
            se = np.sqrt(G / (G - 1) * np.sum(S ** 2)) / n_cases
            t = float(mean / se) if se > 0 else None
        else:
            t = None
    else:
        mean, t, G = None, None, 0

    if case_cell_rets and other_cell_rets:
        diff = float(np.mean(case_cell_rets) - np.mean(other_cell_rets))
        chk = bool(diff < 0)
    else:
        diff, chk = None, None

    counts = {"independent case-days": int(G), "cases": int(n_cases),
              "other rising calm cells": int(len(other_cell_rets))}

    if G < MIN_CASE_DAYS:
        status = "not observable"
        decided = f"Fewer than {MIN_CASE_DAYS} independent case-days ({G}), the plan's minimum count."
    elif t is not None and mean > 0 and t >= 2 and chk is True:
        status = "confirmed"
        decided = "The short-direction excess return is above 0 with t >= 2 and the supporting difference is below 0."
    elif t is not None and mean < 0 and t <= -2:
        status = "rejected"
        decided = "The short-direction excess return is below 0 with t <= -2."
    elif t is not None and mean > 0 and t >= 2:
        status = "inconclusive"
        decided = "A confirming main measure with a failing supporting check is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None),
                            "passed": bool(passed) if agreement is not None else True},
        "main_measure": {"name": main_name,
                         "value": mean,
                         "statistic": ({"name": "t of the mean, cases clustered by day", "value": t}
                                       if t is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": check_name, "value": diff, "passed": chk},
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first short bet (forecast rise of >= 2 points on the short side) in each 2-bar grid cell, "
                    "its return taken from that bet bar's close to 2 bars later, while the other rising calm cells are "
                    "the non-case cells whose first bar is rising and calm with their return from the cell's first close; "
                    "the day-clustered t uses a G/(G-1) correction and the minimum of 30 case-days is applied as 'not observable'."),
    }
