import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall_prior_decline"
    H = 3
    MIN_CASES = 100

    def _raw_series(df):
        """Raw component value (last_history_value) per bar; NaN where not recorded."""
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").astype(float)
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                val = np.nan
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
                            val = float(x) if x is not None else np.nan
                        except Exception:
                            val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _raw_series(df)
            r1 = close / close.shift(1) - 1.0  # inside the window only
            fall = r1 < 0
            # situation: a one-day fall whose scaled, amplified value (the raw component) is positive.
            # On the window's first bar the previous close is not in the window: the raw value alone decides.
            raw_pos = raw > 0
            fall_known = r1.notna()
            situ = np.where(fall_known, fall & raw_pos, raw_pos)
            situ = pd.Series(situ, index=df.index).astype(bool)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars: the config never takes the plan's long position on a one-day fall."
                           if n_active == 0 else
                           "Fewer than 90 % of the bars with a non-zero forecast are one-day-fall bars with a positive "
                           "scaled-fall-times-prior-decline value and a long forecast, as the plan's Fidelity requires."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                ret = c1 / c0 - 1.0
                coin_grid_rets.append(ret)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((ret, float(fc[i]), ts.iloc[i].floor("D")))
        if not coin_grid_rets:
            continue
        drift = float(np.mean(coin_grid_rets))
        for ret, f, day in coin_cases:
            rows.append({"coin": coin, "excess": ret - drift, "forecast": f, "day": day})

    cases = pd.DataFrame(rows, columns=["coin", "excess", "forecast", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    slope = None
    t_slope = None
    mean_ex = None
    if n_cases >= 2:
        x = cases["forecast"].values.astype(float)
        y = cases["excess"].values.astype(float)
        mean_ex = float(np.mean(y))
        xm = x - x.mean()
        sxx = float(np.sum(xm ** 2))
        if sxx > 0:
            b = float(np.sum(xm * (y - y.mean())) / sxx)
            a = float(y.mean() - b * x.mean())
            e = y - a - b * x
            score = pd.Series(xm * e).groupby(cases["day"].values).sum().values
            G = len(score)
            if G > 1:
                var_b = (G / (G - 1.0)) * float(np.sum(score ** 2)) / (sxx ** 2)
                if var_b > 0:
                    t_slope = float(b / np.sqrt(var_b))
            slope = b
    elif n_cases == 1:
        mean_ex = float(cases["excess"].iloc[0])

    support_pass = None if mean_ex is None else bool(mean_ex > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 100 cases (grid bars with forecast > 0): %d, so the data cannot show the idea." % n_cases
    elif slope is None or t_slope is None or not np.isfinite(t_slope):
        status = "inconclusive"
        decided = "The slope's t could not be computed, which meets neither the confirm nor the reject rule."
    elif slope > 0 and t_slope >= 2 and support_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the mean excess 3-day return of the cases is above 0."
    elif slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope > 0 and t_slope >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the mean excess return of the cases is not above 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": "slope of excess 3-day return on forecast, grid bars with forecast > 0",
            "value": slope,
            "statistic": {"name": "slope t, cases of one day summed together", "value": t_slope}
            if t_slope is not None else None,
            "threshold": "confirm: slope > 0 with t >= 2 (and mean excess > 0); reject: slope < 0 with t <= -2",
        },
        "supporting_check": {
            "name": "mean excess 3-day return of the cases above 0",
            "value": mean_ex,
            "passed": support_pass,
        },
        "counts": {"cases (grid bars with forecast > 0)": n_cases, "days": n_days},
        "decided_by": decided,
        "reading": ("Cases are grid bars (positions 0, 3, 6, ... of each window) with forecast > 0 and a close 3 bars "
                    "later in the same window, the coin's mean 3-day return is the mean over all its windows' grid bars, "
                    "the slope's t is a by-day clustered OLS sandwich (residual-times-centred-forecast summed per UTC day, "
                    "with a G/(G-1) factor), and the plan's 'fewer than 100 cases' minimum is reported as not observable."),
    }
