import json
import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "scaled_fall_2d"
FLAT_RAW = "debug_info.components.%s.last_history_value" % COMP_ID
VOL_PERIOD = 90
PERIOD = 2


def _extract_raw(df):
    """Raw value of the component per bar (NaN where not recorded)."""
    n = len(df)
    if FLAT_RAW in df.columns:
        return pd.to_numeric(df[FLAT_RAW], errors="coerce").to_numpy(dtype=float)
    out = np.full(n, np.nan)
    if "debug_info.components" not in df.columns:
        return out
    col = df["debug_info.components"].tolist()
    for i, v in enumerate(col):
        try:
            if v is None or (isinstance(v, float) and np.isnan(v)):
                continue
            if isinstance(v, str):
                v = json.loads(v)
            if not isinstance(v, dict):
                continue
            c = v.get(COMP_ID)
            if isinstance(c, str):
                c = json.loads(c)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                if x is not None:
                    out[i] = float(x)
            else:
                x = v.get(COMP_ID + ".last_history_value")
                if x is not None:
                    out[i] = float(x)
        except Exception:
            continue
    return out


def _price_raw(close):
    """Recompute the raw value from prices inside one window (only its sign is used)."""
    s = pd.Series(close, dtype=float)
    r1 = s.pct_change()
    r2 = s / s.shift(PERIOD) - 1.0
    sd = r1.rolling(VOL_PERIOD, min_periods=VOL_PERIOD).std()
    raw = r2 / (sd * np.sqrt(PERIOD))
    # sign is what matters; where vol is unavailable, fall back to the sign of the 2-bar return
    raw = raw.where(raw.notna(), r2)
    return raw.to_numpy(dtype=float)


def _cluster_ols(y, x, groups):
    n = len(y)
    X = np.column_stack([np.ones(n), x])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ (X.T @ y)
    e = y - X @ beta
    k = X.shape[1]
    meat = np.zeros((k, k))
    uniq, inv = np.unique(groups, return_inverse=True)
    G = len(uniq)
    sums = np.zeros((G, k))
    np.add.at(sums, inv, X * e[:, None])
    meat = sums.T @ sums
    V = XtX_inv @ meat @ XtX_inv
    if G > 1 and n > k:
        V = V * (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
    t = beta[1] / se if se and np.isfinite(se) and se > 0 else np.nan
    return float(beta[1]), (float(t) if np.isfinite(t) else None), G


def measure(bars):
    reading = ("Situation = raw 2-day scaled return below 0 (recomputed from closes inside the window where the raw "
               "value is not recorded) with forecast > 0; the slope's t is OLS with standard errors clustered by UTC day "
               "(CR1), the top quintile is forecast >= the 80th percentile of the measured positive forecasts in the "
               "regime, its t is the ordinary t of the mean (the workflow default, the plan not naming one), and the "
               "plan's minimum counts are read on the regime's positive-forecast bars with a next-day return.")

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _extract_raw(df)
            praw = _price_raw(close)
            raw_use = np.where(np.isnan(raw), praw, raw)

            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & np.isfinite(raw_use) & (raw_use < 0)
            n_agree += int(agree.sum())

            nxt = np.full(len(close), np.nan)
            if len(close) > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0
            coin_rets.append(nxt[np.isfinite(nxt)])

            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            day = ts.dt.floor("D").astype("int64").to_numpy()
            tr = df["regime_trend"].astype(str).str.lower().to_numpy()
            ag = df["regime_agitation"].astype(str).str.lower().to_numpy()
            in_reg = (tr == "choppy") & (ag == "agitated")
            coin_rows.append(pd.DataFrame({"fc": fc, "nxt": nxt, "day": day, "reg": in_reg,
                                           "tsok": ts.notna().to_numpy()}))
        if coin_rows:
            allr = np.concatenate(coin_rets) if coin_rets else np.array([])
            mu = float(np.mean(allr)) if len(allr) else np.nan
            d = pd.concat(coin_rows, ignore_index=True)
            d["excess"] = d["nxt"] - mu
            d["coin"] = coin
            rows.append(d)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)
    sit = {"agreement": agreement, "passed": passed}

    main_name = "OLS slope of next-day excess return on the forecast (regime bars, forecast > 0, pooled)"
    thr = "confirm: slope > 0 with t >= 2 and top-quintile check passing; reject: slope < 0 with t <= -2"
    sup_name = "mean excess next-day return in the top quintile of positive forecasts, > 0 with t >= 1"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in the situation on the long side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars after a 2-day scaled "
                           "fall (raw value < 0), so the config does not do what the Fidelity's situation and side say."),
            "reading": reading,
        }

    # ---------- criterion ----------
    if rows:
        d = pd.concat(rows, ignore_index=True)
        m = d["reg"] & np.isfinite(d["fc"]) & (d["fc"] > 0) & np.isfinite(d["excess"]) & d["tsok"]
        s = d[m]
    else:
        s = pd.DataFrame(columns=["fc", "excess", "day"])

    n_pos = int(len(s))
    n_days = int(s["day"].nunique()) if n_pos else 0
    if n_pos:
        q80 = float(np.quantile(s["fc"].to_numpy(dtype=float), 0.8))
        top = s[s["fc"] >= q80]
    else:
        top = s
    n_top = int(len(top))

    counts = {"positive-forecast bars": n_pos, "distinct days": n_days, "top-quintile bars": n_top}

    slope, tslope = None, None
    if n_pos >= 3 and s["fc"].nunique() > 1 and n_days > 1:
        slope, tslope, _ = _cluster_ols(s["excess"].to_numpy(dtype=float),
                                        s["fc"].to_numpy(dtype=float),
                                        s["day"].to_numpy())

    sup_val, sup_t, sup_pass = None, None, None
    if n_top >= 2:
        ex = top["excess"].to_numpy(dtype=float)
        sup_val = float(np.mean(ex))
        sd = float(np.std(ex, ddof=1))
        sup_t = float(sup_val / (sd / np.sqrt(n_top))) if sd > 0 else None
        sup_pass = bool(sup_val > 0 and sup_t is not None and sup_t >= 1.0)
    elif n_top >= 1:
        sup_val = float(top["excess"].mean())
        sup_pass = False

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS t, day-clustered", "value": tslope} if tslope is not None else None),
            "threshold": thr}
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}
    if sup_t is not None:
        counts_sup_t = sup_t
    else:
        counts_sup_t = None

    if n_pos < 150 or n_days < 100 or n_top < 30:
        missing = []
        if n_pos < 150:
            missing.append("%d positive-forecast bars (< 150)" % n_pos)
        if n_days < 100:
            missing.append("%d distinct days (< 100)" % n_days)
        if n_top < 30:
            missing.append("%d top-quintile bars (< 30)" % n_top)
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": "The plan's minimum counts are not reached: " + ", ".join(missing) + ".",
                "reading": reading}

    if slope is not None and tslope is not None and slope > 0 and tslope >= 2:
        if sup_pass:
            status = "confirmed"
            dec = "The slope is positive with t >= 2 and the top-quintile mean excess return is above 0 with t >= 1 (confirm rule)."
        else:
            status = "inconclusive"
            dec = "The slope is positive with t >= 2 but the top-quintile check fails (inconclusive rule)."
    elif slope is not None and tslope is not None and slope < 0 and tslope <= -2:
        status = "rejected"
        dec = "The slope is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        dec = "The slope's |t| is below 2 (inconclusive rule)."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": dec, "reading": reading}
