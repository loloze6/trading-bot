import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "below_ma_age"
    MIN_CASES = 40
    MIN_DATES = 15

    def _parse_comp(cell):
        if cell is None:
            return None
        if isinstance(cell, float) and np.isnan(cell):
            return None
        if isinstance(cell, str):
            try:
                cell = json.loads(cell)
            except Exception:
                return None
        if isinstance(cell, dict):
            return cell
        return None

    def _comp_values(df):
        n = len(df)
        raw = np.full(n, np.nan)
        post = np.full(n, np.nan)
        flat_raw = "debug_info.components.%s.last_history_value" % COMP
        flat_post = "debug_info.components.%s.post_pipeline_value" % COMP
        if flat_raw in df.columns:
            raw = pd.to_numeric(df[flat_raw], errors="coerce").to_numpy(dtype=float)
        if flat_post in df.columns:
            post = pd.to_numeric(df[flat_post], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            cells = df["debug_info.components"].tolist()
            for i, cell in enumerate(cells):
                d = _parse_comp(cell)
                if not d or COMP not in d:
                    continue
                c = d[COMP]
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if not isinstance(c, dict):
                    continue
                if np.isnan(raw[i]):
                    try:
                        raw[i] = float(c.get("last_history_value"))
                    except Exception:
                        pass
                if np.isnan(post[i]):
                    try:
                        post[i] = float(c.get("post_pipeline_value"))
                    except Exception:
                        pass
        return raw, post

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw, post = _comp_values(df)
            active = np.isfinite(fc) & (fc != 0)
            # situation: close below its 200-day mean (raw age value < 0);
            # fallback when raw is missing: post-pipeline > 0 (standardise keeps sign, negate flips it)
            below = np.where(np.isfinite(raw), raw < 0,
                             np.where(np.isfinite(post), post > 0, False))
            agree = active & below & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation = raw MovingAverageAgeComponent(200) value below 0 (close below its 200-day SMA) "
               "with a long forecast, falling back to the sign of its post-pipeline value where the raw value is missing; "
               "cases are all grid bars with forecast > 0 (no extra regime filter), the coin's mean 5-day return is taken "
               "over the non-overlapping 5-bar grid of all its windows, the slope's t is the ordinary OLS t, and "
               "'independent cases' are the grid cases with distinct dates counted on their UTC calendar day.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "OLS slope of excess 5-day return on forecast",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 confirms, t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with the close below its "
                           "200-day mean, as the plan's situation requires." if n_active > 0 else
                           "No bar has a non-zero forecast, so the config never takes the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, dates = [], [], []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[t]) and fc[t] > 0:
                    coin_cases.append((fc[t], r, ts.iloc[t]))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for f, r, d in coin_cases:
            xs.append(float(f))
            ys.append(r - mu)
            dates.append(d.normalize() if pd.notna(d) else None)

    n_cases = len(xs)
    n_dates = len(set(d for d in dates if d is not None))
    counts = {"independent 5-bar cases": n_cases, "distinct dates": n_dates}

    slope = None
    tval = None
    if n_cases >= 3:
        x = np.asarray(xs)
        y = np.asarray(ys)
        if np.ptp(x) > 0:
            res = stats.linregress(x, y)
            slope = float(res.slope)
            tval = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    main = {
        "name": "OLS slope of excess 5-day return on forecast, pooled",
        "value": slope,
        "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
        "threshold": "positive slope with t >= 2 confirms; negative slope with t <= -2 rejects",
    }

    if n_cases < MIN_CASES or n_dates < MIN_DATES:
        status = "not observable"
        decided_by = ("Minimum not reached: %d independent 5-bar cases (needs 40) on %d distinct dates (needs 15)."
                      % (n_cases, n_dates))
    elif slope is None or tval is None:
        status = "inconclusive"
        decided_by = "The slope cannot be estimated (the forecast does not vary across cases), so neither rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided_by = "The slope is positive with t >= 2: excess 5-day returns rise with the age of the run below the mean."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided_by = "The slope is negative with t <= -2: older stretches are followed by smaller rises or larger falls."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
