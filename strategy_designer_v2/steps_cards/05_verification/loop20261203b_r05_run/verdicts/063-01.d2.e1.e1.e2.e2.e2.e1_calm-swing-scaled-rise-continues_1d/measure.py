import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.scaled_rise.last_history_value"
    POST = "debug_info.components.scaled_rise.post_pipeline_value"

    def to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            unit = "ms" if s.abs().max() > 1e11 else "s"
            d = pd.to_datetime(s, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True)
        return d.dt.floor("D").astype("int64").values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            close = pd.to_numeric(df["close"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values.copy()
            else:
                raw = np.full(len(df), np.nan)
            # fallback where the raw value is not recorded: sign of the 10-bar return
            # (dividing by a positive volatility does not change the sign)
            for i in range(len(df)):
                if np.isnan(raw[i]) and i >= H and close[i - H] > 0:
                    raw[i] = close[i] / close[i - H] - 1.0
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            situ = (~np.isnan(raw)) & (raw > 0)
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars after a positive "
                           "10-bar volatility-scaled return, the plan's situation and side."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            post = (pd.to_numeric(df[POST], errors="coerce").values
                    if POST in df.columns else np.full(len(df), np.nan))
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            dd = to_day(df["timestamp"])
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    break
                if not (close[i] > 0) or np.isnan(close[i + H]):
                    continue
                r = close[i + H] / close[i] - 1.0
                coin_rets.append(r)
                if tr[i] == "rising" and ag[i] == "calm" and not np.isnan(post[i]):
                    coin_cases.append((r, post[i], dd[i]))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for r, p, d in coin_cases:
            ys.append(r - mu)
            xs.append(p)
            days.append(d)

    x = np.array(xs, float)
    y = np.array(ys, float)
    days = np.array(days)
    n = len(x)
    n_pos = int((x > 0).sum())
    n_days = int(len(np.unique(days))) if n else 0

    slope = None
    t = None
    if n >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(n), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((2, 2))
        uniq = np.unique(days)
        for g in uniq:
            m = days == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        G = len(uniq)
        corr = G / (G - 1) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = float(slope / se) if se and np.isfinite(se) and se > 0 else None

    # supporting check: top third of cases by forecast (positive forecasts only) minus forecast-0 cases
    diff = None
    if n > 0:
        k = int(np.ceil(n / 3.0))
        order = np.argsort(-x, kind="mergesort")
        top_idx = [i for i in order[:k] if x[i] > 0]
        zero = x == 0
        if len(top_idx) > 0 and zero.sum() > 0:
            diff = float(np.mean(y[top_idx]) - np.mean(y[zero]))
    sup_pass = None if diff is None else bool(diff > 0)

    counts = {"cases": int(n), "cases with a forecast above 0": n_pos, "days": n_days}

    if n < 60 or n_pos < 30:
        status = "not observable"
        decided = ("Fewer than 60 cases." if n < 60 else "Fewer than 30 cases with a forecast above 0.")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast across cases)."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third minus zero-forecast difference is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger scaled rises are followed by weaker 10-day returns than the coin's drift."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting difference is at or below 0 (or not computable)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "slope of excess 10-bar return on scaled_rise post-pipeline value",
            "value": slope,
            "statistic": None if t is None else {"name": "slope t, day-clustered SE", "value": t},
            "threshold": "t >= 2 confirms (with supporting difference > 0); t <= -2 rejects",
        },
        "supporting_check": {
            "name": "mean excess return, top third of forecast minus forecast 0",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are grid bars (0, 10, 20, ... of each window) read rising and calm with a full 10-bar "
                    "forward return and a recorded post_pipeline_value, which serves as the case's forecast; "
                    "'cases of one day summed together' is a day-clustered standard error for the OLS slope "
                    "(with a G/(G-1) correction); the coin's mean 10-bar return uses all its grid bars over all "
                    "windows; the top third is the ceil(n/3) highest-forecast cases, keeping only those above 0."),
    }
