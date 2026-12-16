import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    CID = "slip"

    # ---------- helpers ----------
    def _to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            mx = float(np.nanmax(s.values)) if len(s) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            dt = pd.to_datetime(s, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.floor("D").dt.strftime("%Y-%m-%d").values

    def _parse_cell(c):
        if isinstance(c, dict):
            return c
        if isinstance(c, str):
            try:
                v = json.loads(c)
                return v if isinstance(v, dict) else None
            except Exception:
                return None
        return None

    def _component(df, cid, field):
        flat = "debug_info.components.%s.%s" % (cid, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").values.astype(float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, c in enumerate(df["debug_info.components"].values):
                d = _parse_cell(c)
                if d is None:
                    continue
                comp = d.get(cid)
                if isinstance(comp, dict) and field in comp:
                    try:
                        out[i] = float(comp[field])
                    except Exception:
                        pass
        return out

    def _recompute_slip(close):
        c = pd.Series(close, dtype=float)
        hi = c.rolling(20, min_periods=20).max()
        sd = c.pct_change().rolling(30, min_periods=30).std(ddof=1)
        val = (c - hi) / hi / sd
        return val.values

    # ---------- 1. situation check + drift ----------
    n_active = 0
    n_agree = 0
    drift = {}
    frames = []
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)

            raw = _component(df, CID, "last_history_value")
            miss = np.isnan(raw)
            if miss.any():
                rec = _recompute_slip(close)
                raw = np.where(miss, rec, raw)

            active = np.isfinite(fc) & (fc != 0)
            situ = np.isfinite(raw) & (raw < 0)
            agree = active & situ & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

            n = len(df)
            idx = np.arange(0, n, H)
            idx = idx[idx + H < n]
            fwd = close[idx + H] / close[idx] - 1.0
            grid_rets.extend([x for x in fwd if np.isfinite(x)])

            pos = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").values.astype(float)
            days = _to_day(df["timestamp"])
            frames.append(pd.DataFrame({
                "coin": coin,
                "fwd": fwd,
                "fc": fc[idx],
                "pos": pos[idx],
                "trend": df["regime_trend"].astype(str).values[idx],
                "agit": df["regime_agitation"].astype(str).values[idx],
                "day": days[idx],
            }))
        drift[coin] = float(np.mean(grid_rets)) if len(grid_rets) else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    threshold_txt = "confirm: slope > 0 with clustered t >= 2 (and supporting check > 0); reject: slope < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "slope of 10-bar excess return on forecast", "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"independent cases": None, "distinct days": None},
            "decided_by": "Fewer than 90% of the bars with a nonzero forecast are bars where the close sits below its "
                          "20-day closing high (slip < 0) with a short forecast, as the plan's Fidelity requires.",
            "reading": "Situation taken as the recorded raw slip being negative and the side as short; regime not part of the check.",
        }

    # ---------- 2. criterion ----------
    if frames:
        d = pd.concat(frames, ignore_index=True)
    else:
        d = pd.DataFrame(columns=["coin", "fwd", "fc", "pos", "trend", "agit", "day"])
    d["drift"] = d["coin"].map(drift)
    d["ex"] = d["fwd"] - d["drift"]
    sel = (d["trend"] == "rising") & (d["agit"] == "calm") & (d["fc"] != 0) & np.isfinite(d["fc"]) \
        & np.isfinite(d["ex"])
    c = d[sel].reset_index(drop=True)

    n_cases = int(len(c))
    n_days = int(c["day"].nunique()) if n_cases else 0
    counts = {"independent cases": n_cases, "distinct days": n_days}

    slope = None
    tstat = None
    if n_cases >= 3 and c["fc"].nunique() > 1:
        X = np.column_stack([np.ones(n_cases), c["fc"].values.astype(float)])
        y = c["ex"].values.astype(float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        G = 0
        for _, g in c.groupby("day").groups.items():
            gi = np.asarray(list(g))
            s = X[gi].T @ u[gi]
            meat += np.outer(s, s)
            G += 1
        k = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 and n_cases > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    sup_vals = (c["pos"] * c["ex"]).values.astype(float) if n_cases else np.array([])
    sup_vals = sup_vals[np.isfinite(sup_vals)]
    sup_val = float(np.mean(sup_vals)) if len(sup_vals) else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    main = {"name": "slope of 10-bar excess return (minus coin drift) on forecast",
            "value": slope,
            "statistic": {"name": "t with day-clustered standard errors", "value": tstat} if tstat is not None else None,
            "threshold": threshold_txt}
    supporting = {"name": "mean of position x (10-bar forward return minus drift), before costs",
                  "value": sup_val, "passed": sup_pass}
    reading = ("Cases are grid bars (positions 0,10,20,... of each window, with t+10 inside the window) whose recorded "
               "regime is rising and calm and whose forecast is nonzero, drift is the coin's mean 10-bar grid return over "
               "all its windows, the regression has an intercept with CR1 day-clustered errors, the position is "
               "postRebalance_current_allocation at the case bar, and the plan's 'fewer is inconclusive' minimum is "
               "reported as 'not observable' per the workflow.")

    if n_cases < 50 or n_days < 40:
        status = "not observable"
        decided = "The plan's minimum of 50 independent cases on 40 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days)
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the supporting check is above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails (inconclusive rule)."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: deeper slips are followed by better 10-day returns (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
