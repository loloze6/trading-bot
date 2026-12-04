import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "fall_x_slide"
    H = 5
    BAND = 2.0

    def _get_raw(df):
        # Raw component value (last_history_value), NaN where not recorded
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].tolist()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    try:
                        d = json.loads(d.replace("'", '"'))
                    except Exception:
                        d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val) if val is not None else np.nan
                    except Exception:
                        pass
        return out

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _get_raw(df)
            prepared[(coin, w)] = (df, close, fc)
            prev = np.concatenate([[np.nan], close[:-1]])
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                n_active += 1
                if np.isfinite(prev[i]) and np.isfinite(close[i]):
                    down = close[i] < prev[i]
                else:
                    # first bar of a window: no previous close recorded; the component is exactly 0 off down days
                    down = np.isfinite(raw[i]) and raw[i] > 0
                raw_ok = (not np.isfinite(raw[i])) or raw[i] > 0
                if down and raw_ok and fc[i] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "slope of drift-removed 5-bar return on forecast size (day-clustered t)"
    thr = "confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2"
    reading = ("Situation bars are down closes (close below the previous close in the window; on a window's first bar, "
               "a positive raw component) with a positive raw component where recorded and a positive forecast; a bet is "
               "a forecast rise of at least 2 points from its lowest positive level since the last bet (from 0 after a flat), "
               "the first bet of each 5-bar grid cell from each window's first row is the case, forecast size is the "
               "signal bar's forecast, drift is the coin's mean non-overlapping 5-bar return over all its windows, the slope "
               "is OLS with intercept and CR1 day-clustered errors, and the plan's minimum counts give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on down days with a positive "
                           "fall-times-slide component, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. Drift per coin ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w in wins:
            if (coin, w) not in prepared:
                continue
            _, close, _ = prepared[(coin, w)]
            for p in range(0, len(close) - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. Cases ----------
    xs, ys, days = [], [], []
    for (coin, w), (df, close, fc) in prepared.items():
        ts = pd.to_datetime(df["timestamp"], utc=True)
        low = 0.0
        seen_cells = set()
        for i in range(len(fc)):
            f = fc[i]
            bet = False
            if f <= 0:
                low = 0.0
            else:
                if f - low >= BAND:
                    bet = True
                    low = f
                else:
                    low = min(low, f)
            if not bet:
                continue
            cell = i // H
            if cell in seen_cells:
                continue
            seen_cells.add(cell)
            if i + H >= len(close):
                continue
            a, b = close[i], close[i + H]
            if not (np.isfinite(a) and np.isfinite(b) and a > 0 and np.isfinite(drift.get(coin, np.nan))):
                continue
            xs.append(float(f))
            ys.append(b / a - 1.0 - drift[coin])
            days.append(ts.iloc[i].strftime("%Y-%m-%d"))

    n = len(xs)
    n_days = len(set(days))
    counts = {"cases": int(n), "distinct days": int(n_days)}
    mean_ex = float(np.mean(ys)) if n > 0 else None
    sup_pass = (mean_ex is not None and mean_ex > 0)
    support = {"name": "mean drift-removed 5-bar return of the cases", "value": mean_ex,
               "passed": bool(sup_pass) if mean_ex is not None else None}

    slope = None
    tval = None
    if n >= 3 and n_days >= 2:
        X = np.column_stack([np.ones(n), np.array(xs)])
        y = np.array(ys)
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            meat = np.zeros((2, 2))
            d_arr = np.array(days)
            groups = np.unique(d_arr)
            for g in groups:
                m = d_arr == g
                s = X[m].T @ e[m]
                meat += np.outer(s, s)
            G = len(groups)
            k = 2
            corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if n > k else 1.0
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(max(V[1, 1], 0.0)))
            slope = float(beta[1])
            tval = float(slope / se) if se > 0 else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "day-clustered t", "value": tval} if tval is not None else None),
            "threshold": thr}

    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n < 100 or n_days < 60:
        which = "fewer than 100 cases" if n < 100 else "cases on fewer than 60 distinct days"
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": support, "counts": counts,
                "decided_by": "The plan's minimum count is not reached: %s (%d cases, %d days)." % (which, n, n_days),
                "reading": reading}

    if slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the mean drift-removed return of the cases is above 0."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the mean drift-removed return is not above 0."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": support, "counts": counts,
            "decided_by": decided, "reading": reading}
