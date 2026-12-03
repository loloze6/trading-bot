import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, str):
        s = val.strip()
        if not s:
            return None
        try:
            return json.loads(s)
        except Exception:
            try:
                return ast.literal_eval(s)
            except Exception:
                return None
    return None


def _raw_component(df, comp_id="scaled_fall", field="last_history_value"):
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    if "debug_info.components" in df.columns:
        out = []
        for v in df["debug_info.components"].values:
            d = _parse_components(v)
            x = np.nan
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, dict):
                    try:
                        x = float(c.get(field))
                    except Exception:
                        x = np.nan
            out.append(x)
        return pd.Series(out, index=df.index, dtype=float)
    return pd.Series(np.nan, index=df.index, dtype=float)


def measure(bars):
    H = 3
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- 1. situation check: forecast > 0 only on down days (long side) ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = _raw_component(df)
            ret1 = close / close.shift(1) - 1.0  # inside the window only
            sit_val = raw.where(raw.notna(), ret1)  # sign of raw = sign of the day's return
            active = fc != 0
            for i in np.where(active.values)[0]:
                v = sit_val.iloc[i]
                if pd.isna(v):
                    continue  # situation not determinable on this bar
                n_active += 1
                if v < 0 and fc.iloc[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9) if n_active > 0 else True

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are down days (raw scaled return below 0) with a positive (long) forecast, as the plan's situation and outcome require.",
            "reading": "The situation is a down day, read from the sign of the scaled_fall component's raw value (the day's return if not recorded), side long; the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    # coin's mean 3-bar return over all its windows, on the non-overlapping grid
    coin_mean = {}
    grid_rows = []
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                all_rets.append(r)
                grid_rows.append((coin, fc[i], r, ts.iloc[i].normalize(),
                                  rt[i] == "falling" and ra[i] == "agitated"))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    xs, ys, days = [], [], []
    for coin, f, r, d, inreg in grid_rows:
        if inreg and np.isfinite(f) and f > 0 and np.isfinite(coin_mean[coin]):
            xs.append(float(f))
            ys.append(r - coin_mean[coin])
            days.append(d)
    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days)))
    counts = {"cases": n_cases, "distinct days": n_days}

    slope = None
    t_slope = None
    mean_ex = float(np.mean(y)) if n_cases > 0 else None
    if n_cases >= 3:
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = float(y.mean() - b * x.mean())
            e = y - a - b * x
            s = pd.Series(xc * e).groupby(pd.Series(days)).sum().values
            G = len(s)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(s ** 2)) / sxx ** 2
                se = np.sqrt(var)
                slope = b
                t_slope = float(b / se) if se > 0 else None
            else:
                slope = b

    support_pass = (mean_ex is not None and mean_ex > 0)
    main = {
        "name": "slope of the 3-bar excess return on the forecast",
        "value": slope,
        "statistic": ({"name": "slope t, day-clustered", "value": t_slope} if t_slope is not None else None),
        "threshold": "confirm if t >= 2 (with mean excess > 0); reject if t <= -2",
    }
    supporting = {"name": "mean 3-bar excess return of the cases", "value": mean_ex,
                  "passed": bool(support_pass) if mean_ex is not None else None}
    reading = ("Cases are grid bars (positions 0,3,6,... of each window) with regime_trend 'falling', regime_agitation "
               "'agitated', forecast > 0 and a 3-bar return inside the window; the coin's mean is over its grid 3-bar "
               "returns of all windows; 'cases of one day summed together' is read as a day-clustered (CR1, G/(G-1)) "
               "standard error of the OLS slope; the plan's minimum of 100 cases and 60 days is applied as 'not observable'.")
    sc = {"agreement": float(agreement) if agreement is not None else None, "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": f"Minimum not reached: {n_cases} cases (100 needed) on {n_days} distinct days (60 needed).",
                "reading": reading}
    if t_slope is None:
        return {"status": "inconclusive", "situation_check": sc, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": "The slope's t could not be computed (no variation in the forecast or one day only).",
                "reading": reading}
    if t_slope >= 2 and support_pass:
        status, dec = "confirmed", "The slope's t is 2 or more and the mean unusual move of the cases is above 0."
    elif t_slope <= -2:
        status, dec = "rejected", "The slope's t is -2 or less."
    elif t_slope >= 2:
        status, dec = "inconclusive", "A confirming slope t with a mean unusual move at or below 0."
    else:
        status, dec = "inconclusive", "The slope's t is between -2 and 2."
    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": supporting, "counts": counts, "decided_by": dec, "reading": reading}
