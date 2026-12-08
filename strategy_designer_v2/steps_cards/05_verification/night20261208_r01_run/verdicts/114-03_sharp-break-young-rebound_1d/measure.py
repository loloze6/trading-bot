import json
import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 20
    MIN_CASES = 100
    T_CONF = 2.0
    T_REJ = -2.0

    def _comp_series(df, comp_id, field="last_history_value"):
        col = f"debug_info.components.{comp_id}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                val = np.nan
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(comp_id)
                    if isinstance(c, dict):
                        x = c.get(field)
                        try:
                            val = float(x) if x is not None else np.nan
                        except Exception:
                            val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            age = _comp_series(df, "state_age")
            dep = _comp_series(df, "fall_depth")
            # recompute the 30-day return from the window's closes where not recorded
            dep_re = close / close.shift(30) - 1.0
            dep = dep.where(dep.notna(), dep_re)
            active = fc.notna() & (fc != 0)
            # falling state: run of closes under the 200-day SMA of at least 20 (raw <= -20),
            # and a fall over the past 30 days (30-day return < 0); expected side: long
            situation = (age <= -20) & (dep < 0)
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "t of the slope of drift-adjusted 20-bar forward return on forecast (falling regime, 20-bar grid)"
    threshold_txt = "confirm: t >= +2 with top quintile above bottom; reject: t <= -2; at least 100 grid cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of a falling state "
                           "(closes under the 200-day SMA for 20+ bars) with a 30-day fall, which the Fidelity's "
                           "outcome (a rise) requires; the config's forecast goes short or trades outside it."),
            "reading": ("Situation taken as age component raw value <= -20 and a negative 30-day return "
                        "(graded depth, no threshold), expected side long from the outcome 'the coin rises'."),
        }

    # ---------- 2. criterion ----------
    # drift: each coin's mean 20-bar return on the non-overlapping grid of all its windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(close) - HORIZON, HORIZON):
                a, b = close[i], close[i + HORIZON]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            reg = df["regime_trend"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for i in range(0, len(df), HORIZON):
                if i + HORIZON >= len(df):
                    break
                if reg[i] != "falling":
                    continue
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                a, b = close[i], close[i + HORIZON]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                if not np.isfinite(drift.get(coin, np.nan)):
                    continue
                t0 = ts.iloc[i]
                if pd.isna(t0):
                    continue
                rows.append({"day": t0.normalize(), "x": float(f),
                             "y": float(b / a - 1.0 - drift[coin])})

    cases = pd.DataFrame(rows, columns=["day", "x", "y"])
    n = int(len(cases))
    n_days = int(cases["day"].nunique()) if n else 0
    counts = {"independent grid cases": n, "days": n_days}

    slope = None
    tstat = None
    if n >= 3:
        x = cases["x"].values
        y = cases["y"].values
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            beta = float(np.sum(xc * (y - y.mean())) / sxx)
            alpha = y.mean() - beta * x.mean()
            e = y - alpha - beta * x
            score = pd.Series(xc * e).groupby(cases["day"].values).sum().values
            G = len(score)
            if G > 1:
                var = (G / (G - 1.0)) * float(np.sum(score ** 2)) / sxx ** 2
                if var > 0:
                    slope = beta
                    tstat = float(beta / np.sqrt(var))
            if slope is None:
                slope = beta

    # supporting check: top vs bottom forecast quintile
    sup_val = None
    sup_pass = None
    if n >= 5:
        r = cases["x"].rank(method="first")
        q = pd.qcut(r, 5, labels=False)
        top = cases["y"][q == 4].mean()
        bot = cases["y"][q == 0].mean()
        sup_val = float(top - bot)
        sup_pass = bool(top > bot)

    if n < MIN_CASES:
        status = "not observable"
        decided = f"The plan's minimum of {MIN_CASES} independent grid cases is not reached ({n})."
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= T_CONF and sup_pass:
        status = "confirmed"
        decided = "The slope's t is +2 or more and the top forecast quintile beats the bottom one."
    elif tstat <= T_REJ:
        status = "rejected"
        decided = "The slope's t is -2 or less: younger and deeper falls are followed by weaker 20-day moves."
    elif tstat >= T_CONF:
        status = "inconclusive"
        decided = "The slope's t is +2 or more but the supporting check fails (top quintile not above bottom)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": None if tstat is None else float(tstat),
                         "statistic": None if tstat is None else {"name": "slope t, day-clustered", "value": float(tstat)},
                         "threshold": threshold_txt},
        "supporting_check": {"name": "top minus bottom forecast quintile, mean drift-adjusted 20-bar return",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Situation taken as age raw <= -20 with a negative 30-day return on the long side; the drift is each "
                    "coin's mean 20-bar return on the non-overlapping grid of all its windows; 'cases on the same day "
                    "summed' is read as a day-clustered standard error of the OLS slope (G/(G-1) correction); quintiles "
                    "are equal-count groups of the forecast ranked over all cases; a shortfall of the 100-case minimum "
                    "gives 'not observable'."),
    }
