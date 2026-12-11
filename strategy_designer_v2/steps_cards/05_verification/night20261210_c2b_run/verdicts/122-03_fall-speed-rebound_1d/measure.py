import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "leg_speed"

    def _parse(v):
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
                    return ast.literal_eval(s)
                except Exception:
                    return None
        return None

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = _parse(v)
            if not isinstance(d, dict):
                continue
            val = None
            c = d.get(COMP)
            if isinstance(c, str):
                c = _parse(c)
            if isinstance(c, dict):
                val = c.get("last_history_value")
            elif ("%s.last_history_value" % COMP) in d:
                val = d.get("%s.last_history_value" % COMP)
            try:
                out[i] = float(val) if val is not None else np.nan
            except Exception:
                out[i] = np.nan
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- 2. cases ----------
    case_rows = []  # (coin, day, forecast, ret)
    coin_grid_returns = {}

    for coin, wins in bars.items():
        rets_all = []
        coin_cases = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            raw = _raw_values(df)
            # fallback where the component is not recorded: fall below the 90-bar closing high (window only)
            rollmax = pd.Series(close).rolling(90, min_periods=1).max().to_numpy()
            fallback_drop = rollmax - close
            raw_used = np.where(np.isnan(raw), fallback_drop, raw)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & (raw_used > 0) & (fc > 0)).sum())

            trend = df["regime_trend"].astype(str).to_numpy()
            agit = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                rets_all.append(r)
                if trend[p] == "falling" and agit[p] == "agitated" and fc[p] > 0:
                    coin_cases.append((coin, ts.iloc[p].strftime("%Y-%m-%d"), float(fc[p]), r))
        if rets_all:
            coin_grid_returns[coin] = float(np.mean(rets_all))
        case_rows.extend(coin_cases)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    main_name = "t of the slope of 5-day excess return on forecast (deviations summed per day)"
    threshold = "confirm t >= 2 with top-third mean excess > 0; reject t <= -2; at least 60 distinct days"
    reading = ("Situation = raw leg_speed value > 0 (a leg below its 90-day closing high, fallback recomputed from closes "
               "where unrecorded) with forecast > 0, regime left to the regime columns; cases = grid bars (positions 0,5,10,... "
               "per window) with regime_trend 'falling', regime_agitation 'agitated' and forecast > 0 and a full 5-bar return in "
               "the window; coin mean = mean of its grid 5-bar returns over all windows; slope t uses a day-clustered sandwich "
               "error with G/(G-1) correction; top third = cases with forecast at or above the 2/3 quantile of the cases' forecasts; "
               "the plan's 60-distinct-day minimum is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are long bars of a leg down "
                           "(raw leg_speed > 0 with forecast > 0): the config does not do what the Fidelity says."),
            "reading": reading,
        }

    # ---------- 3. criterion ----------
    if case_rows:
        cdf = pd.DataFrame(case_rows, columns=["coin", "day", "f", "r"])
        cdf["ex"] = cdf["r"] - cdf["coin"].map(coin_grid_returns)
        cdf = cdf.dropna(subset=["f", "ex"])
    else:
        cdf = pd.DataFrame(columns=["coin", "day", "f", "r", "ex"])

    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    slope = None
    t = None
    if n_cases >= 3:
        x = cdf["f"].to_numpy(dtype=float)
        y = cdf["ex"].to_numpy(dtype=float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            g = pd.Series(xc * e).groupby(cdf["day"].to_numpy()).sum().to_numpy()
            G = len(g)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(g ** 2)) / sxx ** 2
                if var > 0:
                    t = b / np.sqrt(var)
            slope = b

    top_mean = None
    if n_cases > 0:
        q = np.quantile(cdf["f"].to_numpy(dtype=float), 2.0 / 3.0)
        top = cdf.loc[cdf["f"] >= q, "ex"]
        if len(top):
            top_mean = float(top.mean())
    top_pass = None if top_mean is None else bool(top_mean > 0)

    counts = {"independent cases (distinct days)": n_days, "cases": n_cases}

    if n_days < 60:
        status = "not observable"
        decided = "Fewer than 60 independent cases (distinct days): the plan's minimum count is not reached (%d days)." % n_days
    elif t is None or not np.isfinite(t):
        status = "inconclusive"
        decided = "The slope's t cannot be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and top_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third mean excess return is above 0."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-third mean excess return is at or below 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": None if t is None else float(t),
            "statistic": None if t is None else {"name": "day-clustered slope t", "value": float(t)},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 5-day return of top-third forecast cases above 0",
            "value": top_mean,
            "passed": top_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
