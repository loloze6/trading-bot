import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.range_multiple.last_history_value"

    # ---------- 1. Situation check ----------
    # The Fidelity's situation is the day's range over its 20-day mean range, minus 1
    # (a value on every bar where it can be computed). The expected side is long.
    # The regime is not part of this check.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            rng = (pd.to_numeric(d["high"], errors="coerce")
                   - pd.to_numeric(d["low"], errors="coerce"))
            mean20 = rng.rolling(20, min_periods=20).mean()
            recomputed = rng / mean20.replace(0, np.nan) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                situation_val = raw.where(raw.notna(), recomputed)
            else:
                situation_val = recomputed
            situation = np.isfinite(situation_val.to_numpy(dtype=float))
            active = (fc.notna() & (fc != 0)).to_numpy()
            long_side = (fc > 0).to_numpy()
            n_active += int(active.sum())
            n_agree += int((active & situation & long_side).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = ("OLS slope of the 5-bar forward excess return on the forecast, "
                 "choppy calm cases on the non-overlapping 5-bar grid, "
                 "standard errors clustered by date")
    threshold_txt = "confirm: slope t >= 2 with top-minus-bottom third > 0; reject: slope t <= -2"
    sup_name = "mean excess 5-bar return, top third of forecasts minus bottom third"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are bars where the "
                           "range multiple is defined with a long (positive) forecast, as the plan's "
                           "situation and long side require."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            trend = d["regime_trend"].astype(str).to_numpy()
            agit = d["regime_agitation"].astype(str).to_numpy()
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if trend[i] == "choppy" and agit[i] == "calm" and np.isfinite(fc[i]):
                    coin_cases.append((coin, ts.iloc[i].floor("D"), fc[i], r))
        if len(all_rets) == 0:
            continue
        mu = float(np.mean(all_rets))
        for (c, day, f, r) in coin_cases:
            rows.append({"coin": c, "date": day, "f": f, "ex": r - mu})

    cases = pd.DataFrame(rows, columns=["coin", "date", "f", "ex"])
    n_cases = int(len(cases))
    n_dates = int(cases["date"].nunique()) if n_cases else 0
    counts = {"grid cases across the coins in the regime": n_cases,
              "dates of the cases": n_dates}

    reading = ("Cases are bars at positions 0, 5, 10, ... of each window whose regime_trend is "
               "'choppy' and regime_agitation 'calm' with a 5-bar return inside the window; the coin's "
               "mean 5-bar return uses all its grid bars in all windows; the slope's t uses date-clustered "
               "standard errors with the G/(G-1)*(N-1)/(N-2) correction; the top and bottom thirds are the "
               "floor(n/3) highest and lowest forecasts after sorting by forecast, then date, then coin; "
               "fewer than 100 grid cases is read as the plan's minimum count, so 'not observable'.")

    slope = None
    t_val = None
    diff = None

    if n_cases >= 3:
        cs = cases.sort_values(["date", "coin"]).reset_index(drop=True)
        y = cs["ex"].to_numpy(dtype=float)
        f = cs["f"].to_numpy(dtype=float)
        X = np.column_stack([np.ones_like(f), f])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ (X.T @ y)
            e = y - X @ beta
            slope = float(beta[1])
            meat = np.zeros((2, 2))
            G = 0
            for _, idx in cs.groupby("date").indices.items():
                s = X[idx].T @ e[idx]
                meat += np.outer(s, s)
                G += 1
            N, K = len(y), 2
            if G > 1 and N > K:
                corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K))
                V = corr * (XtX_inv @ meat @ XtX_inv)
                se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
                if np.isfinite(se) and se > 0:
                    t_val = float(slope / se)

        k = n_cases // 3
        if k >= 1:
            srt = cases.sort_values(["f", "date", "coin"], kind="mergesort").reset_index(drop=True)
            bottom = srt["ex"].iloc[:k]
            top = srt["ex"].iloc[n_cases - k:]
            diff = float(top.mean() - bottom.mean())

    sup_passed = None if diff is None else bool(diff > 0)

    if n_cases < 100:
        status = "not observable"
        decided_by = (f"There are {n_cases} grid cases across the coins in the regime, fewer than the "
                      "plan's minimum of 100.")
    elif t_val is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and diff is not None and diff > 0:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the top-third minus bottom-third difference is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t_val >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the top-minus-bottom difference is not above 0."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, date-clustered standard errors", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold_txt,
        },
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
