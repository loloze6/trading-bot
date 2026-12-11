import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    COMP = "slip"

    def _parse_cell(v):
        if v is None:
            return None
        if isinstance(v, float) and np.isnan(v):
            return None
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            s = v.strip()
            if not s:
                return None
            try:
                return json.loads(s)
            except Exception:
                try:
                    import ast
                    return ast.literal_eval(s)
                except Exception:
                    return None
        return None

    def _comp_series(df, field):
        flat = "debug_info.components.%s.%s" % (COMP, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].tolist()
            for i, v in enumerate(col):
                d = _parse_cell(v)
                if not isinstance(d, dict):
                    continue
                val = None
                c = d.get(COMP)
                if isinstance(c, dict):
                    val = c.get(field)
                elif ("%s.%s" % (COMP, field)) in d:
                    val = d.get("%s.%s" % (COMP, field))
                try:
                    if val is not None:
                        out[i] = float(val)
                except Exception:
                    pass
        return pd.Series(out)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- data for criterion ----------
    drift = {}
    cases = []  # (coin, day, forecast_pp, ret)

    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = df0.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _comp_series(df, "last_history_value").to_numpy(dtype=float)
            pp = _comp_series(df, "post_pipeline_value").to_numpy(dtype=float)

            # situation: close below its 20-day highest close (raw slip < 0); fallback from prices
            rollmax = pd.Series(close).rolling(H, min_periods=1).max().to_numpy()
            price_slip = (close - rollmax) / rollmax
            slip = np.where(np.isfinite(raw), raw, price_slip)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (slip < -1e-12) & (fc < 0)).sum())

            # grid
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if rt[i] == "rising" and ra[i] == "calm":
                    day = ts.iloc[i]
                    day = day.floor("D") if pd.notna(day) else None
                    coin_rows.append((coin, str(day), pp[i], r))
        if coin_grid_rets:
            drift[coin] = float(np.mean(coin_grid_rets))
        for (cn, day, f, r) in coin_rows:
            cases.append((cn, day, f, r - drift.get(cn, np.nan)))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)
    situation = {"agreement": agreement, "passed": passed}

    main_name = "OLS slope of 20-day excess return on post_pipeline forecast, rising calm, 20-bar grid, day-clustered"
    thr = "confirm: slope > 0 with t >= 2 and supporting check > 0; reject: slope < 0 with t <= -2; else inconclusive; fewer than 30 grid cases: not observable"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Only %.1f%% of the bars with a non-zero forecast are bars where the close is below its 20-day highest close with a short forecast, under the 90%% the plan's situation requires." % (100.0 * agreement),
            "reading": "Situation = raw slip (last_history_value, or close vs 20-bar max close when not recorded) below 0 with forecast < 0, over bars with forecast != 0; regime not part of this check.",
        }

    # ---------- 2. criterion ----------
    cdf = pd.DataFrame(cases, columns=["coin", "day", "f", "y"])
    cdf = cdf.replace([np.inf, -np.inf], np.nan).dropna(subset=["f", "y"])
    N = int(len(cdf))
    G = int(cdf["day"].nunique()) if N else 0

    reading = ("Cases are rising-calm bars (regime_trend 'rising', regime_agitation 'calm') at positions 0, 20, 40... of each window with a full 20-bar forward return; drift is the coin's mean 20-bar return on that grid over all its windows; "
               "rows with no recorded post_pipeline_value are left out; the slope's t uses day-clustered (CR1) standard errors; "
               "the supporting gain is taken as the short position's gain forecast/10 x excess return (the plan's words 'the short book's gain'), since -forecast/10 x excess would be the long side's gain.")

    counts = {"independent grid cases in the regime": N, "days": G}

    slope = None
    tval = None
    if N >= 3 and np.nanstd(cdf["f"].to_numpy()) > 0:
        x = cdf["f"].to_numpy(dtype=float)
        y = cdf["y"].to_numpy(dtype=float)
        X = np.column_stack([np.ones(N), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in cdf.groupby("day").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        K = 2
        if G > 1 and N > K:
            corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K))
        else:
            corr = 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    gain = None
    if N > 0:
        gain = float(np.mean(cdf["f"].to_numpy(dtype=float) / 10.0 * cdf["y"].to_numpy(dtype=float)))
    check_pass = None if gain is None else bool(gain > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t (day-clustered)", "value": tval} if tval is not None else None),
            "threshold": thr}
    support = {"name": "short book's mean excess gain (forecast/10 x excess 20-day return)",
               "value": gain, "passed": check_pass}

    if N < 30:
        status = "not observable"
        decided = "Fewer than 30 independent grid cases in the regime (%d), the plan's minimum." % N
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed on the cases, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        if check_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the short book's mean excess gain is above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails (inconclusive rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: deeper slips are followed by better 20-day returns (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": situation,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
