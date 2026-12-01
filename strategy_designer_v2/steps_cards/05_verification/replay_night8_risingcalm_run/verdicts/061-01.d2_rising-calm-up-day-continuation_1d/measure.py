import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "scaled_rise"
    MIN_CASES = 100

    def _parse_cell(cell):
        if cell is None:
            return None
        if isinstance(cell, float) and np.isnan(cell):
            return None
        if isinstance(cell, dict):
            return cell
        if isinstance(cell, str):
            s = cell.strip()
            if not s:
                return None
            try:
                return json.loads(s)
            except Exception:
                try:
                    return ast.literal_eval(s)
                except Exception:
                    return None
        return None

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        n = len(df)
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        elif "debug_info.components" in df.columns:
            raw = np.full(n, np.nan)
            for i, cell in enumerate(df["debug_info.components"].tolist()):
                d = _parse_cell(cell)
                if not isinstance(d, dict):
                    continue
                c = d.get(COMP)
                if isinstance(c, dict):
                    v = c.get("last_history_value")
                    try:
                        raw[i] = float(v) if v is not None else np.nan
                    except Exception:
                        pass
                else:
                    v = d.get(COMP + ".last_history_value")
                    try:
                        raw[i] = float(v) if v is not None else np.nan
                    except Exception:
                        pass
        else:
            raw = np.full(n, np.nan)
        # Where the component is not recorded, recompute its sign from prices:
        # the 1-day return over a positive std has the sign of the 1-day return.
        close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        ret1 = np.full(n, np.nan)
        if n > 1:
            ret1[1:] = close[1:] / close[:-1] - 1.0
        miss = np.isnan(raw)
        raw = raw.copy()
        raw[miss] = ret1[miss]
        return raw

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            situ_long = np.isfinite(raw) & (raw > 0)
            n_agree += int((active & situ_long & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "OLS slope of excess 5-bar forward return on forecast (grid bars with forecast > 0, pooled)"
    threshold = "slope > 0 with day-clustered t >= 2 (confirm, with supporting check); slope < 0 with t <= -2 (reject); at least 100 grid cases"
    reading = ("Situation = raw scaled_rise > 0 on the long side (sign recomputed from the 1-day return where not recorded); "
               "coin mean = mean 5-bar return over all grid bars of all its windows; t is an OLS cluster-robust t by UTC day "
               "(CR1 correction); halves = cases sorted by forecast (ties by coin, time), lower and upper floor(n/2), middle case dropped when n is odd; "
               "no extra regime filter is applied beyond forecast > 0; the plan's '<100 cases' rule is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "grid cases with a positive forecast": None},
            "decided_by": ("Only %.1f%% of the active bars (forecast != 0) are long bars on an up day (scaled rise > 0); "
                           "the plan's situation requires at least 90%%." % (100 * agreement)) if n_active > 0 else
                          "The forecast is never active, so the config does not trade the plan's situation.",
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_all = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_all.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_rows.append((str(coin), ts.iloc[i], float(fc[i]), r))
        if not grid_all:
            continue
        mu = float(np.mean(grid_all))
        for (c, t, f, r) in coin_rows:
            rows.append({"coin": c, "ts": t, "day": t.floor("D"), "f": f, "ex": r - mu})

    n_cases = len(rows)
    if n_cases == 0:
        n_days = 0
    else:
        cases = pd.DataFrame(rows)
        n_days = int(cases["day"].nunique())

    counts = {"grid cases with a positive forecast": int(n_cases), "days of the cases": int(n_days),
              "active bars": int(n_active)}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 100 grid cases with a positive forecast (%d), the plan's minimum." % n_cases,
            "reading": reading,
        }

    cases = cases.sort_values(["f", "coin", "ts"], kind="mergesort").reset_index(drop=True)
    f = cases["f"].to_numpy(dtype=float)
    y = cases["ex"].to_numpy(dtype=float)
    X = np.column_stack([np.ones(n_cases), f])
    XtX = X.T @ X
    slope = None
    t_stat = None
    try:
        bread = np.linalg.inv(XtX)
        beta = bread @ (X.T @ y)
        u = y - X @ beta
        groups = cases["day"].to_numpy()
        _, gidx = np.unique(groups, return_inverse=True)
        G = int(gidx.max()) + 1
        meat = np.zeros((2, 2))
        for g in range(G):
            m = gidx == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0)) if G > 1 else np.nan
        V = corr * (bread @ meat @ bread)
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
        t_stat = float(slope / se) if np.isfinite(se) and se > 0 else None
    except np.linalg.LinAlgError:
        slope = None
        t_stat = None

    half = n_cases // 2
    lower = y[:half]
    upper = y[n_cases - half:]
    if half > 0:
        diff = float(np.mean(upper) - np.mean(lower))
        sup_pass = bool(diff > 0)
    else:
        diff = None
        sup_pass = None

    if slope is None or t_stat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no variation in the forecast or one day only), so neither rule is met."
    elif slope > 0 and t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the upper-minus-lower half excess return is above 0 (confirm rule)."
    elif slope < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    elif slope > 0 and t_stat >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the supporting check fails (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope has |t| < 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, clustered by day", "value": t_stat} if t_stat is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 5-bar return, upper half of forecasts minus lower half",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
