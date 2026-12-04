import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"
    MIN_CASES = 80

    def _raw_values(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].tolist():
                x = np.nan
                try:
                    d = v
                    if isinstance(d, str):
                        d = json.loads(d)
                    if isinstance(d, dict) and COMP in d and isinstance(d[COMP], dict):
                        lv = d[COMP].get("last_history_value")
                        if lv is not None:
                            x = float(lv)
                except Exception:
                    x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        return out

    # ---------- gather per-bar data, window by window ----------
    rows = []
    coin_all_rets = {}
    for coin, wins in bars.items():
        rets_coin = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            nxt = close.shift(-1) / close - 1.0          # next-day return, inside window
            prev = close / close.shift(1) - 1.0          # day's own return, inside window
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_values(df)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rets_coin.extend(nxt.dropna().tolist())
            tmp = pd.DataFrame({
                "coin": coin, "window": w,
                "day": ts.dt.floor("D"),
                "forecast": fc, "raw": raw, "prev_ret": prev, "next_ret": nxt,
                "trend": df["regime_trend"].astype(str) if "regime_trend" in df.columns else "unknown",
                "agit": df["regime_agitation"].astype(str) if "regime_agitation" in df.columns else "unknown",
            })
            rows.append(tmp)
        coin_all_rets[coin] = float(np.mean(rets_coin)) if len(rets_coin) else np.nan

    if not rows:
        allb = pd.DataFrame(columns=["coin", "window", "day", "forecast", "raw",
                                     "prev_ret", "next_ret", "trend", "agit"])
    else:
        allb = pd.concat(rows, ignore_index=True)

    # ---------- situation check ----------
    active = allb[allb["forecast"].notna() & (allb["forecast"] != 0)]
    n_active = int(len(active))
    if n_active > 0:
        down = np.where(active["raw"].notna(), active["raw"] < 0,
                        active["prev_ret"].notna() & (active["prev_ret"] < 0))
        ok = down & (active["forecast"].values > 0)
        agreement = float(np.sum(ok)) / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are down days "
                           "(negative 90-day-vol-scaled return) with a positive (long) forecast, "
                           "as the plan's situation and side require."),
            "reading": "A down day is read from the recorded raw scaled return (< 0), or from the close-to-close return when it is not recorded.",
        }

    # ---------- criterion ----------
    in_reg = (allb["trend"] == "choppy") & (allb["agit"] == "agitated")
    cases = allb[in_reg & (allb["forecast"] > 0) & allb["next_ret"].notna()].copy()
    cases["coin_mean"] = cases["coin"].map(coin_all_rets)
    cases = cases[cases["coin_mean"].notna()]
    cases["excess"] = cases["next_ret"] - cases["coin_mean"]
    n = int(len(cases))
    n_days = int(cases["day"].nunique()) if n else 0

    slope = None
    t = None
    mean_ex = float(cases["excess"].mean()) if n else None

    if n >= 3 and cases["forecast"].nunique() > 1:
        x = cases["forecast"].values.astype(float)
        y = cases["excess"].values.astype(float)
        X = np.column_stack([np.ones(n), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        scores = X * e[:, None]
        sdf = pd.DataFrame(scores, columns=["a", "b"])
        sdf["day"] = cases["day"].values
        g = sdf.groupby("day")[["a", "b"]].sum().values
        G = g.shape[0]
        meat = g.T @ g
        V = XtX_inv @ meat @ XtX_inv
        if G > 1 and n > 2:
            V = V * (G / (G - 1.0)) * ((n - 1.0) / (n - 2.0))
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = float(slope / se) if se and np.isfinite(se) and se > 0 else None

    sup_pass = (mean_ex is not None) and (mean_ex > 0)

    if n < MIN_CASES:
        status = "not observable"
        decided = "Fewer than the plan's minimum of 80 down-day cases in the regime (%d)." % n
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed on the cases, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the slope is positive with t >= 2 and the mean excess next-day return is above 0, with at least 80 cases."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "Reject: the slope is negative with t <= -2, with at least 80 cases."
    elif slope > 0 and t >= 2:
        status = "inconclusive"
        decided = "Inconclusive: positive slope with t >= 2 but the mean excess next-day return is at or below 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": bool(passed)},
        "main_measure": {
            "name": "slope of next-day excess return on forecast",
            "value": slope,
            "statistic": ({"name": "slope t, day-clustered (cases on the same day summed)", "value": t}
                          if t is not None else None),
            "threshold": "positive slope with t >= 2 to confirm (with mean excess > 0); negative slope with t <= -2 to reject",
        },
        "supporting_check": {
            "name": "mean next-day return in excess of holding the coin",
            "value": mean_ex,
            "passed": (bool(sup_pass) if mean_ex is not None else None),
        },
        "counts": {"cases": n, "days": n_days, "active bars": n_active},
        "decided_by": decided,
        "reading": ("Cases are bars with regime_trend 'choppy' and regime_agitation 'agitated' and forecast > 0 "
                    "that have a next close in the same window, each coin's mean daily return is over all its "
                    "next-day returns in all windows, and 'cases on the same day summed' is read as an OLS slope "
                    "with standard errors clustered by UTC day (score contributions summed per day, CR1 correction)."),
    }
