import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "stretch"

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                return None
        return None

    def _raw_stretch(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        out = pd.Series(np.nan, index=df.index)
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse(v)
                x = np.nan
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and c.get("last_history_value") is not None:
                        try:
                            x = float(c.get("last_history_value"))
                        except Exception:
                            x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = _raw_stretch(df)
            # fallback where not recorded: the sign of the stretch is the sign of close - SMA20
            sma = close.rolling(20, min_periods=20).mean()
            fb = np.sign(close - sma)
            side = np.sign(raw)
            side = side.where(raw.notna(), fb)
            act = fc.notna() & (fc != 0)
            for i in np.where(act.values)[0]:
                s = side.iloc[i]
                if pd.isna(s):
                    continue
                n_active += 1
                if s != 0 and np.sign(fc.iloc[i]) == s:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "slope of the drift-adjusted 10-bar forward return on the forecast"
    thr = "confirm: slope > 0 with t >= 2 and both sides carry; reject: slope < 0 with t <= -2; otherwise inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("fewer than 90% of the active bars are long above the 20-day SMA / short below it "
                           "(the stretch's sign), as the plan's Fidelity requires"
                           if n_active > 0 else "no active bar with a known stretch could be checked"),
            "reading": "The side was taken as the sign of the recorded raw stretch (close vs its 20-day SMA), recomputed from closes where not recorded; the choppy calm regime was not part of this check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_all = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_all.append(r)
                f = fc[i]
                if np.isfinite(f) and f != 0:
                    day = ts.iloc[i].floor("D") if not pd.isna(ts.iloc[i]) else None
                    coin_cases.append((r, float(f), str(day)))
        if len(coin_all) == 0:
            continue
        mu = float(np.mean(coin_all))
        for r, f, d in coin_cases:
            rows.append((r - mu, f, d))

    n_cases = len(rows)
    y = np.array([r[0] for r in rows], dtype=float)
    f = np.array([r[1] for r in rows], dtype=float)
    days = np.array([r[2] for r in rows])
    n_long = int((f > 0).sum())
    n_short = int((f < 0).sum())
    counts = {"grid cases with a nonzero forecast": n_cases,
              "long cases": n_long, "short cases": n_short,
              "days": int(len(np.unique(days))) if n_cases else 0}

    reading = ("Grid = bars 0,10,20,... of each window with the 10-bar return inside the window; the coin's mean "
               "10-bar return is the mean over that grid in all its windows; the slope is OLS with intercept and its "
               "t uses standard errors clustered by UTC day (with the usual G/(G-1)*(n-1)/(n-2) correction); each "
               "side's carry is its mean drift-adjusted return (sign-flipped for shorts) above 0; too few cases "
               "gives 'not observable'.")

    slope = None
    tval = None
    long_carry = None
    short_carry = None
    if n_cases >= 3 and np.var(f) > 0:
        X = np.column_stack([np.ones(n_cases), f])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        meat = np.zeros((2, 2))
        uniq = np.unique(days)
        for d in uniq:
            m = days == d
            g = X[m].T @ e[m]
            meat += np.outer(g, g)
        G = len(uniq)
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0)) if G > 1 else np.nan
        V = corr * XtX_inv @ meat @ XtX_inv
        se = np.sqrt(V[1, 1]) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None
    if n_long > 0:
        long_carry = float(np.mean(y[f > 0]))
    if n_short > 0:
        short_carry = float(np.mean(-y[f < 0]))
    both = (long_carry is not None and long_carry > 0 and short_carry is not None and short_carry > 0)
    sup_val = min(long_carry, short_carry) if (long_carry is not None and short_carry is not None) else None

    main = {"name": main_name, "value": slope,
            "statistic": {"name": "OLS slope t, clustered by day", "value": tval} if tval is not None else None,
            "threshold": thr}
    sup = {"name": "carry on both sides (smaller of long mean and sign-flipped short mean of drift-adjusted return)",
           "value": sup_val, "passed": bool(both) if sup_val is not None else None}

    if n_cases < 200 or n_long < 50 or n_short < 50:
        status = "not observable"
        decided = ("The plan's minimum of 200 grid cases with a nonzero forecast, including 50 on each side, is not "
                   "reached (%d cases, %d long, %d short)." % (n_cases, n_long, n_short))
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2 and both:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and both sides show the carry."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: stretches revert toward the average."
    elif slope > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the carry shows on one side only (or neither)."
    else:
        status = "inconclusive"
        decided = "The slope has |t| < 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
