import json
import numpy as np
import pandas as pd


def measure(bars):
    WICK = "wick"
    H = 1
    MIN_CASES = 100
    MIN_DAYS = 50
    T_THR = 2.0

    def to_ts(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            med = np.nanmedian(v.values) if len(v) else 0
            unit = "ms" if med > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def comp_value(df, cid, field="last_history_value"):
        flat = "debug_info.components.%s.%s" % (cid, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                val = np.nan
                if isinstance(d, dict):
                    c = d.get(cid)
                    if isinstance(c, str):
                        try:
                            c = json.loads(c)
                        except Exception:
                            c = None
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
    frames = []
    coin_means = {}
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            prev = close.shift(1)
            fwd = close.shift(-H) / close - 1.0
            all_rets.append(fwd.dropna())
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            up = close > prev
            computable = prev.notna() & close.notna()
            active = (fc != 0) & computable
            n_active += int(active.sum())
            n_agree += int((active & up & (fc > 0)).sum())

            share = comp_value(df, WICK, "last_history_value")
            alloc = pd.to_numeric(df.get("postRebalance_current_allocation",
                                         pd.Series(np.nan, index=df.index)), errors="coerce")
            ts = to_ts(df["timestamp"])
            frames.append(pd.DataFrame({
                "coin": coin, "window": w,
                "regime": df["regime"].astype(str).values,
                "share": share.values, "ret": fwd.values,
                "alloc": alloc.values,
                "day": ts.dt.floor("D").values,
            }))
        if all_rets:
            r = pd.concat(all_rets)
            coin_means[coin] = float(r.mean()) if len(r) else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9
    main_name = "clustered-by-day t of the slope of next-day excess return on the open's share of the range"
    thr_words = "confirm: slope < 0 with t <= -2 and supporting check positive; reject: slope > 0 with t >= 2"
    reading_base = ("Bars whose up-day test needs the prior close (first bar of a window) are left out of the "
                    "situation check; 'in-regime up-day bars' are read literally as rows whose detector `regime` is "
                    "'trending' with a recorded wick value and a next close in the same window; the supporting check "
                    "pools coins as the allocation-weighted mean of (next-day return minus the coin's all-window mean "
                    "daily return) and passes when above 0.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"in-regime up-day cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are up days (close above the prior "
                           "close) with a long forecast, as the Fidelity's situation and side require"
                           if agreement is not None else
                           "The record has no bar with a non-zero forecast, so the config never takes the plan's "
                           "long position on up days."),
            "reading": reading_base,
        }

    # ---------- 2. criterion ----------
    data = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(
        columns=["coin", "window", "regime", "share", "ret", "alloc", "day"])
    data["cmean"] = data["coin"].map(coin_means)
    sel = data[(data["regime"] == "trending")].dropna(subset=["share", "ret", "cmean", "day"]).copy()
    sel["ex"] = sel["ret"] - sel["cmean"]

    n_cases = int(len(sel))
    n_days = int(sel["day"].nunique()) if n_cases else 0
    counts = {"in-regime up-day cases": n_cases, "distinct days": n_days}

    slope = None
    tval = None
    if n_cases >= 3 and sel["share"].nunique() > 1:
        X = np.column_stack([np.ones(n_cases), sel["share"].values.astype(float)])
        y = sel["ex"].values.astype(float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        meat = np.zeros((2, 2))
        G = 0
        for _, idx in sel.groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
            G += 1
        K = 2
        if G > 1 and n_cases > K:
            c = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K))
            V = c * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(slope / se) if se and np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    sup = sel.dropna(subset=["alloc"])
    wsum = float(sup["alloc"].sum()) if len(sup) else 0.0
    if len(sup) and wsum != 0:
        wret = float((sup["ret"] * sup["alloc"]).sum() / wsum)
        wcm = float((sup["cmean"] * sup["alloc"]).sum() / wsum)
        sup_val = wret - wcm
        sup_pass = bool(sup_val > 0)
    else:
        sup_val = None
        sup_pass = False

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "t of slope, SE clustered by day", "value": tval} if tval is not None else None),
            "threshold": thr_words}
    supporting = {"name": "allocation-weighted next-day return minus coin's mean daily return",
                  "value": sup_val, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The plan's minimum of %d in-regime up-day cases over %d distinct days is not reached "
                   "(%d cases, %d days)." % (MIN_CASES, MIN_DAYS, n_cases, n_days))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope < 0 and tval <= -T_THR:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is negative with t <= -2 and the position-weighted next-day return beats the coin's mean."
        else:
            status = "inconclusive"
            decided = "The slope is negative with t <= -2 but the supporting check fails, which the plan calls inconclusive."
    elif slope > 0 and tval >= T_THR:
        status = "rejected"
        decided = "The slope is positive with t >= 2: the rise shrinks as the open nears the low."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
