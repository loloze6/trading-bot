import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "low_close"

    def _parse_cell(v):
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

    def _lhv(df, cid):
        col = f"debug_info.components.{cid}.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                d = _parse_cell(v)
                val = np.nan
                if isinstance(d, dict) and cid in d:
                    c = d[cid]
                    if isinstance(c, dict):
                        x = c.get("last_history_value", np.nan)
                        try:
                            val = float(x)
                        except Exception:
                            val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- gather per-bar data ----------
    rows = []
    coin_rets = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            high = pd.to_numeric(df["high"], errors="coerce")
            low = pd.to_numeric(df["low"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            prev_close = close.shift(1)
            nxt = close.shift(-1) / close - 1.0
            allr.append(nxt.dropna().values)
            lc = _lhv(df, COMP)
            rng = high - low
            lc_price = (high - close) / rng.where(rng != 0)
            lc = lc.where(lc.notna(), lc_price)
            day = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            rt = df["regime_trend"].astype(str) if "regime_trend" in df.columns else pd.Series("unknown", index=df.index)
            ra = df["regime_agitation"].astype(str) if "regime_agitation" in df.columns else pd.Series("unknown", index=df.index)
            rows.append(pd.DataFrame({
                "coin": coin, "window": w, "day": day, "close": close,
                "prev_close": prev_close, "fc": fc, "nxt": nxt, "lc": lc,
                "in_regime": (rt == "falling") & (ra == "agitated"),
            }))
        if allr:
            r = np.concatenate(allr)
            coin_rets[coin] = float(np.mean(r)) if len(r) else np.nan

    if not rows:
        return {"status": "not observable",
                "situation_check": {"agreement": None, "passed": False},
                "main_measure": None, "supporting_check": None,
                "counts": {"in-regime down-day cases": 0, "bottom-quarter cases": 0},
                "decided_by": "No bars in the record.", "reading": "none"}

    D = pd.concat(rows, ignore_index=True)

    # ---------- situation check ----------
    active = D[D["fc"] != 0]
    act_known = active[active["prev_close"].notna() & active["close"].notna()]
    n_act = len(act_known)
    if n_act > 0:
        ok = (act_known["close"] < act_known["prev_close"]) & (act_known["fc"] > 0)
        agreement = float(ok.mean())
    else:
        agreement = None
    passed = agreement is not None and agreement >= 0.90

    reading = ("Situation check: a bar agrees when close < the prior close in the same window and forecast > 0 "
               "(active bars on a window's first row, with no prior close, are left out); main measure on all "
               "forecast > 0 bars with a next close in the window, low_close from last_history_value (recomputed "
               "from prices where missing), slope t from OLS with day-clustered (CR1) errors; the minimum counts "
               "count those cases whose record regime is falling and agitated (and, for the bottom quarter, "
               "low_close >= 0.75); the bottom-quarter t is the ordinary t of the mean (the workflow's default).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None, "supporting_check": None, "counts": {},
            "decided_by": ("Fewer than 90% of the active bars are long down days (close below prior close): "
                           "the config's forecast does not follow the plan's situation and long side."
                           if agreement is not None else "No active bars to check against the plan's situation."),
            "reading": reading,
        }

    # ---------- main measure ----------
    C = D[(D["fc"] > 0) & D["nxt"].notna() & D["lc"].notna()].copy()
    C["drift"] = C["coin"].map(coin_rets)
    C = C[C["drift"].notna()]
    C["ex"] = C["nxt"] - C["drift"]

    n_regime = int(C["in_regime"].sum())
    n_bq_regime = int((C["in_regime"] & (C["lc"] >= 0.75)).sum())
    bq = C[C["lc"] >= 0.75]

    slope = None
    slope_t = None
    n = len(C)
    G = C["day"].nunique()
    if n >= 3 and G >= 2 and C["lc"].var() > 0:
        X = np.column_stack([np.ones(n), C["lc"].values])
        y = C["ex"].values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in C.reset_index(drop=True).groupby("day").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        k = 2
        adj = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
        V = adj * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope_t = float(slope / se) if se and np.isfinite(se) and se > 0 else None

    bq_mean = float(bq["ex"].mean()) if len(bq) > 0 else None
    bq_t = None
    if len(bq) >= 2:
        sd = bq["ex"].std(ddof=1)
        if sd > 0:
            bq_t = float(bq_mean / (sd / np.sqrt(len(bq))))
    sup_passed = (bq_mean > 0) if bq_mean is not None else None

    counts = {
        "in-regime down-day cases": n_regime,
        "bottom-quarter cases (in regime)": n_bq_regime,
        "forecast > 0 cases measured": int(n),
        "days of the cases": int(G),
        "bottom-quarter cases measured": int(len(bq)),
    }

    main = {
        "name": "slope of excess next-day return on close location (low_close)",
        "value": slope,
        "statistic": {"name": "slope t, clustered by day", "value": slope_t} if slope_t is not None else None,
        "threshold": "confirm if slope t >= 2 (with bottom-quarter mean > 0); reject if slope t <= -2 "
                     "or bottom-quarter mean t <= -2",
    }
    sup = {"name": "mean excess next-day return, close location >= 0.75",
           "value": bq_mean, "passed": sup_passed}

    if n_regime < 60 or n_bq_regime < 15:
        status = "not observable"
        decided = (f"Minimum count not reached: {n_regime} in-regime down-day cases (need 60) and "
                   f"{n_bq_regime} in the bottom quarter (need 15).")
    elif slope_t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope_t <= -2 or (bq_t is not None and bq_t <= -2):
        status = "rejected"
        decided = ("Reject: the slope's t is -2 or less." if slope_t <= -2
                   else "Reject: the bottom-quarter mean excess next-day return has t of -2 or less.")
    elif slope_t >= 2 and sup_passed:
        status = "confirmed"
        decided = "Confirm: the slope's t is 2 or more and the bottom-quarter mean excess return is above 0."
    elif slope_t >= 2:
        status = "inconclusive"
        decided = "Inconclusive: a confirming slope with a bottom-quarter mean at or below 0 but t above -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is between -2 and 2."

    if bq_t is not None:
        sup["t"] = bq_t

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
