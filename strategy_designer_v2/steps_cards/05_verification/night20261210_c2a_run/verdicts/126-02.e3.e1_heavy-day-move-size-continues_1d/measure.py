import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    COMP = "scaled_rise"

    def _ts(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            unit = "ms" if v.dropna().abs().median() > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def _comp_raw(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = []
        col = df["debug_info.components"] if "debug_info.components" in df.columns else None
        for i in range(len(df)):
            val = np.nan
            if col is not None:
                d = col.iloc[i]
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            val = float(x) if x is not None else np.nan
                        except Exception:
                            val = np.nan
            out.append(val)
        return pd.Series(out, dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df0 in wins.items():
            df = df0.reset_index(drop=True).copy()
            close = pd.to_numeric(df["close"], errors="coerce")
            vol = pd.to_numeric(df["volume"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            ratio = vol / vol.shift(1).rolling(30, min_periods=30).mean()
            trending = df["regime"].astype(str).str.lower().eq("trending") if "regime" in df.columns else pd.Series(False, index=df.index)
            heavy = pd.Series(np.where(ratio.notna(), ratio >= 2.0 - 1e-9, trending), index=df.index).astype(bool)
            raw = _comp_raw(df)
            ret1 = close / close.shift(1) - 1
            up = pd.Series(np.where(raw.notna(), raw > 0, ret1 > 0), index=df.index).astype(bool)
            active = fc != 0
            agree = active & heavy & up & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
            prepared[(coin, w)] = (df, close, fc)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 5-bar unusual forward return on forecast at signal bar"
    thr = "slope t >= 2 (with mean unusual move > 0) confirms; slope t <= -2 rejects"
    reading = ("Volume ratio recomputed inside each window as volume over the mean of the prior 30 bars' volume, "
               "falling back to the detector's 'trending' regime on the first 30 bars of a window; up day from the "
               "scaled_rise raw value (> 0), else the close-to-close return; a case is the first long bet (forecast "
               "rise >= 2 from its lowest level since the last bet, reset at flat) in each 5-bar grid cell from the "
               "window's first row; slope t is OLS with standard errors clustered by UTC day (CR1 factor G/(G-1)).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "agreeing bars": n_agree},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long on heavy-volume (>=2x prior 30-day "
                           "mean) up days, so the config does not do what the Fidelity's situation says."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    drift = {}
    for coin, wins in bars.items():
        rs = []
        for w in wins:
            df, close, fc = prepared[(coin, w)]
            c = close.values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rs.append(c[p + H] / c[p] - 1)
        drift[coin] = float(np.mean(rs)) if rs else np.nan

    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        for w in wins:
            df, close, fc = prepared[(coin, w)]
            ts = _ts(df["timestamp"])
            c = close.values
            f = fc.values
            ref = 0.0
            used_cells = set()
            for t in range(len(f)):
                ft = f[t]
                bet = False
                if ft <= 0:
                    ref = 0.0
                else:
                    if ft - ref >= BAND - 1e-12:
                        bet = True
                        ref = ft
                    else:
                        ref = min(ref, ft)
                if not bet:
                    continue
                cell = t // H
                if cell in used_cells:
                    continue
                used_cells.add(cell)
                if t + H >= len(c) or not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                if not np.isfinite(drift[coin]):
                    continue
                xs.append(float(ft))
                ys.append(float(c[t + H] / c[t] - 1 - drift[coin]))
                d = ts.iloc[t]
                days.append(str(d.floor("D")) if pd.notna(d) else "%s_%s_%d" % (coin, w, t))

    x = np.array(xs)
    y = np.array(ys)
    n = len(x)
    n_days = len(set(days))
    counts = {"cases": int(n), "distinct days": int(n_days)}

    mean_unusual = float(np.mean(y)) if n > 0 else None
    supp_pass = (mean_unusual > 0) if mean_unusual is not None else None

    slope = None
    tval = None
    if n >= 3:
        xm = x.mean()
        sxx = float(np.sum((x - xm) ** 2))
        if sxx > 0:
            b = float(np.sum((x - xm) * (y - y.mean())) / sxx)
            a = y.mean() - b * xm
            e = y - a - b * x
            sc = pd.Series((x - xm) * e).groupby(pd.Series(days)).sum().values
            G = len(sc)
            if G > 1:
                var_b = (G / (G - 1)) * float(np.sum(sc ** 2)) / sxx ** 2
                if var_b > 0:
                    tval = float(b / np.sqrt(var_b))
            slope = b

    supporting = {"name": "mean unusual 5-bar move of cases", "value": mean_unusual,
                  "passed": None if supp_pass is None else bool(supp_pass)}
    main = {"name": main_name, "value": slope,
            "statistic": None if tval is None else {"name": "slope t (day-clustered)", "value": tval},
            "threshold": thr}

    if n < 30 or n_days < 20:
        status = "not observable"
        decided = "Fewer than 30 cases or fewer than 20 distinct days across all coins and windows (%d cases, %d days)." % (n, n_days)
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the cases' mean unusual move is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger scaled rises are followed by smaller 5-day moves."
    elif tval >= 2:
        status = "inconclusive"
        decided = "A positive slope t of 2 or more but a mean unusual move at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
