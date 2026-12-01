import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "oc_drop"

    def _get_raw(df):
        """Raw oc_drop values (last_history_value). NaN where not recorded."""
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].tolist()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if not isinstance(d, dict):
                continue
            c = d.get(COMP)
            if isinstance(c, dict):
                x = c.get("last_history_value")
            else:
                x = d.get(COMP + ".last_history_value")
            try:
                out[i] = float(x)
            except (TypeError, ValueError):
                pass
        return out

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    rows = []
    coin_rets = {}

    for coin, wins in bars.items():
        all_r = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            o = pd.to_numeric(df["open"], errors="coerce").to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _get_raw(df)
            # recompute the drop from prices where the component is not recorded
            with np.errstate(divide="ignore", invalid="ignore"):
                drop_px = np.where(c < o, (o - c) / o * 100.0, 0.0)
            drop = np.where(np.isfinite(raw), raw, drop_px)

            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & (drop > 0) & (f > 0)).sum())

            # next-bar return inside the window
            nxt = np.full(len(c), np.nan)
            if len(c) > 1:
                nxt[:-1] = c[1:] / c[:-1] - 1.0
            all_r.append(nxt[np.isfinite(nxt)])

            trend = df["regime_trend"].astype(str).str.lower().to_numpy()
            agit = df["regime_agitation"].astype(str).str.lower().to_numpy()
            days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").astype("int64").to_numpy()
            inprof = (trend == "falling") & (agit == "agitated")
            sel = inprof & np.isfinite(f) & (f > 0) & np.isfinite(nxt)
            for i in np.where(sel)[0]:
                rows.append((coin, float(f[i]), float(nxt[i]), int(days[i])))
        coin_rets[coin] = float(np.mean(np.concatenate(all_r))) if all_r and sum(len(a) for a in all_r) else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "OLS slope of next-day excess return on forecast (day-clustered t)"
    threshold = "confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2"
    sup_name = "forecast-weighted mean excess return > 0"
    reading_base = ("Situation check: active bars (forecast != 0) must have a positive raw oc_drop "
                    "(recomputed from open/close where not recorded) and a positive forecast; "
                    "cases need close[t+1] in the same window, the coin's mean daily return is pooled over "
                    "all its windows' bar-to-bar returns, the slope comes from OLS with an intercept, "
                    "its clustered SE uses UTC calendar days with the G/(G-1)*(N-1)/(N-K) correction, and the "
                    "plan's 'fewer than 100 cases or 50 days' rule is reported as 'not observable' per the workflow.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are down days (open-to-close drop > 0) "
                           "with a long forecast, as the plan's situation and side require."),
            "reading": reading_base,
        }

    # ---------- 2. Criterion ----------
    if rows:
        d = pd.DataFrame(rows, columns=["coin", "f", "r", "day"])
        d["mu"] = d["coin"].map(coin_rets)
        d["e"] = d["r"] - d["mu"]
        d = d[np.isfinite(d["e"]) & np.isfinite(d["f"])].reset_index(drop=True)
    else:
        d = pd.DataFrame(columns=["coin", "f", "r", "day", "mu", "e"])

    n_cases = int(len(d))
    n_days = int(d["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    wmean = None
    if n_cases and d["f"].sum() > 0:
        wmean = float((d["e"] * d["f"]).sum() / d["f"].sum())

    slope = None
    tstat = None
    if n_cases >= 3 and n_days >= 2 and np.var(d["f"].to_numpy()) > 0:
        X = np.column_stack([np.ones(n_cases), d["f"].to_numpy(dtype=float)])
        y = d["e"].to_numpy(dtype=float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in d.groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = n_days
        K = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K))
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    sup_passed = None if wmean is None else bool(wmean > 0)
    supporting = {"name": sup_name, "value": wmean, "passed": sup_passed}
    main = {
        "name": main_name,
        "value": slope,
        "statistic": ({"name": "day-clustered t", "value": tstat} if tstat is not None else None),
        "threshold": threshold,
    }
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = ("Minimum count not reached: the plan needs at least 100 cases on at least 50 distinct days "
                   "(found %d cases on %d days)." % (n_cases, n_days))
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and sup_passed:
        status = "confirmed"
        decided = "Confirm rule: the slope has a t of 2 or more and the forecast-weighted mean excess return is above 0."
    elif tstat <= -2:
        status = "rejected"
        decided = "Reject rule: the slope has a t of -2 or less."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope t is 2 or more but the forecast-weighted mean excess return is 0 or below."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope t is between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
