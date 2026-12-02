import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 14
    COMP = "swing_rise"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def raw_values(df):
        """Raw value of the config's component on each bar (NaN where not recorded)."""
        n = len(df)
        if FLAT_COL in df.columns:
            return pd.to_numeric(df[FLAT_COL], errors="coerce").to_numpy(dtype=float)
        out = np.full(n, np.nan)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].tolist()
            for i, v in enumerate(col):
                d = v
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
                            out[i] = float(x) if x is not None else np.nan
                        except Exception:
                            out[i] = np.nan
        return out

    def recomputed(df):
        """The 20-day return over (20-day std of daily returns x sqrt(20)), inside the window only."""
        c = pd.to_numeric(df["close"], errors="coerce").astype(float)
        r = c.pct_change()
        vol = r.rolling(20).std()
        ret20 = c / c.shift(20) - 1.0
        val = ret20 / (vol * np.sqrt(20.0))
        return val.to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = raw_values(df)
            rec = recomputed(df)
            raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            # situation: 20-day swing-scaled return positive; expected side: long
            agree = active & np.isfinite(raw) & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "least-squares slope of 14-bar excess return on forecast (rising profile, forecast > 0, 14-bar grid)"
    threshold = "confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2; else inconclusive"
    reading = ("Profile read as regime_trend == 'rising'; the coin's mean 14-bar return is taken over every "
               "non-overlapping grid cell of all its windows; the slope's t uses a day-clustered standard error "
               "(each day's summed (x - mean x) x residual products, with a G/(G-1) correction); a missing raw "
               "component value is recomputed from closes inside its window; the plan's minimum counts "
               "(100 cases, 50 days) give 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with a positive "
                           "20-day swing-scaled return, as the plan's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin mean 14-bar return over all its windows (non-overlapping grid)
    coin_mean = {}
    grid_data = []  # (coin, day, forecast, fwd, rising)
    for coin, wins in bars.items():
        all_fwd = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array(["unknown"] * len(df))
            n = len(df)
            for i in range(0, n - H, H):
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                fwd = c[i + H] / c[i] - 1.0
                all_fwd.append(fwd)
                grid_data.append((coin, ts.iloc[i].floor("D"), fc[i], fwd, trend[i] == "rising"))
        coin_mean[coin] = float(np.mean(all_fwd)) if all_fwd else np.nan

    rows = [(coin, day, f, fwd - coin_mean[coin]) for coin, day, f, fwd, rising in grid_data
            if rising and np.isfinite(f) and f > 0 and np.isfinite(coin_mean[coin])]
    n_cases = len(rows)
    days = sorted(set(r[1] for r in rows))
    n_days = len(days)
    counts = {"grid cases with forecast > 0": int(n_cases), "distinct days": int(n_days)}

    slope = None
    t_slope = None
    mean_ex = None
    if n_cases >= 3:
        x = np.array([r[2] for r in rows], dtype=float)
        y = np.array([r[3] for r in rows], dtype=float)
        mean_ex = float(np.mean(y))
        xm = x - x.mean()
        sxx = float(np.sum(xm ** 2))
        if sxx > 0:
            b = float(np.sum(xm * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            dkeys = pd.Series([r[1] for r in rows])
            s = pd.Series(xm * e).groupby(dkeys.values).sum().to_numpy()
            G = len(s)
            var = float(np.sum(s ** 2)) / sxx ** 2
            if G > 1:
                var *= G / (G - 1.0)
            se = np.sqrt(var)
            slope = b
            t_slope = float(b / se) if se > 0 else None
    elif n_cases > 0:
        mean_ex = float(np.mean([r[3] for r in rows]))

    sup_pass = None if mean_ex is None else bool(mean_ex > 0)

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = ("Minimum count not reached: %d grid cases with forecast > 0 (needs 100) on %d distinct days "
                   "(needs 50)." % (n_cases, n_days))
    elif slope is None or t_slope is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in the forecast), so neither rule is met."
    elif slope > 0 and t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the mean excess 14-bar return is above 0."
    elif slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope > 0 and t_slope >= 2:
        status = "inconclusive"
        decided = "A positive slope with t >= 2 but a mean excess return <= 0 is inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "slope t (day-clustered)", "value": t_slope},
            "threshold": threshold,
        },
        "supporting_check": {"name": "mean excess 14-bar return of forecast > 0 grid cases > 0",
                             "value": mean_ex, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
