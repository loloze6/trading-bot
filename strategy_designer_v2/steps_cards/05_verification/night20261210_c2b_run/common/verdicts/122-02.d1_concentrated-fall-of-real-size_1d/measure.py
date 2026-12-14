import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "leg_burst"
    RAW_COL = "debug_info.components.%s.last_history_value" % COMP

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _raw_series(df):
        if RAW_COL in df.columns:
            return pd.to_numeric(df[RAW_COL], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse(v)
                x = np.nan
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and "last_history_value" in c:
                        x = c.get("last_history_value")
                    elif (COMP + ".last_history_value") in d:
                        x = d.get(COMP + ".last_history_value")
                try:
                    x = float(x) if x is not None else np.nan
                except Exception:
                    x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_series(df)
            hi60 = close.rolling(60, min_periods=1).max()
            price_sit = (close < hi60) & (close < close.shift(3))
            sit = np.where(raw.notna(), raw > 0, price_sit.fillna(False))
            active = (fc != 0).values
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0).values).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    main_name = "slope t of 5-bar excess return on forecast, regime bars, day-combined"
    threshold = "confirm t >= 2 with supporting check; reject t <= -2; else inconclusive; needs >= 30 positive-forecast grid cases on >= 20 days"
    reading = ("Situation = raw component value > 0 (below the 60-day high with a fall over the last 3 bars; price-rebuilt where the raw value is missing) on the long side; "
               "regime bars = regime_trend 'falling' and regime_agitation 'agitated'; the coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows; "
               "'cases on the same day combined into one' is read as an OLS slope with standard errors clustered by calendar day (deviations summed per day); "
               "minimum counts not reached give 'not observable' per the workflow.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of the plan's situation "
                           "(a fall from the 60-day closing high with a fall over the last 3 days)."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).str.lower().values
            ra = df["regime_agitation"].astype(str).str.lower().values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if rt[i] == "falling" and ra[i] == "agitated" and np.isfinite(fc[i]):
                    coin_rows.append((ts.iloc[i].floor("D"), float(fc[i]), r))
        if coin_grid_rets and coin_rows:
            m = float(np.mean(coin_grid_rets))
            for d, f, r in coin_rows:
                rows.append((d, f, r - m))

    if rows:
        S = pd.DataFrame(rows, columns=["day", "f", "ex"])
    else:
        S = pd.DataFrame(columns=["day", "f", "ex"])

    pos = S[S["f"] > 0]
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique()) if n_pos else 0
    counts = {
        "grid cases in regime": int(len(S)),
        "grid cases with forecast above 0": n_pos,
        "distinct days of cases with forecast above 0": n_pos_days,
        "distinct days in sample": int(S["day"].nunique()) if len(S) else 0,
    }

    # slope and day-clustered t
    slope, tval = None, None
    if len(S) >= 3 and S["f"].var() > 0:
        x = S["f"].values.astype(float)
        y = S["ex"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        codes, _ = pd.factorize(S["day"])
        G = int(codes.max()) + 1
        if G >= 2:
            scores = np.zeros((G, 2))
            np.add.at(scores, codes, X * e[:, None])
            meat = scores.T @ scores
            nobs, k = len(y), 2
            corr = (G / (G - 1.0)) * ((nobs - 1.0) / (nobs - k))
            V = corr * XtX_inv @ meat @ XtX_inv
            if V[1, 1] > 0:
                slope = float(beta[1])
                tval = float(beta[1] / np.sqrt(V[1, 1]))
            else:
                slope = float(beta[1])

    sup_val = float(pos["ex"].mean()) if n_pos else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    main = {"name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t, day-clustered", "value": tval} if tval is not None else None,
            "threshold": threshold}
    support = {"name": "mean excess 5-bar return of positive-forecast grid cases above 0",
               "value": sup_val, "passed": sup_pass}

    if n_pos < 30 or n_pos_days < 20:
        status = "not observable"
        decided = ("Minimum not reached: %d grid cases with forecast above 0 (need 30) on %d distinct days (need 20)."
                   % (n_pos, n_pos_days))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return of positive-forecast cases is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess of positive-forecast cases is 0 or below."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
