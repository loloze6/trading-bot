import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    LHV = "debug_info.components.market_rise.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            closes = [pd.to_numeric(d["close"], errors="coerce")]
            for k in range(1, 12):
                c = f"other_close_{k}"
                if c in d.columns:
                    closes.append(pd.to_numeric(d[c], errors="coerce"))
            moves = []
            for c in closes:
                c = c.where(c > 0)
                moves.append(np.log(c) - np.log(c.shift(H)))
            M = pd.concat(moves, axis=1)
            n_valid = M.notna().sum(axis=1)
            mkt_px = M.mean(axis=1, skipna=True).where(n_valid > 0)
            n_up = (M > 0).sum(axis=1)
            n_dn = (M < 0).sum(axis=1)
            breadth_ok = (n_up > n_dn).where(n_valid > 0)
            if LHV in d.columns:
                lhv = pd.to_numeric(d[LHV], errors="coerce")
                mkt = lhv.where(lhv.notna(), mkt_px)
            else:
                mkt = mkt_px
            reg_trending = d["regime"].astype(str).eq("trending") if "regime" in d.columns else pd.Series(False, index=d.index)
            for i in range(len(d)):
                f = fc.iloc[i]
                if pd.isna(f) or f == 0:
                    continue
                n_active += 1
                m = mkt.iloc[i]
                b = breadth_ok.iloc[i]
                if pd.isna(m) and pd.isna(b):
                    sit = bool(reg_trending.iloc[i])
                elif pd.isna(b):
                    # breadth not computable from the window's prices: detector's decision stands in for it
                    sit = (m > 0) and bool(reg_trending.iloc[i])
                elif pd.isna(m):
                    sit = bool(b) and bool(reg_trending.iloc[i])
                else:
                    sit = (m > 0) and bool(b)
                if sit and f > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)
    main_name = "forecast-weighted mean excess 3-day return of cases"
    thr = "confirm: > 0 with t >= 2 and supporting check passing; reject: < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars where the coins' 3-day "
                          "average log move is above 0 and more coins rose than fell.",
            "reading": "Situation computed from the market_rise raw value (or prices) and breadth from the coin's and other coins' closes; "
                       "where breadth cannot be computed in-window, the detector's 'trending' slot stands in.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f > 0:
                    cases.append((ts.iloc[i].normalize(), float(f), r))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for day, f, r in cases:
            rows.append((day, f, r - mu))

    n_cases = len(rows)
    days = pd.Series([r[0] for r in rows]) if rows else pd.Series([], dtype=object)
    n_days = int(days.nunique()) if n_cases else 0
    counts = {"cases": int(n_cases), "distinct days": n_days}
    reading = ("Cases are grid bars (positions 0,3,6,... of each window, with t+3 inside it) with forecast > 0; the coin's mean "
               "3-day return is over its grid samples in all windows; the day-grouped t is a cluster-robust t of the weighted mean "
               "(weighted deviations summed per UTC day); the plan's 'fewer is inconclusive' minimum is reported as 'not observable' per the workflow; "
               "situation breadth computed from in-window closes, with the detector's 'trending' slot where it cannot be.")

    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}
    if n_cases < 100 or n_days < 50:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The plan's minimum of 100 cases on 50 distinct days is not reached ({n_cases} cases on {n_days} days).",
            "reading": reading,
        }

    df = pd.DataFrame(rows, columns=["day", "f", "ex"])
    W = df["f"].sum()
    m = float((df["f"] * df["ex"]).sum() / W)
    df["dev"] = df["f"] * (df["ex"] - m)
    g = df.groupby("day")["dev"].sum()
    G = len(g)
    se = np.sqrt(G / (G - 1) * float((g ** 2).sum())) / W if G > 1 else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else float("nan")

    med = float(df["f"].median())
    hi = df.loc[df["f"] > med, "ex"]
    lo = df.loc[df["f"] < med, "ex"]
    if len(hi) > 0 and len(lo) > 0:
        sup_val = float(hi.mean() - lo.mean())
        sup_pass = bool(sup_val > 0)
    else:
        sup_val = None
        sup_pass = False

    if np.isfinite(t) and m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The forecast-weighted mean excess return is above 0 with t >= 2 and the supporting check passes."
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return is below 0 with t <= -2."
    elif np.isfinite(t) and m > 0 and t >= 2:
        status = "inconclusive"
        decided = "The main measure meets the confirm rule but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or the sign and t do not meet a rule)."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of the weighted mean, cases grouped by day",
                                       "value": (t if np.isfinite(t) else None)},
                         "threshold": thr},
        "supporting_check": {"name": "mean excess return above-median forecast minus below-median",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
