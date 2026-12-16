import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.down_volume_shift.last_history_value"

    def _raw_from_prices(df):
        # Fallback: up-day share of the last 10 days' volume minus that share over the 20 days before.
        c = df["close"].astype(float).values
        v = df["volume"].astype(float).values
        n = len(df)
        up = np.zeros(n, dtype=bool)
        up[1:] = c[1:] > c[:-1]
        upv = np.where(up, v, 0.0)
        out = np.full(n, np.nan)
        for t in range(n):
            if t - 29 < 1:
                continue
            a0, a1 = t - 9, t + 1
            b0, b1 = t - 29, t - 9
            va, vb = v[a0:a1].sum(), v[b0:b1].sum()
            if va <= 0 or vb <= 0:
                continue
            out[t] = upv[a0:a1].sum() / va - upv[b0:b1].sum() / vb
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(df), np.nan)
            if np.isnan(raw).any():
                fb = None
                for i in np.where(np.isnan(raw))[0]:
                    if np.isfinite(fc[i]) and fc[i] != 0:
                        if fb is None:
                            fb = _raw_from_prices(df)
                        raw[i] = fb[i]
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            # situation: volume shifted toward down days (raw up-day share change < 0); side: long
            ok = active & np.isfinite(raw) & (raw < 0) & (fc > 0)
            n_agree += int(ok.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 5-bar forward excess return over holding on the forecast, in-regime grid bars"
    threshold = "confirm if day-clustered t >= 2 and supporting check passes; reject if t <= -2"
    reading = ("Situation = raw up-day volume share change < 0 with forecast > 0 on active bars; grid = rows 0,5,10,... "
               "of each window with a 5-bar forward return inside the window; holding = coin's mean non-overlapping "
               "5-bar return over all its windows; slope from OLS with intercept, t from day-clustered "
               "(sum of x-deviation*residual per UTC day) standard error with G/(G-1) correction; "
               "supporting check on in-regime grid bars with forecast > 0; plan's minimum counts unmet -> not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are long bars where volume shifted toward "
                           "down days (raw up-day share change < 0)" if n_active > 0 else
                           "The forecast is never nonzero, so the config never takes the plan's situation"),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        hold_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                hold_rets.append(r)
                if tr[i] == "rising" and ag[i] == "calm" and np.isfinite(fc[i]):
                    coin_rows.append((ts.iloc[i].normalize(), r, fc[i]))
        if len(hold_rets) == 0:
            continue
        hold = float(np.mean(hold_rets))
        for d, r, f in coin_rows:
            rows.append((d, r - hold, f))

    n_cases = len(rows)
    n_pos = int(sum(1 for _, _, f in rows if f > 0))
    counts = {"non-overlapping in-regime grid cases": n_cases, "in-regime grid cases with forecast > 0": n_pos}

    slope = None
    tval = None
    n_days = None
    sup_val = None
    sup_pass = None

    if n_cases >= 2:
        d = pd.DataFrame(rows, columns=["day", "y", "x"])
        x = d["x"].values
        y = d["y"].values
        xm = x - x.mean()
        sxx = float((xm ** 2).sum())
        if sxx > 0:
            b = float((xm * (y - y.mean())).sum() / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            sc = pd.Series(xm * e).groupby(d["day"].values).sum().values
            G = len(sc)
            n_days = int(G)
            if G > 1:
                var = (G / (G - 1)) * float((sc ** 2).sum()) / sxx ** 2
                if var > 0:
                    tval = float(b / np.sqrt(var))
            slope = b
        pos = d["y"].values[d["x"].values > 0]
        if len(pos) > 0:
            sup_val = float(np.mean(pos))
            sup_pass = bool(sup_val > 0)
    if n_days is not None:
        counts["days of the cases"] = n_days

    main = {"name": main_name, "value": slope,
            "statistic": None if tval is None else {"name": "OLS slope t, day-clustered", "value": tval},
            "threshold": threshold}
    sup = {"name": "mean 5-bar excess return over holding, grid bars with forecast > 0",
           "value": sup_val, "passed": sup_pass}

    if n_cases < 100 or n_pos < 40:
        status = "not observable"
        decided = ("Minimum counts not reached: %d in-regime grid cases (need 100), %d with forecast > 0 (need 40)."
                   % (n_cases, n_pos))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast or residuals), so neither rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return on forecast > 0 grid bars is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
