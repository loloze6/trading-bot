import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.scaled_rise_10d.last_history_value"

    def _raw_values(df):
        close = df["close"].astype(float)
        raw = df[RAW].astype(float) if RAW in df.columns else pd.Series(np.nan, index=df.index)
        # Recompute from prices where the component was not recorded (inside the window only).
        r10 = close / close.shift(10) - 1.0
        sd = close.pct_change().rolling(20).std() * np.sqrt(10.0)
        recomputed = r10 / sd.replace(0.0, np.nan)
        return raw.where(raw.notna(), recomputed)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_values(df)
            active = fc.notna() & (fc != 0)
            situation_long = raw.notna() & (raw > 0)
            agree = active & situation_long & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "OLS slope of excess 5-bar forward return on forecast (rising calm, forecast > 0, 5-bar grid)"
    threshold_txt = "confirm if slope t >= 2 and top-third mean excess > 0; reject if slope t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars with a positive "
                          "swing-scaled 10-day rise, as the plan's Fidelity situation requires.",
            "reading": "Situation taken as raw scaled_rise_10d value > 0 (recomputed from closes where not recorded) "
                       "with a positive forecast.",
        }

    # ---------- 2. Criterion ----------
    # Coin's mean 5-bar return over all windows (non-overlapping grid, all grid bars).
    coin_mean = {}
    grid_rows = []
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            n = len(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                ret = c1 / c0 - 1.0
                all_rets.append(ret)
                grid_rows.append({
                    "coin": coin, "ret": ret, "fc": fc[i],
                    "day": ts.iloc[i].normalize(),
                    "regime_ok": (rt[i] == "rising") and (ra[i] == "calm"),
                })
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    g = pd.DataFrame(grid_rows)
    if len(g) > 0:
        g["excess"] = g["ret"] - g["coin"].map(coin_mean)
        cases = g[g["regime_ok"] & g["fc"].notna() & (g["fc"] > 0) & g["excess"].notna()].copy()
    else:
        cases = pd.DataFrame(columns=["coin", "ret", "fc", "day", "regime_ok", "excess"])

    n_cases = int(len(cases))
    if n_cases > 0:
        q = float(np.quantile(cases["fc"].values, 2.0 / 3.0))
        top = cases[cases["fc"] >= q]
    else:
        top = cases
    n_top = int(len(top))
    top_mean = float(top["excess"].mean()) if n_top > 0 else None

    slope = None
    t_val = None
    n_days = 0
    if n_cases >= 3:
        x = cases["fc"].values.astype(float)
        y = cases["excess"].values.astype(float)
        xm, ym = x.mean(), y.mean()
        dx = x - xm
        sxx = float(np.sum(dx * dx))
        if sxx > 0:
            b = float(np.sum(dx * (y - ym)) / sxx)
            a = ym - b * xm
            e = y - a - b * x
            score = pd.Series(dx * e).groupby(cases["day"].values).sum()
            G = len(score)
            n_days = int(G)
            if G > 1:
                var_b = float(np.sum(score.values ** 2)) / (sxx ** 2) * (G / (G - 1.0))
                if var_b > 0:
                    t_val = float(b / np.sqrt(var_b))
            slope = b
    else:
        n_days = int(cases["day"].nunique()) if n_cases > 0 else 0

    support_passed = (top_mean is not None) and (top_mean > 0)
    counts = {
        "grid cases with forecast above 0": n_cases,
        "cases in the top third": n_top,
        "days of the cases": n_days,
    }

    if n_cases < 100:
        status = "not observable"
        decided = f"Fewer than 100 grid cases with forecast above 0 in the rising calm regime ({n_cases})."
    elif n_top < 30:
        status = "not observable"
        decided = f"Fewer than 30 cases in the top third of the forecast ({n_top})."
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and support_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third mean excess return is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-third mean excess return is not above 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_val is None else {"name": "slope t, residual scores summed per day (day-clustered)", "value": t_val},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "mean excess 5-bar return over top third of forecast > 0",
            "value": top_mean,
            "passed": bool(support_passed) if top_mean is not None else None,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": "The top third is the cases with forecast at or above the 2/3 quantile of the cases' forecasts, the coin's "
                   "mean 5-bar return is taken over every grid bar of all its windows, and the slope's t sums each day's "
                   "(x - mean x) x residual products before squaring (day-clustered, with a G/(G-1) correction).",
    }
