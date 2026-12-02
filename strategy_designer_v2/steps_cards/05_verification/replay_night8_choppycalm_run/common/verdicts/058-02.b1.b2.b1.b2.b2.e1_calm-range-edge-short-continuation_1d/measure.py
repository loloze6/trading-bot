import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "range_pos"
    H = 2
    PERIOD = 20
    MIN_CASES = 300
    MIN_DAYS = 100

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _comp_values(df):
        n = len(df)
        lhv = np.full(n, np.nan)
        ppv = np.full(n, np.nan)
        flat_l = "debug_info.components.%s.last_history_value" % COMP
        flat_p = "debug_info.components.%s.post_pipeline_value" % COMP
        if flat_l in df.columns:
            lhv = pd.to_numeric(df[flat_l], errors="coerce").to_numpy(dtype=float)
        if flat_p in df.columns:
            ppv = pd.to_numeric(df[flat_p], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].to_numpy()
            for i in range(n):
                d = _parse(col[i])
                if not isinstance(d, dict):
                    continue
                c = d.get(COMP)
                if isinstance(c, str):
                    c = _parse(c)
                if not isinstance(c, dict):
                    continue
                for key, arr in (("last_history_value", lhv), ("post_pipeline_value", ppv)):
                    if np.isnan(arr[i]) and key in c:
                        try:
                            arr[i] = float(c[key])
                        except Exception:
                            pass
        return lhv, ppv

    # ---------- collect per-window data ----------
    frames = []
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            high = pd.to_numeric(df["high"], errors="coerce")
            low = pd.to_numeric(df["low"], errors="coerce")
            hh = high.rolling(PERIOD, min_periods=PERIOD).max().to_numpy(dtype=float)
            ll = low.rolling(PERIOD, min_periods=PERIOD).min().to_numpy(dtype=float)
            rng = hh - ll
            with np.errstate(invalid="ignore", divide="ignore"):
                ppos = np.where(rng > 0, (close - ll) / rng, np.nan)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            alloc = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").to_numpy(dtype=float)
            lhv, ppv = _comp_values(df)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            day = ts.dt.floor("D").to_numpy()
            n = len(df)
            r1 = np.full(n, np.nan)
            r1[:-1] = close[1:] / close[:-1] - 1.0
            rH = np.full(n, np.nan)
            if n > H:
                rH[:-H] = close[H:] / close[:-H] - 1.0
            grid = (np.arange(n) % H) == 0
            agit = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else np.array(["unknown"] * n)
            frames.append(dict(coin=coin, win=win, ppos=ppos, fc=fc, alloc=alloc, lhv=lhv, ppv=ppv,
                               day=day, r1=r1, rH=rH, grid=grid, agit=agit))

    # ---------- situation check ----------
    all_p = np.concatenate([f["ppos"] for f in frames]) if frames else np.array([])
    all_l = np.concatenate([f["lhv"] for f in frames]) if frames else np.array([])
    ok = np.isfinite(all_p) & np.isfinite(all_l)
    raw_mid = None
    if ok.sum() >= 10 and np.std(all_p[ok]) > 0:
        b, a = np.polyfit(all_p[ok], all_l[ok], 1)
        raw_mid = a + 0.5 * b

    active = 0
    matched = 0
    for f in frames:
        exp = np.full(len(f["fc"]), np.nan)
        has_p = np.isfinite(f["ppos"])
        exp[has_p] = np.sign(f["ppos"][has_p] - 0.5)
        if raw_mid is not None:
            use_raw = (~has_p) & np.isfinite(f["lhv"])
            exp[use_raw] = np.sign(f["lhv"][use_raw] - raw_mid)
        act = f["fc"] != 0
        active += int(act.sum())
        m = act & np.isfinite(exp) & (exp != 0) & (exp == np.sign(f["fc"]))
        matched += int(m.sum())

    if active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "t of the slope of 2-bar excess return on range_pos forecast",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 confirms (with timing gain > 0); t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"grid cases": 0, "distinct days": 0},
            "decided_by": "No bar has a non-zero forecast, so fewer than 300 grid cases on fewer than 100 days.",
            "reading": "none",
        }

    agreement = matched / active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {},
            "decided_by": ("Fewer than 90 % of active bars are long above the middle of the 20-day high-low range "
                           "and short below it, as the Fidelity's outcome requires (agreement %.3f)." % agreement),
            "reading": ("The situation side is the sign of the close's position in its 20-bar high-low range (current bar "
                        "included) minus one half, from prices, or from last_history_value against its mid-range level "
                        "where the 20 bars are not in the window; the calm regime is left to the regime columns."),
        }

    # ---------- main measure ----------
    coin_rH = {}
    coin_r1 = {}
    for f in frames:
        g = f["grid"] & np.isfinite(f["rH"])
        coin_rH.setdefault(f["coin"], []).append(f["rH"][g])
        coin_r1.setdefault(f["coin"], []).append(f["r1"][np.isfinite(f["r1"])])
    drift_H = {c: (float(np.mean(np.concatenate(v))) if sum(len(x) for x in v) else np.nan) for c, v in coin_rH.items()}
    drift_1 = {c: (float(np.mean(np.concatenate(v))) if sum(len(x) for x in v) else np.nan) for c, v in coin_r1.items()}

    ys, xs, ds = [], [], []
    for f in frames:
        sel = f["grid"] & (f["fc"] != 0) & np.isfinite(f["rH"]) & np.isfinite(f["ppv"])
        if not sel.any():
            continue
        ys.append(f["rH"][sel] - drift_H[f["coin"]])
        xs.append(f["ppv"][sel])
        ds.append(f["day"][sel])
    if ys:
        y = np.concatenate(ys)
        x = np.concatenate(xs)
        d = np.concatenate(ds)
    else:
        y = x = np.array([])
        d = np.array([], dtype="datetime64[ns]")
    fin = np.isfinite(y) & np.isfinite(x)
    y, x, d = y[fin], x[fin], d[fin]
    n_cases = int(len(y))
    n_days = int(len(np.unique(d))) if n_cases else 0

    slope = None
    t_slope = None
    if n_cases >= 3 and np.std(x) > 0:
        X = np.column_stack([np.ones(n_cases), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        days_u, inv = np.unique(d, return_inverse=True)
        G = len(days_u)
        S = np.zeros((G, 2))
        np.add.at(S, inv, X * u[:, None])
        meat = S.T @ S
        V = XtX_inv @ meat @ XtX_inv
        if G > 1 and n_cases > 2:
            V = V * (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t_slope = float(beta[1] / se) if np.isfinite(se) and se > 0 else None

    # ---------- supporting check: timing gain on calm days, before costs ----------
    rows = []
    for f in frames:
        sel = (f["agit"] == "calm") & np.isfinite(f["r1"]) & np.isfinite(f["alloc"])
        if not sel.any():
            continue
        rows.append(pd.DataFrame({
            "day": f["day"][sel],
            "gain": f["alloc"][sel] * f["r1"][sel],
            "mkt": f["alloc"][sel] * drift_1[f["coin"]],
        }))
    timing = None
    if rows:
        bd = pd.concat(rows, ignore_index=True).groupby("day")[["gain", "mkt"]].mean()
        if len(bd):
            timing = float(bd["gain"].mean() - bd["mkt"].mean())
    timing_pass = (timing is not None and timing > 0)

    counts = {"grid cases": n_cases, "distinct days": n_days}
    main = {"name": "t of the slope of 2-bar drift-adjusted forward return on range_pos post_pipeline_value",
            "value": t_slope,
            "statistic": {"name": "day-clustered OLS slope t", "value": t_slope} if t_slope is not None else None,
            "threshold": "t >= 2 (with timing gain > 0) confirms; t <= -2 rejects; between is inconclusive"}
    supp = {"name": "book mean daily return minus market-rise gain (timing gain), before costs",
            "value": timing, "passed": bool(timing_pass) if timing is not None else None}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("Minimum not reached: %d grid cases (300 needed) on %d distinct days (100 needed)."
                   % (n_cases, n_days))
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so it is not 2 or more nor -2 or less."
    elif t_slope >= 2 and timing_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the timing gain is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: closes near the top are followed by smaller 2-day moves than near the bottom."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the timing gain is 0 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    reading = ("Regression with an intercept, day-clustered sandwich errors with the G/(G-1)(N-1)/(N-K) correction, "
               "the normal drift being the coin's mean 2-bar return on all grid bars of all its windows; the timing gain "
               "uses position x next close-to-close return (before costs) on calm coin-days (the book on the days of its "
               "regime), averaged over coins per day then over days, minus position x the coin's all-window mean daily return "
               "averaged the same way; the situation side is the sign of the close's 20-bar high-low range position minus one "
               "half, from prices, or from last_history_value against its mid-range level where 20 bars are not in the window.")

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
