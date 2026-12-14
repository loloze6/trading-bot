import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    COMP = "depth_below_high"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_components(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _raw_series(df):
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # fallback where not recorded: recompute from closes inside this window, bar t included
        close = pd.to_numeric(df["close"], errors="coerce")
        rec = (close / close.rolling(60, min_periods=1).max() - 1.0) * 100.0
        return raw.where(raw.notna(), rec)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_series(df)
            regime_ok = (df["regime_trend"].astype(str) == "choppy") & \
                        (df["regime_agitation"].astype(str) == "agitated")
            situation = regime_ok & (raw < 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "slope of excess 20-bar return on forecast (day-clustered t)"
    thr = "confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2"
    reading = ("Regime bars are those with regime_trend 'choppy' and regime_agitation 'agitated'; the grid is positions 0,20,40,... "
               "of each window with a full 20-bar return inside the window; holding is the mean of all grid 20-bar returns of the coin "
               "over all its windows; the slope's t uses a day-clustered standard error (per-day summed scores, G/(G-1) correction); "
               "the plan's 'fewer than 30 independent days' minimum is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are choppy-agitated bars with the close below its "
                           "60-day closing high and a short forecast (agreement %.3f)." % agreement),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if rt[i] == "choppy" and ra[i] == "agitated" and np.isfinite(fc[i]) and fc[i] < 0 \
                        and not pd.isna(ts.iloc[i]):
                    coin_cases.append((r, float(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for r, f, d in coin_cases:
            rows.append({"excess": r - mu, "forecast": f, "day": d})

    cases = pd.DataFrame(rows, columns=["excess", "forecast", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"independent cases (days)": n_days, "cases": n_cases}

    slope = None
    tstat = None
    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        x = cases["forecast"].values.astype(float)
        y = cases["excess"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        sup_val = float(np.mean(-y))
        sup_pass = bool(sup_val > 0)
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            sc = pd.Series(xc * e).groupby(cases["day"].values).sum().values
            G = len(sc)
            if G > 1:
                var_b = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / sxx ** 2
                if var_b > 0:
                    tstat = float(b / np.sqrt(var_b))
            slope = b

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "day-clustered t of slope", "value": tstat} if tstat is not None else None),
            "threshold": thr}
    support = {"name": "mean of minus excess 20-bar return > 0", "value": sup_val, "passed": sup_pass}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 independent cases (days) on the grid (%d)." % n_days
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed on the cases."
    elif slope > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the mean of minus the excess return is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming slope (t >= 2) whose supporting check fails is inconclusive."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: deeper slips are followed by better excess returns."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
