import json
import ast
import numpy as np
import pandas as pd


def _parse_components(x):
    if isinstance(x, dict):
        return x
    if isinstance(x, str) and x.strip():
        try:
            return json.loads(x)
        except Exception:
            try:
                return ast.literal_eval(x)
            except Exception:
                return None
    return None


def _component_raw(df, cid):
    col = "debug_info.components.%s.last_history_value" % cid
    if col in df.columns:
        return pd.to_numeric(df[col], errors="coerce")
    if "debug_info.components" in df.columns:
        vals = []
        for x in df["debug_info.components"].values:
            d = _parse_components(x)
            v = np.nan
            if isinstance(d, dict) and cid in d:
                e = d[cid]
                if isinstance(e, dict):
                    v = e.get("last_history_value", np.nan)
                else:
                    v = e
            try:
                v = float(v)
            except Exception:
                v = np.nan
            vals.append(v)
        return pd.Series(vals, index=df.index, dtype=float)
    return pd.Series(np.nan, index=df.index, dtype=float)


def _bets_short(fc):
    """Short-side bets: |forecast| rises by >= 2 from its lowest level on the short side since its last bet."""
    bets = np.zeros(len(fc), dtype=bool)
    m = 0.0
    for i, f in enumerate(fc):
        if not np.isfinite(f) or f >= 0:
            m = 0.0
            continue
        a = -f
        if a - m >= 2.0:
            bets[i] = True
            m = a
        else:
            m = min(m, a)
    return bets


def measure(bars):
    H = 5
    act_total = 0
    act_agree = 0
    case_rows = []

    for coin, wins in bars.items():
        # coin's normal 5-bar drift: mean over non-overlapping grid stretches of all its windows
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            n = len(df)
            for p in range(0, n - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
            prepared.append((w, df, close))
        drift = float(np.mean(grid_rets)) if grid_rets else np.nan

        for w, df, close in prepared:
            n = len(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            vol = pd.to_numeric(df["volume"], errors="coerce").astype(float)

            # --- situation: up day and thin volume (vs prior 30-bar mean volume)
            up = pd.Series(close).pct_change().values  # first row NaN
            raw_tv = _component_raw(df, "thin_volume").values  # ln(vol / prior-30 mean), on active bars
            prior_mean = vol.shift(1).rolling(30, min_periods=30).mean().values
            ratio_px = vol.values / prior_mean
            thin = np.where(np.isfinite(raw_tv), raw_tv < 0.0,
                            np.where(np.isfinite(ratio_px), ratio_px < 1.0, np.nan))
            thin_known = np.isfinite(raw_tv) | np.isfinite(ratio_px)

            active = np.isfinite(fc) & (fc != 0)
            known = np.isfinite(up) & thin_known
            for i in np.where(active & known)[0]:
                act_total += 1
                if up[i] > 0 and thin[i] == 1.0 and fc[i] < 0:
                    act_agree += 1

            # --- cases: short bets, once per non-overlapping 5-bar grid cell
            bets = _bets_short(fc)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            seen_cells = set()
            for i in np.where(bets)[0]:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n or not np.isfinite(drift):
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                case_rows.append({
                    "coin": coin, "window": w,
                    "day": ts.iloc[i].floor("D"),
                    "excess_short": -(r - drift),
                    "abs_fc": abs(fc[i]),
                })

    agreement = (act_agree / act_total) if act_total > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    threshold_txt = ("confirm: mean > 0 with t >= 2 and positive slope on |forecast|; "
                     "reject: mean < 0 with t <= -2; at least 30 distinct days with cases")
    reading = ("Situation checked as 1-day close change > 0 and volume below its prior 30-bar mean "
               "(recorded thin_volume log ratio < 0 where present, else from volumes inside the window), "
               "bars without a previous close or 30 prior volumes left out; a case is the first short bet "
               "(|forecast| rising >= 2 from its lowest short level since the last bet) in each 5-bar grid cell "
               "of its window, its t clusters cases by UTC day, and fewer than 30 case days is reported as "
               "'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "mean 5-bar short-direction excess return", "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars checked": int(act_total)},
            "decided_by": ("Fewer than 90% of active bars are up days on thin volume with a short forecast "
                           "(agreement %s)." % (None if agreement is None else round(agreement, 4))),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows)
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean = None
    t = None
    slope = None
    if n_cases > 0:
        x = cases["excess_short"].values.astype(float)
        mean = float(np.mean(x))
        dev = pd.Series(x - mean).groupby(cases["day"].values).sum().values
        D = len(dev)
        if D > 1:
            var = np.sum(dev ** 2) * D / (D - 1)
            se = np.sqrt(var) / n_cases
            t = float(mean / se) if se > 0 else None
        a = cases["abs_fc"].values.astype(float)
        if n_cases >= 2 and np.unique(a).size >= 2:
            slope = float(np.polyfit(a, x, 1)[0])
    slope_ok = (slope is not None and slope > 0)

    counts = {"cases": n_cases, "distinct days with cases": n_days}
    main = {"name": "mean 5-bar short-direction excess return (vs coin drift)",
            "value": mean,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": t} if t is not None else None),
            "threshold": threshold_txt}
    supp = {"name": "slope of short-direction excess return on |forecast|", "value": slope,
            "passed": bool(slope_ok) if slope is not None else None}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 distinct days with cases (%d), below the plan's minimum for a verdict." % n_days
    elif t is not None and mean is not None and mean > 0 and t >= 2 and slope_ok:
        status = "confirmed"
        decided = "Mean short-direction excess return above 0 with t >= 2 and a positive slope on |forecast|."
    elif t is not None and mean is not None and mean < 0 and t <= -2:
        status = "rejected"
        decided = "Mean short-direction excess return below 0 with t <= -2: thin up days are followed by a rise beyond drift."
    elif t is not None and t >= 2 and not slope_ok:
        status = "inconclusive"
        decided = "t >= 2 but the slope on |forecast| is not positive."
    else:
        status = "inconclusive"
        decided = "t is between -2 and 2 (or not computable): neither confirmed nor rejected."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
