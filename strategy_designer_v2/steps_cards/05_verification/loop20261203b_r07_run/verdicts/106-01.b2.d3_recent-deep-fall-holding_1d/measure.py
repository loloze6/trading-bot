import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    MIN_CASES = 50
    COMP = "largest_fall"

    # ---------- helpers ----------
    def _get_lhv(df):
        """Raw value of the component (last_history_value), NaN where not recorded."""
        n = len(df)
        out = np.full(n, np.nan)
        flat = "debug_info.components." + COMP + ".last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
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

    def _fall_from_prices(close):
        """Largest one-day fall in percent over the last 10 bars (positive size), NaN when not computable."""
        c = pd.Series(close, dtype=float)
        fall = -(c / c.shift(1) - 1.0) * 100.0
        return fall.rolling(10, min_periods=10).max().to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            lhv = _get_lhv(df)
            fall_px = _fall_from_prices(close)
            active = np.isfinite(fc) & (fc != 0)
            sit_raw = np.isfinite(lhv) & (lhv > 0)
            sit_px = np.isfinite(fall_px) & (fall_px > 0)
            situation = sit_raw | sit_px
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the forecast never takes the long position on a recent largest one-day fall."
                           if n_active == 0 else
                           "Fewer than 90 % of the forecast's active bars are long bars with a real one-day fall in the past 10 days, "
                           "so the config does not trade the plan's situation on its side."),
            "reading": "The situation is a bar with a positive largest one-day fall over the past 10 bars (raw component value or recomputed from closes), expected side long.",
        }

    # ---------- 2. criterion ----------
    # coin mean 10-bar return over all windows (non-overlapping grid of each window)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(close) - H, H):
                a, b = close[i], close[i + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for i in range(0, len(close) - H, H):
                if not (rt[i] == "choppy" and ra[i] == "agitated"):
                    continue
                if not (np.isfinite(fc[i]) and fc[i] > 0):
                    continue
                a, b = close[i], close[i + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                if not np.isfinite(coin_mean.get(coin, np.nan)):
                    continue
                day = ts.iloc[i]
                day = str(day.normalize().date()) if pd.notna(day) else f"{coin}_{w}_{i}"
                rows.append((coin, w, day, float(fc[i]), (b / a - 1.0) - coin_mean[coin]))

    cases = pd.DataFrame(rows, columns=["coin", "window", "day", "forecast", "excess"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "days": n_days}

    reading = ("Situation = positive largest one-day fall over the past 10 bars, side long; cases are in-regime grid bars "
               "(regime_trend choppy and regime_agitation agitated) at positions 0,10,20,... of each window with forecast > 0; "
               "'cases of one day pooled' is read as a slope t with standard errors clustered by calendar day; "
               "terciles are equal-count thirds of the cases sorted by forecast (ties by order); "
               "the plan's 'fewer than 50 grid cases' is applied as the minimum count, giving 'not observable'.")

    main_name = "OLS slope of 10-bar excess return on forecast"
    threshold = "slope t >= 2 confirms (with top-minus-bottom tercile > 0); t <= -2 rejects; 50 grid cases minimum"

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "top minus bottom forecast tercile mean excess return", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_cases} grid cases, fewer than the plan's minimum of 50.",
            "reading": reading,
        }

    x = cases["forecast"].to_numpy(dtype=float)
    y = cases["excess"].to_numpy(dtype=float)
    xm = x - x.mean()
    sxx = float(np.sum(xm ** 2))
    slope = None
    t_slope = None
    if sxx > 0:
        slope = float(np.sum(xm * (y - y.mean())) / sxx)
        intercept = y.mean() - slope * x.mean()
        resid = y - intercept - slope * x
        score = pd.Series(xm * resid).groupby(cases["day"].to_numpy()).sum().to_numpy()
        G = len(score)
        n = len(y)
        if G > 1 and n > 2:
            corr = (G / (G - 1.0)) * ((n - 1.0) / (n - 2.0))
            var = corr * float(np.sum(score ** 2)) / (sxx ** 2)
            if var > 0:
                t_slope = float(slope / np.sqrt(var))

    # terciles
    order = np.argsort(x, kind="mergesort")
    thirds = np.array_split(order, 3)
    bot = y[thirds[0]]
    top = y[thirds[-1]]
    tercile_diff = float(top.mean() - bot.mean()) if len(top) and len(bot) else None
    sup_pass = bool(tercile_diff is not None and tercile_diff > 0)
    counts["bottom tercile cases"] = int(len(bot))
    counts["top tercile cases"] = int(len(top))

    if t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or too few days), which meets neither the confirm nor the reject rule."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = f"The slope's t is {t_slope:.2f} (2 or more) and the top-minus-bottom tercile difference is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = f"The slope's t is {t_slope:.2f} (-2 or less): larger recent falls are followed by smaller excess rises."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = f"The slope's t is {t_slope:.2f} (2 or more) but the tercile difference is at or below 0."
    else:
        status = "inconclusive"
        decided = f"The slope's t is {t_slope:.2f}, between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "slope t, day-clustered", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "top minus bottom forecast tercile mean excess return",
            "value": tercile_diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
