import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "close_loc"
    MIN_DAYS = 100
    T_THR = 2.0

    def _to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            mx = np.nanmax(v.values) if len(v) else 0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def _parse_comp(x):
        if isinstance(x, str):
            try:
                x = json.loads(x)
            except Exception:
                return np.nan
        if isinstance(x, dict):
            c = x.get(COMP)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    return np.nan
            if isinstance(c, dict):
                v = c.get("last_history_value")
                try:
                    return float(v)
                except Exception:
                    return np.nan
        return np.nan

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        rec = pd.Series(np.nan, index=df.index, dtype=float)
        if flat in df.columns:
            rec = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            rec = df["debug_info.components"].apply(_parse_comp).astype(float)
        # Fallback where not recorded: close position in the bar's own high-low range (-1 low, 0 mid, +1 high)
        h = pd.to_numeric(df["high"], errors="coerce")
        l = pd.to_numeric(df["low"], errors="coerce")
        c = pd.to_numeric(df["close"], errors="coerce")
        half = (h - l) / 2.0
        mid = (h + l) / 2.0
        px = pd.Series(np.where(half > 0, (c - mid) / half.replace(0, np.nan), 0.0), index=df.index)
        return rec.fillna(px)

    # ---------- gather ----------
    frames = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "time": _to_time(d["timestamp"]),
                "forecast": pd.to_numeric(d["forecast"], errors="coerce"),
                "raw": _raw_values(d),
                "ret1": close.shift(-1) / close - 1.0,  # inside the window only
                "trend": d["regime_trend"].astype(str).str.strip().str.lower() if "regime_trend" in d.columns else "unknown",
                "agit": d["regime_agitation"].astype(str).str.strip().str.lower() if "regime_agitation" in d.columns else "unknown",
            })
            coin_rows.append(out)
        if not coin_rows:
            continue
        cdf = pd.concat(coin_rows, ignore_index=True)
        cdf["coin_mean"] = cdf["ret1"].mean()  # coin's mean daily return over all its windows
        frames.append(cdf)

    reading_parts = (
        "Situation check: active bars (forecast != 0) must have close_loc raw value > 0 (close above mid-range) and forecast < 0; "
        "main measure: OLS slope with intercept of next-day excess return on forecast over regime (choppy+agitated) bars with forecast < 0, "
        "t from day-clustered (UTC day) sandwich standard errors with G/(G-1) correction; "
        "supporting check: the floor(n/3) (at least 1) regime short bars with largest |forecast|; "
        "the plan's 'fewer than 100 distinct days' minimum is applied as 'not observable'."
    )

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": True},
            "main_measure": {"name": "slope of next-day excess return on forecast", "value": None,
                             "statistic": None, "threshold": "slope > 0 with t >= 2 confirms; slope < 0 with t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"distinct days with a short case": 0, "short cases": 0},
            "decided_by": "No bars in the record: fewer than 100 distinct days with a short case.",
            "reading": reading_parts,
        }

    all_df = pd.concat(frames, ignore_index=True)

    # ---------- situation check ----------
    active = all_df[all_df["forecast"].notna() & (all_df["forecast"] != 0)]
    n_active = len(active)
    if n_active > 0:
        ok = (active["raw"] > 0) & (active["forecast"] < 0)
        agreement = float(ok.mean())
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        n_pos = int((active["forecast"] > 0).sum())
        n_low = int((active["raw"] <= 0).sum())
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of active bars are short with the close above mid-range "
                           "(%d active bars are long, %d active bars have the close at or below mid-range), "
                           "below the 90%% required." % (100 * agreement, n_pos, n_low)),
            "reading": reading_parts,
        }

    # ---------- criterion ----------
    regime = (all_df["trend"] == "choppy") & (all_df["agit"] == "agitated")
    cases = all_df[regime & (all_df["forecast"] < 0)].copy()
    cases["excess"] = cases["ret1"] - cases["coin_mean"]
    cases = cases[cases["excess"].notna() & cases["forecast"].notna() & cases["time"].notna()]
    cases["day"] = cases["time"].dt.floor("D")

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct days with a short case": n_days, "short cases": n_cases}

    main_name = "OLS slope of next-day excess return on forecast (regime short bars)"
    thr_words = "confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2; else inconclusive"

    # supporting check
    sup = None
    if n_cases > 0:
        k = max(1, n_cases // 3)
        order = np.argsort(-np.abs(cases["forecast"].values), kind="mergesort")
        top = cases["excess"].values[order[:k]]
        sup_val = float(np.mean(top))
        sup = {"name": "mean next-day excess return of top third |forecast| short bars",
               "value": sup_val, "passed": bool(sup_val < 0)}
    else:
        sup = {"name": "mean next-day excess return of top third |forecast| short bars",
               "value": None, "passed": None}

    slope = None
    tval = None
    if n_cases >= 3 and n_days >= 2:
        x = cases["forecast"].values.astype(float)
        y = cases["excess"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ (X.T @ y)
            e = y - X @ beta
            meat = np.zeros((2, 2))
            days = cases["day"].values
            for dkey in np.unique(days):
                m = days == dkey
                s = X[m].T @ e[m]
                meat += np.outer(s, s)
            G = len(np.unique(days))
            V = XtX_inv @ meat @ XtX_inv * (G / (G - 1.0))
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(slope / se) if se and np.isfinite(se) and se > 0 else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "t (day-clustered SE)", "value": tval} if tval is not None else None),
            "threshold": thr_words}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 100 distinct days with a short case in the regime (%d)." % n_days
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= T_THR:
        if sup["passed"]:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the top-third |forecast| short bars have a negative mean excess return."
        else:
            status = "inconclusive"
            decided = "A confirming slope (positive, t >= 2) whose supporting check fails (top-third mean excess return not below 0)."
    elif slope < 0 and tval <= -T_THR:
        status = "rejected"
        decided = "The slope is negative with t <= -2: higher closes are followed by relatively higher returns."
    else:
        status = "inconclusive"
        decided = "The slope has |t| < 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_parts,
    }
