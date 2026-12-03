import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    THR = 1.1547
    TOL = 1e-6
    COMP = "push"

    def _get_comp_value(df):
        """Raw value of the 'push' component (last_history_value) where recorded, else NaN."""
        n = len(df)
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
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

    def _recompute_vsr(close):
        """3-bar return / (30-bar std of daily returns * sqrt 3), inside one window only."""
        c = pd.Series(close, dtype=float)
        r1 = c.pct_change()
        r3 = c / c.shift(H) - 1.0
        sd = r1.rolling(30, min_periods=30).std()
        return (r3 / (sd * np.sqrt(H))).to_numpy(dtype=float)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- per-coin baseline (holding the coin) ----------
    coin_grid_returns = {}
    cases = []  # (coin, day, fwd, forecast)

    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)

            rec = _get_comp_value(df)
            recomp = _recompute_vsr(close)
            vsr = np.where(np.isfinite(rec), rec, recomp)

            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            ok = active & np.isfinite(vsr) & (vsr >= THR - TOL) & (fc > 0)
            n_agree += int(ok.sum())

            # non-overlapping grid: positions 0, H, 2H, ... with t+H inside window
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                fwd = c1 / c0 - 1.0
                allr.append(fwd)
                if np.isfinite(fc[t]) and fc[t] > 0:
                    cases.append((coin, ts.iloc[t].floor("D"), fwd, float(fc[t])))
        coin_grid_returns[coin] = allr

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean excess 3-bar forward return over holding the coin, on forecast > 0 grid cases"
    thr_words = "confirm: mean > 0 with day-pooled t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading = ("Situation taken as the push component's raw value (3-day return over 30-day std x sqrt 3) >= 1.1547 "
               "on the long side, read from last_history_value and recomputed from closes only where not recorded; "
               "the coin's mean 3-bar return is taken on the same non-overlapping grid over all its windows; "
               "the day-pooled t sums the cases' deviations per UTC day with a G/(G-1) correction; "
               "the plan's 30 case-days minimum is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement) if agreement is not None else None,
                                "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars with the swing-scaled "
                           "3-day rise >= 1.1547 that the Fidelity situation names."),
            "reading": reading,
        }

    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_grid_returns.items()}

    rows = []
    for coin, day, fwd, f in cases:
        m = coin_mean.get(coin, np.nan)
        if np.isfinite(m) and np.isfinite(fwd):
            rows.append((day, fwd - m, f))
    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)

    counts = {"independent case-days": int(n_days), "cases": int(n_cases)}

    mean_ex = None
    t = None
    slope = None
    if n_cases > 0:
        ex = np.array([r[1] for r in rows], dtype=float)
        fcs = np.array([r[2] for r in rows], dtype=float)
        mean_ex = float(ex.mean())
        if n_days >= 2:
            dev = pd.Series(ex - mean_ex, index=[r[0] for r in rows])
            per_day = dev.groupby(level=0).sum().to_numpy(dtype=float)
            G = len(per_day)
            var = (G / (G - 1.0)) * np.sum(per_day ** 2) / (n_cases ** 2)
            if var > 0:
                t = float(mean_ex / np.sqrt(var))
        if n_cases >= 2 and np.var(fcs) > 0:
            xc = fcs - fcs.mean()
            slope = float(np.sum(xc * (ex - ex.mean())) / np.sum(xc ** 2))

    slope_pass = None if slope is None else bool(slope > 0)

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than the plan's 30 independent case-days (%d) were observed." % n_days
    elif mean_ex is None or t is None:
        status = "inconclusive"
        decided = "The mean excess return or its day-pooled t could not be computed: any other result is inconclusive."
    elif mean_ex > 0 and t >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean excess return is above 0 with t >= 2 and the slope on the forecast is above 0."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess return is below 0 with t <= -2."
    elif mean_ex > 0 and t >= 2:
        status = "inconclusive"
        decided = "A confirming mean excess return with a slope at or below 0 (or undefined) is inconclusive."
    else:
        status = "inconclusive"
        decided = "The day-pooled t lies between -2 and 2: any other result is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t is None else {"name": "t of the mean, cases pooled by day", "value": t},
            "threshold": thr_words,
        },
        "supporting_check": {"name": "least-squares slope of excess 3-bar return on forecast",
                             "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
