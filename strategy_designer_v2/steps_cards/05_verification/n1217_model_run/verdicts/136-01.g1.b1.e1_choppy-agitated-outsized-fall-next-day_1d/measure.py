import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"
    BAND = 2.0
    MIN_DAYS = 30

    def _parse_comp(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str) and v.strip():
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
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
                d = _parse_comp(v)
                if isinstance(d, dict) and isinstance(d.get(COMP), dict):
                    try:
                        x = d[COMP].get("last_history_value")
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        pass
        return out

    # coin mean daily return over all its windows (inside windows only)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            if len(c) > 1:
                r = c[1:] / c[:-1] - 1.0
                rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    n_active = 0
    n_agree = 0
    cases_u, cases_f, cases_day = [], [], []

    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _raw_values(df)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            days = ts.dt.strftime("%Y-%m-%d").to_numpy()
            trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array([""] * n)
            agit = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else np.array([""] * n)

            # price fall, fallback when the raw value is not recorded
            prev = np.concatenate([[np.nan], close[:-1]])
            price_fall = (close / prev - 1.0) < 0

            # situation check: a one-day fall, long side
            for i in range(n):
                if fc[i] != 0:
                    n_active += 1
                    if np.isfinite(raw[i]):
                        is_fall = raw[i] > 0
                    else:
                        is_fall = bool(price_fall[i])
                    if is_fall and fc[i] > 0:
                        n_agree += 1

            # cases: bets (rise of forecast >= band from its lowest long level since last bet)
            base = 0.0
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    base = 0.0
                    continue
                if f - base >= BAND:
                    is_bet = True
                    base = f
                else:
                    is_bet = False
                    base = min(base, f)
                if not is_bet:
                    continue
                if not (trend[i] == "choppy" and agit[i] == "agitated"):
                    continue
                if i + 1 >= n:
                    continue
                r = close[i + 1] / close[i] - 1.0
                cm = coin_mean.get(coin, np.nan)
                if not (np.isfinite(r) and np.isfinite(cm)):
                    continue
                cases_u.append(r - cm)
                cases_f.append(f)
                cases_day.append(days[i])

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    threshold_txt = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 30 distinct days"
    main_name = "mean unusual next-day move of the cases (return minus coin's mean daily return)"
    reading = ("Situation = raw scaled_fall value > 0 (price fall when unrecorded), side long, regime left out of the check; "
               "cases are forecast bets of >= 2 points from the lowest long level since the last bet on choppy-agitated bars "
               "with a next bar in the window; t uses a day-clustered standard error (case deviations summed per day) with "
               "G/(G-1) correction; fewer than 30 days is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars on a one-day fall, as the Fidelity's situation and side require.",
            "reading": reading,
        }

    u = np.array(cases_u, dtype=float)
    f = np.array(cases_f, dtype=float)
    d = np.array(cases_day, dtype=object)
    n_cases = int(len(u))
    n_days = int(len(set(d.tolist()))) if n_cases else 0

    mean_u = float(np.mean(u)) if n_cases else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        dev = u - mean_u
        sums = pd.Series(dev).groupby(pd.Series(d)).sum().to_numpy(dtype=float)
        G = len(sums)
        var = np.sum(sums ** 2) / (n_cases ** 2) * (G / (G - 1.0))
        se = np.sqrt(var)
        if se > 0:
            t_val = float(mean_u / se)

    slope = None
    if n_cases >= 2 and np.var(f) > 0:
        slope = float(np.polyfit(f, u, 1)[0])
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"distinct days with cases": n_days, "cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 distinct days with cases (%d), below the plan's minimum." % n_days
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The mean unusual move is above 0 with t >= 2 and the slope on the forecast is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming t with a slope at or below 0 (or not computable) is inconclusive."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan reads as inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed (read with the number of days)", "value": t_val},
            "threshold": threshold_txt,
        },
        "supporting_check": {"name": "least-squares slope of unusual move on forecast", "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
