import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.swing_rise.last_history_value"

    def _ts(df):
        return pd.to_datetime(df["timestamp"], utc=True)

    def _in_regime(df):
        tr = df["regime_trend"].astype(str).str.lower() if "regime_trend" in df else pd.Series("", index=df.index)
        ag = df["regime_agitation"].astype(str).str.lower() if "regime_agitation" in df else pd.Series("", index=df.index)
        return ((tr == "rising") & (ag == "calm")).to_numpy()

    def _raw_value(df):
        close = df["close"].astype(float).reset_index(drop=True)
        ret20 = close / close.shift(20) - 1.0
        sd = close.pct_change().rolling(60, min_periods=60).std(ddof=1)
        recomputed = ret20 / (sd * np.sqrt(20.0))
        if RAW in df.columns:
            rec = pd.to_numeric(df[RAW], errors="coerce").reset_index(drop=True)
            return rec.where(rec.notna(), recomputed).to_numpy()
        return recomputed.to_numpy()

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            raw = _raw_value(df)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            situ = np.isfinite(raw) & (raw > 0)
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    main_name = "slope of 10-day excess return (over holding) on forecast, regime bars with forecast > 0, 10-bar grid"
    threshold = "t >= 2 confirms (with supporting check), t <= -2 rejects"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the forecast is never non-zero." if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are bars after a positive 20-day "
                           "swing-scaled rise with a long forecast, as the Fidelity's situation and side require."),
            "reading": "Situation taken as a positive raw 20-day volatility-scaled return with a positive forecast; regime not part of this check.",
        }

    # ---------- 2. main measure ----------
    xs, ys, ds = [], [], []
    for coin, wins in bars.items():
        grid_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            reg = _in_regime(df)
            ts = _ts(df)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                grid_rets.append(r)
                if reg[i] and np.isfinite(fc[i]) and fc[i] > 0:
                    cases.append((fc[i], r, ts.iloc[i].normalize()))
        if not grid_rets:
            continue
        hold = float(np.mean(grid_rets))
        for f, r, d in cases:
            xs.append(float(f))
            ys.append(r - hold)
            ds.append(d)

    n_cases = len(xs)
    n_dates = len(set(ds))
    slope = None
    t = None
    if n_cases >= 3:
        x = np.asarray(xs)
        y = np.asarray(ys)
        xc = x - x.mean()
        sxx = float((xc ** 2).sum())
        if sxx > 0:
            slope = float((xc * (y - y.mean())).sum() / sxx)
            a = y.mean() - slope * x.mean()
            e = y - a - slope * x
            s = pd.Series(xc * e).groupby(pd.Index(ds)).sum().to_numpy()
            G = len(s)
            if G > 1:
                var = (G / (G - 1.0)) * float((s ** 2).sum()) / sxx ** 2
                if var > 0:
                    t = float(slope / np.sqrt(var))

    # ---------- supporting check ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).to_numpy()
            val = pd.to_numeric(df["postRebalance_total_value"], errors="coerce").to_numpy()
            reg = _in_regime(df)
            days = _ts(df).dt.normalize()
            for i in range(len(df) - 1):
                if not reg[i]:
                    continue
                b = val[i + 1] / val[i] - 1.0 if val[i] else np.nan
                h = close[i + 1] / close[i] - 1.0
                if np.isfinite(b) and np.isfinite(h):
                    rows.append((days.iloc[i], b, h))
    sup_val = None
    sup_pass = None
    n_reg_days = 0
    if rows:
        r = pd.DataFrame(rows, columns=["d", "b", "h"]).groupby("d")[["b", "h"]].mean()
        n_reg_days = len(r)
        sup_val = float(r["b"].mean() - r["h"].mean())
        sup_pass = bool(sup_val > 0)

    counts = {"grid cases with forecast > 0": n_cases, "distinct dates": n_dates, "regime days": n_reg_days}

    if n_cases < 40 or n_dates < 20:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} grid cases (need 40) on {n_dates} distinct dates (need 20).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the book beats holding on regime days."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger steady rises are followed by weaker excess returns."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t, date-clustered", "value": t} if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "book minus holding mean daily return on rising-calm days",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Regime = regime_trend 'rising' and regime_agitation 'calm' on the grid bar; holding = the coin's mean "
                    "non-overlapping 10-bar grid return over all its windows; the t uses date-clustered (summed per date) "
                    "residual scores with a G/(G-1) correction; the minimum is read as at least 40 cases and at least 20 "
                    "dates, either shortfall making it not observable; book daily return = postRebalance_total_value "
                    "close-to-close per coin-day, averaged over coins in the regime that day."),
    }
