import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "near_high"
    OFFSET = "offset"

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

    def get_comp(df, cid, field):
        col = "debug_info.components.%s.%s" % (cid, field)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, v in enumerate(vals):
                d = _parse(v)
                if not d:
                    continue
                c = d.get(cid)
                if isinstance(c, dict) and field in c:
                    try:
                        out[i] = float(c[field])
                    except Exception:
                        pass
        return pd.Series(out)

    def sgn(x):
        return np.sign(x)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = []
    coin_drift = {}

    for coin, wins in bars.items():
        coin_grid_returns = []
        for w, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = df0.reset_index(drop=True).copy()
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw_rec = get_comp(df, COMP, "last_history_value")
            post_rec = get_comp(df, COMP, "post_pipeline_value")
            off_post = get_comp(df, OFFSET, "post_pipeline_value")

            # raw distance from prior 20-day high in swing units, from prices where not recorded
            prior_high = close.shift(1).rolling(20, min_periods=20).max()
            vol = close.pct_change().rolling(20, min_periods=20).std()
            raw_px = (close - prior_high) / prior_high / vol
            raw = raw_rec.where(raw_rec.notna(), raw_px)

            # standardise: x*10 / mean(|last 60 raw|, t excluded), cap +-20, needs 20 past values
            past = raw.abs().shift(1)
            m = past.rolling(60, min_periods=20).mean()
            s = (raw * 10.0 / m).clip(-20, 20)
            s = s.where(m > 0, 0.0).where(m.notna())
            s = s.where(s.notna(), post_rec)  # fallback when the window lacks history

            off = off_post.where(off_post.notna(), 10.0)
            expected = ((s + off) / 2.0).clip(-20, 20)

            in_profile = raw_rec.notna()
            active = fc.notna() & (fc != 0)
            agree = active & in_profile & expected.notna() & (sgn(expected) == sgn(fc)) & (sgn(fc) != 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

            # ---------- grid for the criterion ----------
            fwd = close.shift(-H) / close - 1.0
            grid = pd.Series(np.arange(len(df)) % H == 0)
            gmask = grid & fwd.notna()
            coin_grid_returns.extend(fwd[gmask].tolist())

            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            sel = gmask & in_profile & fc.notna()
            if sel.any():
                frames.append(pd.DataFrame({
                    "coin": coin,
                    "day": ts[sel].dt.floor("D").values,
                    "f": fc[sel].values,
                    "r": fwd[sel].values,
                }))
        coin_drift[coin] = float(np.mean(coin_grid_returns)) if coin_grid_returns else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    reading = ("The forecast's side is rebuilt as (standardised near_high + standardised offset)/2 from last_history_value "
               "(prices where unrecorded, post_pipeline_value where a window lacks 20 past values); cases are grid bars "
               "at positions 0,5,10,... of each window where near_high is recorded, normal drift is the coin's mean "
               "non-overlapping 5-bar return over all its windows, the slope t is OLS with day-clustered (CR1) errors, "
               "terciles are pooled thirds of cases ranked by forecast, and fewer than 200 cases or 100 days is "
               "'not observable' per the workflow.")

    main_name = "slope of excess 5-bar return on forecast"
    thr = "confirm t >= 2 with positive slope; reject t <= -2 with negative slope"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"grid cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of active bars are in-profile bars whose forecast sign matches the "
                           "nearness-to-high side rebuilt from near_high's raw values (agreement %s)."
                           % (None if agreement is None else round(agreement, 4))),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    if frames:
        cases = pd.concat(frames, ignore_index=True)
        cases["drift"] = cases["coin"].map(coin_drift)
        cases["e"] = cases["r"] - cases["drift"]
        cases = cases.dropna(subset=["f", "e", "day"])
    else:
        cases = pd.DataFrame(columns=["coin", "day", "f", "r", "drift", "e"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}

    if n_cases < 200 or n_days < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "top minus bottom tercile mean excess return", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 200 grid cases on at least 100 distinct days is not reached.",
            "reading": reading,
        }

    x = cases["f"].values.astype(float)
    y = cases["e"].values.astype(float)
    X = np.column_stack([np.ones_like(x), x])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    resid = y - X @ beta
    scores = X * resid[:, None]
    sdf = pd.DataFrame(scores, columns=["a", "b"])
    sdf["day"] = cases["day"].values
    g = sdf.groupby("day")[["a", "b"]].sum().values
    G = g.shape[0]
    N, K = X.shape
    meat = g.T @ g
    corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if G > 1 and N > K else 1.0
    V = corr * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    t = slope / se if se and np.isfinite(se) and se > 0 else np.nan

    order = np.argsort(x, kind="mergesort")
    k = N // 3
    bottom = y[order[:k]]
    top = y[order[N - k:]]
    terc = float(np.mean(top) - np.mean(bottom)) if k > 0 else np.nan
    terc_pass = bool(np.isfinite(terc) and terc > 0)

    if np.isfinite(t) and slope > 0 and t >= 2 and terc_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the top-minus-bottom tercile difference is above 0 (confirm rule)."
    elif np.isfinite(t) and slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    elif np.isfinite(t) and t >= 2 and not terc_pass:
        status = "inconclusive"
        decided = "The slope t is >= 2 but the top-minus-bottom tercile difference is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "slope t (day-clustered)", "value": None if not np.isfinite(t) else float(t)},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "top minus bottom tercile mean excess 5-bar return",
            "value": None if not np.isfinite(terc) else terc,
            "passed": terc_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
