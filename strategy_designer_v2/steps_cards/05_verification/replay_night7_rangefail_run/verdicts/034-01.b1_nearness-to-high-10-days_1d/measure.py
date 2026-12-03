import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    NH = "near_high"
    OFF = "offset"
    MIN_CASES = 300
    MIN_DAYS = 100

    def _parse_components(val):
        if isinstance(val, dict):
            return val
        if isinstance(val, str):
            try:
                d = json.loads(val)
                return d if isinstance(d, dict) else {}
            except Exception:
                return {}
        return {}

    def _comp_series(df, cid, field):
        col = f"debug_info.components.{cid}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].tolist():
                d = _parse_components(v)
                c = d.get(cid) if isinstance(d, dict) else None
                x = np.nan
                if isinstance(c, dict) and field in c:
                    try:
                        x = float(c[field])
                    except Exception:
                        x = np.nan
                out.append(x)
            return pd.Series(out, dtype=float)
        return pd.Series(np.nan, index=range(len(df)), dtype=float)

    def _rebuild_standardise(raw, window=60, min_periods=20):
        # value(t) * 10 / mean(|last `window` past raw values|, t excluded), capped at +-20
        vals = raw.values.astype(float)
        n = len(vals)
        out = np.full(n, np.nan)
        npast = np.zeros(n, dtype=int)
        past = []
        for i in range(n):
            if not np.isnan(vals[i]):
                hist = past[-window:]
                npast[i] = len(hist)
                if len(hist) < min_periods:
                    out[i] = 0.0
                else:
                    m = np.mean(np.abs(hist))
                    out[i] = 0.0 if m == 0 else float(np.clip(vals[i] * 10.0 / m, -20, 20))
                past.append(vals[i])
        return pd.Series(out), pd.Series(npast)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    grid_rows = []
    coin_all_grid_returns = {}

    for coin, wins in bars.items():
        coin_all_grid_returns.setdefault(coin, [])
        for w, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = df0.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _comp_series(df, NH, "last_history_value")
            post = _comp_series(df, NH, "post_pipeline_value")
            rebuilt, npast = _rebuild_standardise(raw)
            # rebuilt from raw values when a full 60-bar recorded history exists;
            # otherwise the engine's history includes unrecorded warm-up bars: use its post_pipeline value
            nh_std = rebuilt.copy()
            short_hist = (npast < 60) & post.notna()
            nh_std[short_hist] = post[short_hist]
            in_profile = raw.notna()
            expected = nh_std + 10.0  # centred on the coin's usual distance (standardised constant +10)
            exp_sign = np.sign(expected)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & in_profile & (exp_sign != 0) & (np.sign(fc) == exp_sign)
            n_agree += int(agree.sum())

            # ---------- grid ----------
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    continue
                c0, c1 = close.iloc[p], close.iloc[p + H]
                if pd.isna(c0) or pd.isna(c1) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_all_grid_returns[coin].append(r)
                if in_profile.iloc[p] and pd.notna(fc.iloc[p]):
                    grid_rows.append({
                        "coin": coin,
                        "window": w,
                        "day": ts.iloc[p].normalize() if pd.notna(ts.iloc[p]) else None,
                        "ret": r,
                        "forecast": float(fc.iloc[p]),
                    })

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "pooled slope of 10-bar excess return on forecast (in-profile grid cases)"
    threshold = "confirm: slope t >= 2 with top-minus-bottom third > 0; reject: slope t <= -2"
    sup_name = "mean excess 10-bar return, top third minus bottom third by forecast"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars have a forecast whose sign matches the plan's "
                           "situation (long when the close is nearer the 20-day high than its usual distance, "
                           "short when further), inside the recorded profile"),
            "reading": ("Expected side rebuilt as sign(standardised near_high + 10), standardising the recorded "
                        "raw values (post_pipeline_value where fewer than 60 recorded past values exist); "
                        "the rising regime itself is not part of this check."),
        }

    # ---------- 2. criterion ----------
    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_all_grid_returns.items()}
    g = pd.DataFrame(grid_rows)
    if len(g):
        g["excess"] = g["ret"] - g["coin"].map(coin_mean)
        g = g.dropna(subset=["excess", "forecast"])
    n_cases = int(len(g))
    n_days = int(g["day"].dropna().nunique()) if n_cases else 0
    counts = {"grid cases inside the profile": n_cases, "distinct grid days": n_days}

    slope = None
    tval = None
    if n_cases >= 3 and g["forecast"].nunique() > 1:
        lr = stats.linregress(g["forecast"].values, g["excess"].values)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    diff = None
    if n_cases >= 3:
        k = n_cases // 3
        if k > 0:
            gs = g.sort_values("forecast", kind="mergesort").reset_index(drop=True)
            bottom = gs["excess"].iloc[:k].mean()
            top = gs["excess"].iloc[-k:].mean()
            diff = float(top - bottom)
    sup_passed = None if diff is None else bool(diff > 0)

    reading = ("Expected side = sign(standardised near_high + 10) rebuilt from last_history_value (post_pipeline_value "
               "where under 60 recorded past values); in-profile grid cases are grid bars (positions 0,10,20,... per "
               "window) where near_high is recorded; the coin's mean 10-bar return is over all its grid bars in all "
               "windows; thirds are the n//3 lowest and highest forecasts; the plan's minimum counts are reported as "
               "'not observable'.")

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
            "threshold": threshold}
    sup = {"name": sup_name, "value": diff, "passed": sup_passed}
    sc = {"agreement": agreement, "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        which = []
        if n_cases < MIN_CASES:
            which.append(f"{n_cases} grid cases inside the profile (< {MIN_CASES})")
        if n_days < MIN_DAYS:
            which.append(f"{n_days} distinct grid days (< {MIN_DAYS})")
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": "Minimum count not reached: " + "; ".join(which) + ".",
                "reading": reading}

    if tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject, whatever the check shows)."
    elif tval >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-minus-bottom difference is positive."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-minus-bottom difference is 0 or less (inconclusive)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive)."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": decided, "reading": reading}
