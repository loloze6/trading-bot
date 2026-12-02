import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "range_pos"
    H = 5
    MIN_CASES = 100

    def _parse_cell(c):
        if isinstance(c, dict):
            return c
        if isinstance(c, str):
            try:
                v = json.loads(c)
                return v if isinstance(v, dict) else None
            except Exception:
                return None
        return None

    def _component(df, cid, field):
        flat = "debug_info.components.%s.%s" % (cid, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, c in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_cell(c)
                if d is None:
                    continue
                comp = d.get(cid)
                if isinstance(comp, str):
                    comp = _parse_cell(comp)
                if isinstance(comp, dict) and field in comp:
                    try:
                        out[i] = float(comp[field])
                    except Exception:
                        pass
        return out

    def _recompute_pos(df):
        # 20-day high-low range position, current bar included, -20 at low, +20 at high
        hh = df["high"].astype(float).rolling(20, min_periods=20).max()
        ll = df["low"].astype(float).rolling(20, min_periods=20).min()
        mid = (hh + ll) / 2.0
        half = (hh - ll) / 2.0
        pos = (df["close"].astype(float) - mid) / half.replace(0, np.nan) * 20.0
        return pos.to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _component(df, COMP, "last_history_value")
            miss = np.isnan(raw)
            if miss.any():
                rec = _recompute_pos(df)
                raw = np.where(miss, rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            ok = active & np.isfinite(raw) & (np.sign(raw) == np.sign(fc)) & (raw != 0)
            n_agree += int(ok.sum())
    agreement = float(n_agree) / n_active if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "slope of 5-bar forward return minus coin's mean 5-bar return on forecast (non-overlapping grid, active bars)"
    threshold = "confirm: slope > 0 with t >= 2 on >= 100 cases and timing gain > 0; reject: slope < 0 with t <= -2 on >= 100 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars have a forecast whose sign matches the side of the close "
                           "in its 20-day high-low range (long above the middle, short below)."
                           if n_active > 0 else "No bar has a non-zero forecast, so the config never takes the plan's situation."),
            "reading": "Expected side taken as the sign of the raw range position (last_history_value of range_pos, recomputed from prices where missing); regime not part of the check.",
        }

    # ---------- 2. main measure ----------
    xs, ys, days = [], [], []
    coin_cells = {}
    for coin, wins in bars.items():
        grid_all = []
        cells = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for t in range(0, len(df), H):
                if t + H >= len(df):
                    break
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] != 0):
                    continue
                r = close[t + H] / close[t] - 1.0
                grid_all.append(r)
                if np.isfinite(fc[t]) and fc[t] != 0:
                    cells.append((fc[t], r, ts.iloc[t].floor("D")))
        if grid_all:
            mu = float(np.mean(grid_all))
            for f, r, d in cells:
                xs.append(f)
                ys.append(r - mu)
                days.append(d)

    n_cases = len(xs)
    slope = None
    tstat = None
    n_days = len(set(days))
    if n_cases >= 3:
        x = np.asarray(xs, float)
        y = np.asarray(ys, float)
        X = np.column_stack([np.ones_like(x), x])
        XtX = X.T @ X
        try:
            bread = np.linalg.inv(XtX)
            beta = bread @ X.T @ y
            e = y - X @ beta
            slope = float(beta[1])
            dser = pd.Series(range(n_cases), index=pd.Index(days))
            meat = np.zeros((2, 2))
            groups = {}
            for i, d in enumerate(days):
                groups.setdefault(d, []).append(i)
            for d, idx in groups.items():
                s = X[idx].T @ e[idx]
                meat += np.outer(s, s)
            G = len(groups)
            if G >= 2 and n_cases > 2:
                c = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
                V = c * bread @ meat @ bread
                se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
                tstat = float(slope / se) if np.isfinite(se) and se > 0 else None
        except np.linalg.LinAlgError:
            pass

    # ---------- supporting check: timing gain on the days of the regime ----------
    rows = []
    for coin, wins in bars.items():
        all_r = []
        per = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).to_numpy()
            r = close[1:] / close[:-1] - 1.0
            all_r.extend([v for v in r if np.isfinite(v)])
            alloc = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").to_numpy(dtype=float)[:-1]
            rt = df["regime_trend"].astype(str).str.lower().to_numpy()[:-1]
            ra = df["regime_agitation"].astype(str).str.lower().to_numpy()[:-1]
            d = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").to_numpy()[:-1]
            per.append((alloc, r, rt, ra, d))
        if not all_r:
            continue
        mu_d = float(np.mean(all_r))
        for alloc, r, rt, ra, d in per:
            inreg = (rt == "choppy") & (ra == "calm")
            for i in range(len(r)):
                if inreg[i] and np.isfinite(alloc[i]) and np.isfinite(r[i]):
                    rows.append((d[i], alloc[i] * r[i], alloc[i] * mu_d))
    timing = None
    if rows:
        bd = pd.DataFrame(rows, columns=["day", "gross", "market"]).groupby("day").mean()
        timing = float(bd["gross"].mean() - bd["market"].mean())
    sup_pass = (timing is not None) and (timing > 0)

    counts = {"grid cases": n_cases, "days of the cases": n_days, "active bars": n_active}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 100 grid cases with a non-zero forecast: the plan's minimum count is not reached."
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed on the grid cases, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 on at least 100 cases and the timing gain is above 0."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 on at least 100 cases: edges revert, against the idea."
    elif slope > 0 and tstat >= 2 and not sup_pass:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the supporting check (timing gain > 0) fails."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "t of the OLS slope, standard errors clustered by day", "value": tstat}
                          if tstat is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "book's timing gain (mean daily gross return minus gain from the market's own rise, choppy-calm days)",
            "value": timing,
            "passed": (bool(sup_pass) if timing is not None else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are grid bars (positions 0,5,10,... of each window) with a non-zero forecast and a 5-bar return inside the window, "
                    "the coin's mean 5-day return is the mean over all its windows' grid returns, the slope comes from OLS with an intercept "
                    "and day-clustered (CR1) standard errors, the timing gain is read on the coin-days of the choppy calm regime from the "
                    "regime columns using the position after each bar's trade times the next close-to-close return (before costs), and the "
                    "plan's 'fewer than 100 grid cases' minimum is reported as not observable."),
    }
