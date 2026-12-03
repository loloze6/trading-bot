import json
import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 10
    MIN_CASES = 60
    COMP = "vol_growth"
    STD_WIN = 60

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def comp_series(df, cid, field):
        flat = f"debug_info.components.{cid}.{field}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].tolist():
                d = _parse(v)
                val = np.nan
                if d is not None and cid in d:
                    c = d[cid]
                    if isinstance(c, str):
                        c = _parse(c)
                    if isinstance(c, dict) and field in c:
                        try:
                            val = float(c[field])
                        except Exception:
                            val = np.nan
                out.append(val)
            return pd.Series(out, dtype=float)
        return pd.Series(np.nan, index=range(len(df)), dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_undetermined = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            raw = comp_series(df, COMP, "last_history_value").to_numpy()
            post = comp_series(df, COMP, "post_pipeline_value").to_numpy()
            for t in range(len(df)):
                f = fc[t]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                exp_sign = None
                if t >= STD_WIN and np.isfinite(raw[t]) and np.all(np.isfinite(raw[t - STD_WIN:t])):
                    denom = np.mean(np.abs(raw[t - STD_WIN:t]))
                    if denom > 0:
                        x = float(np.clip(raw[t] * 10.0 / denom, -20, 20))
                        exp_sign = np.sign(10.0 - x)
                if exp_sign is None and np.isfinite(post[t]):
                    exp_sign = np.sign(10.0 + post[t])  # post = -x after negate
                if exp_sign is None:
                    if not np.isfinite(raw[t]) and not np.isfinite(post[t]):
                        # component not recorded on an active bar: not the plan's situation
                        continue
                    n_undetermined += 1
                    n_active -= 1
                    continue
                if exp_sign == 0 or np.sign(f) == exp_sign:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "slope of next-10-bar return minus holding on forecast (grid, rising agitated, forecast != 0)"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 60 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90 % of the active bars carry the sign the Fidelity expects (long when the "
                          "30/30-day volume ratio is below its usual size, short when above), rebuilt from the "
                          "component's raw values.",
            "reading": "Expected side per bar rebuilt from vol_growth's raw value standardised over its last 60 "
                       "values in the window (post_pipeline_value where fewer than 60 are recorded); active bars "
                       "where neither is available were left out of the share.",
        }

    # ---------- 2. criterion ----------
    # holding: coin mean 10-bar return over all windows' grids
    hold_mean = {}
    for coin in bars:
        rets = []
        for w in bars[coin]:
            c = pd.to_numeric(bars[coin][w]["close"], errors="coerce").to_numpy()
            for t in range(0, len(c) - HORIZON, HORIZON):
                if np.isfinite(c[t]) and np.isfinite(c[t + HORIZON]) and c[t] > 0:
                    rets.append(c[t + HORIZON] / c[t] - 1)
        hold_mean[coin] = float(np.mean(rets)) if rets else np.nan

    ys, xs, days = [], [], []
    for coin in sorted(bars):
        if not np.isfinite(hold_mean.get(coin, np.nan)):
            continue
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for t in range(0, len(df) - HORIZON, HORIZON):
                if tr[t] != "rising" or ag[t] != "agitated":
                    continue
                if not np.isfinite(fc[t]) or fc[t] == 0:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + HORIZON]) and c[t] > 0):
                    continue
                ys.append(c[t + HORIZON] / c[t] - 1 - hold_mean[coin])
                xs.append(float(fc[t]))
                days.append(ts.iloc[t].floor("D"))

    n = len(ys)
    n_days = len(set(days))
    counts = {"grid cases in the regime": n, "days": n_days}
    slope = None
    tval = None
    if n >= 3 and n_days >= 2:
        y = np.asarray(ys)
        X = np.column_stack([np.ones(n), np.asarray(xs)])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            resid = y - X @ beta
            day_arr = np.array([d.value for d in days])
            meat = np.zeros((2, 2))
            for d in np.unique(day_arr):
                m = day_arr == d
                s = X[m].T @ resid[m]
                meat += np.outer(s, s)
            G = len(np.unique(day_arr))
            corr = (G / (G - 1)) * ((n - 1) / (n - 2)) if n > 2 else 1.0
            V = corr * XtX_inv @ meat @ XtX_inv
            se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} grid cases in the rising agitated regime with a non-zero forecast, under the plan's minimum of 60."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 on at least 60 cases (confirm rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 on at least 60 cases (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t, standard errors clustered by day", "value": tval} if tval is not None else None,
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": "OLS with an intercept of (next-10-bar return minus the coin's mean 10-bar grid return over all "
                   "its windows) on the forecast, at grid positions 0, 10, 20, ... with a full 10 bars ahead in the "
                   "window, the slope's t from day-clustered (CR1) standard errors as 'cases of one day together'.",
    }
