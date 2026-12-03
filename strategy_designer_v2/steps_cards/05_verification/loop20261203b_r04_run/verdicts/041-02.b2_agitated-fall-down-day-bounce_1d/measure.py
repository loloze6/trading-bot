import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "fall_in_ranges"
    EPS = 1e-12

    def _parse_components(val):
        if isinstance(val, dict):
            return val
        if isinstance(val, str):
            try:
                d = json.loads(val)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_components(v)
                if d is None:
                    continue
                c = d.get(COMP)
                if isinstance(c, dict) and "last_history_value" in c:
                    try:
                        out[i] = float(c["last_history_value"])
                    except Exception:
                        pass
        return out

    def _days(ts):
        t = pd.to_datetime(ts, utc=True, errors="coerce")
        return t.dt.strftime("%Y-%m-%d").to_numpy()

    # ---------- per coin mean daily return over all its windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            r = c[1:] / c[:-1] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---------- situation check + cases ----------
    n_active = 0
    n_agree = 0
    case_f, case_y, case_day = [], [], []

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            prev = np.concatenate([[np.nan], close[:-1]])
            price_fall = (prev - close) > EPS  # inside the window only
            raw_fall = raw > EPS
            situation = np.where(np.isfinite(raw), raw_fall, price_fall)

            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            trend = df["regime_trend"].astype(str).str.strip().str.lower().to_numpy()
            agit = df["regime_agitation"].astype(str).str.strip().str.lower().to_numpy()
            in_regime = (trend == "falling") & (agit == "agitated")

            nxt = np.concatenate([close[1:], [np.nan]])
            fwd = nxt / close - 1.0
            exc = fwd - coin_mean.get(coin, np.nan)
            days = _days(df["timestamp"])

            sel = in_regime & np.isfinite(fc) & (fc > 0) & np.isfinite(exc)
            for i in np.where(sel)[0]:
                case_f.append(float(fc[i]))
                case_y.append(float(exc[i]))
                case_day.append(days[i])

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    threshold_txt = "confirm if slope t >= 2 and mean next-day excess return > 0; reject if slope t <= -2"
    main_name = "OLS slope of next-day excess return on forecast (regime bars, forecast > 0)"
    reading = ("Situation = component raw value > 0 (a down close; recomputed from closes where the raw value is not "
               "recorded) with forecast > 0; the minimum of 30 distinct days is counted on the measured cases "
               "(falling-agitated regime bars, forecast > 0, next close in the same window); the slope's t uses a "
               "day-clustered (CR1) standard error with an intercept in the regression.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are down-close days (positive fall "
                           "in ranges) with a long forecast, as the plan's situation and long side require."),
            "reading": reading,
        }

    f = np.array(case_f, dtype=float)
    y = np.array(case_y, dtype=float)
    d = np.array(case_day, dtype=object)
    n_cases = int(len(f))
    n_days = int(len(np.unique(d))) if n_cases else 0

    slope = None
    t_slope = None
    if n_cases >= 3 and np.var(f) > 0:
        X = np.column_stack([np.ones(n_cases), f])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        uniq, inv = np.unique(d, return_inverse=True)
        G = len(uniq)
        S = np.zeros((G, 2))
        np.add.at(S, inv, X * e[:, None])
        meat = S.T @ S
        K = 2
        if G > 1 and n_cases > K:
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    mean_exc = float(np.mean(y)) if n_cases else None
    sup_pass = (mean_exc > 0) if mean_exc is not None else None

    counts = {"distinct days with forecast > 0": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 distinct days with forecast > 0 in the regime across all coins and windows (%d)." % n_days
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is >= 2 and the mean next-day excess return is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is <= -2."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is >= 2 but the mean next-day excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, day-clustered", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "mean next-day excess return > 0",
            "value": mean_exc,
            "passed": (bool(sup_pass) if sup_pass is not None else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
