import numpy as np
import pandas as pd


def _to_utc(ts):
    s = pd.Series(ts)
    if pd.api.types.is_numeric_dtype(s):
        v = s.astype(float)
        mx = np.nanmax(np.abs(v.values)) if len(v) else 0.0
        if mx > 1e17:
            unit = "ns"
        elif mx > 1e14:
            unit = "us"
        elif mx > 1e11:
            unit = "ms"
        else:
            unit = "s"
        return pd.to_datetime(v, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def _num(x):
    try:
        x = float(x)
    except Exception:
        return None
    if not np.isfinite(x):
        return None
    return x


def measure(bars):
    H = 5
    FC = "forecast"
    LHV = "debug_info.components.vol_excess.last_history_value"

    active_total = 0
    active_ok = 0
    cases = []          # (coin, date, forecast, ret5)
    coin_grid_rets = {} # coin -> list of non-overlapping 5-bar returns

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        grid = []
        for w in sorted(wins.keys(), key=lambda k: str(k)):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            ts = _to_utc(df["timestamp"]).reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            vol = pd.to_numeric(df["volume"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df[FC], errors="coerce").fillna(0.0).astype(float).values
            if LHV in df.columns:
                lhv = pd.to_numeric(df[LHV], errors="coerce").astype(float).values
            else:
                lhv = np.full(len(df), np.nan)
            regime = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            dom = ts.dt.day.values
            n = len(df)

            # non-overlapping grid of 5-bar returns (positions 0, 5, 10, ...)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid.append(c1 / c0 - 1.0)

            for i in range(n):
                # situation check on active bars
                if fc[i] != 0:
                    active_total += 1
                    ratio = lhv[i]
                    if not np.isfinite(ratio):
                        if i >= 84:
                            past = [vol[i - 7 * k] for k in range(1, 13)]
                            m = np.nanmean(past)
                            if np.isfinite(m) and m > 0 and np.isfinite(vol[i]):
                                ratio = vol[i] / m
                    if np.isfinite(ratio):
                        ratio_ok = ratio >= 1.0 - 1e-9
                    else:
                        ratio_ok = (regime[i] == "trending")
                    if dom[i] == 1 and ratio_ok and fc[i] > 0:
                        active_ok += 1

                # cases
                if dom[i] == 1 and fc[i] > 0 and i + H < n:
                    c0, c1 = close[i], close[i + H]
                    if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                        cases.append((coin, str(ts.iloc[i].date()), float(fc[i]), c1 / c0 - 1.0))
        coin_grid_rets[coin] = grid

    agreement = (active_ok / active_total) if active_total > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope t of excess 5-bar return on forecast, clustered by date"
    threshold = "confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2; at least 100 cases on 40 dates"
    reading = ("Cases are bars stamped day 1 (UTC) with forecast > 0 and 5 bars left in the window; the coin's mean "
               "5-bar return is taken on the non-overlapping grid of all its windows; the slope's t uses OLS with "
               "date-clustered standard errors (small-sample factor G/(G-1)*(N-1)/(N-2)); the plan's minimum counts "
               "not reached give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _num(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(active_total)},
            "decided_by": ("Fewer than 90 percent of the bars with a non-zero forecast are first-of-month bars with a "
                           "same-weekday volume ratio at or above 1 and a long forecast."),
            "reading": reading,
        }

    coin_mean = {c: (float(np.mean(g)) if len(g) > 0 else np.nan) for c, g in coin_grid_rets.items()}
    rows = []
    for coin, d, f, r in cases:
        m = coin_mean.get(coin, np.nan)
        if np.isfinite(m) and np.isfinite(r) and np.isfinite(f):
            rows.append((d, f, r - m))
    n_cases = len(rows)
    dates = sorted(set(r[0] for r in rows))
    n_dates = len(dates)

    t_val = None
    slope = None
    wmean = None
    if n_cases > 0:
        f = np.array([r[1] for r in rows], dtype=float)
        y = np.array([r[2] for r in rows], dtype=float)
        if np.sum(f) != 0:
            wmean = float(np.sum(y * f) / np.sum(f))
        if n_cases >= 3 and n_dates >= 2 and np.var(f) > 0:
            X = np.column_stack([np.ones(n_cases), f])
            XtX_inv = np.linalg.inv(X.T @ X)
            beta = XtX_inv @ (X.T @ y)
            u = y - X @ beta
            d_arr = np.array([r[0] for r in rows])
            meat = np.zeros((2, 2))
            for d in dates:
                idx = d_arr == d
                s = X[idx].T @ u[idx]
                meat += np.outer(s, s)
            G = float(n_dates)
            c = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
            V = c * (XtX_inv @ meat @ XtX_inv)
            slope = float(beta[1])
            if V[1, 1] > 0:
                t_val = float(beta[1] / np.sqrt(V[1, 1]))

    sup_pass = None if wmean is None else bool(wmean > 0)
    counts = {"cases": int(n_cases), "distinct dates": int(n_dates)}

    if n_cases < 100 or n_dates < 40:
        status = "not observable"
        decided = ("The plan's minimum of 100 cases on at least 40 distinct dates is not reached ("
                   + str(n_cases) + " cases on " + str(n_dates) + " dates).")
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the forecast-weighted mean excess return is 0 or below."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": _num(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": _num(slope) if slope is not None else None,
            "statistic": ({"name": "date-clustered OLS slope t", "value": _num(t_val)} if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "forecast-weighted mean excess 5-bar return above 0",
            "value": _num(wmean) if wmean is not None else None,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
