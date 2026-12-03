import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"

    def _raw_component(df):
        """Raw last_history_value of the strategy component, per bar (NaN where not recorded)."""
        n = len(df)
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(n, np.nan)
        if "debug_info.components" not in df.columns:
            return out
        col = df["debug_info.components"].tolist()
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        out[i] = np.nan
        return out

    # ---------- coin mean daily return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            r = c[1:] / c[:-1] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---------- situation check + case collection ----------
    n_active = 0
    n_agree = 0
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            prev_ret = np.full(len(c), np.nan)
            if len(c) > 1:
                prev_ret[1:] = c[1:] / c[:-1] - 1.0
            # situation: a down day (raw scaled return < 0); fallback to the price return where raw not recorded
            down = np.where(np.isfinite(raw), raw < 0,
                            np.where(np.isfinite(prev_ret), prev_ret < 0, False))
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & down & (f > 0)).sum())

            # cases: in-regime (falling, agitated) bars with forecast > 0
            nxt = np.full(len(c), np.nan)
            if len(c) > 1:
                nxt[:-1] = c[1:] / c[:-1] - 1.0
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            dkey = ts.dt.strftime("%Y-%m-%d").to_numpy()
            mu = coin_mean.get(coin, np.nan)
            sel = (rt == "falling") & (ra == "agitated") & np.isfinite(f) & (f > 0) & np.isfinite(nxt)
            for i in np.where(sel)[0]:
                if not np.isfinite(mu):
                    continue
                xs.append(float(f[i]))
                ys.append(float(nxt[i] - mu))
                days.append(dkey[i])

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else bool(agreement >= 0.90)
    situation = {"agreement": agreement, "passed": passed}

    main_name = "OLS slope of next-day excess return (vs coin mean daily return) on forecast, in-regime forecast>0 bars"
    threshold = "slope t >= 2 (with weighted mean > 0) confirms; t <= -2 rejects; at least 30 cases and 20 distinct days"
    reading = ("Situation = a down day (raw scaled_fall < 0, else close below previous close) held long, regime excluded from "
               "this check; in-regime means regime_trend=='falling' and regime_agitation=='agitated'; every in-regime bar with "
               "forecast>0 and a next close in its window is a case (1-bar horizon grid = every bar); the slope's t uses a "
               "day-clustered standard error (per-day sums of (x-mean x)*residual, no small-sample correction); the plan's "
               "'fewer than 30 cases or 20 days' is treated as a minimum count giving 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": (f"Only {agreement:.3f} of the active bars are down days held long, below 90 %: the forecast "
                           "does not follow the plan's 'long on a one-day fall' situation."),
            "reading": reading,
        }

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    d = np.array(days)
    n_cases = int(len(x))
    n_days = int(len(np.unique(d))) if n_cases else 0
    counts = {"in-regime fall-day cases": n_cases, "distinct days": n_days}

    slope = None
    t = None
    wmean = None
    if n_cases >= 2:
        xm = x - x.mean()
        sxx = float(np.sum(xm ** 2))
        if sxx > 0:
            slope = float(np.sum(xm * (y - y.mean())) / sxx)
            intercept = float(y.mean() - slope * x.mean())
            e = y - intercept - slope * x
            s = pd.Series(xm * e).groupby(d).sum().to_numpy()
            var = float(np.sum(s ** 2)) / (sxx ** 2)
            t = float(slope / np.sqrt(var)) if var > 0 else None
    if n_cases > 0 and np.sum(x) > 0:
        wmean = float(np.sum(x * y) / np.sum(x))
    sup_pass = None if wmean is None else bool(wmean > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t (day-clustered)", "value": t} if t is not None else None),
            "threshold": threshold}
    support = {"name": "forecast-weighted mean next-day excess return > 0", "value": wmean, "passed": sup_pass}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = f"Minimum counts not reached: {n_cases} cases (need 30) and {n_days} distinct days (need 20)."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast or residuals), so neither rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0, with at least 30 cases."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less with at least 30 cases: larger falls are followed by weaker next days than drift."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the forecast-weighted mean excess return is not above 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": situation,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
