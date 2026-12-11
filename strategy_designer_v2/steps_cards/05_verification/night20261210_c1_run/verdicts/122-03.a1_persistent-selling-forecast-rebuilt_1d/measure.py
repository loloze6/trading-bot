import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.down_share.last_history_value"

    def _recompute_raw(close, period=20):
        # share of up closes over the last `period` bars minus 0.5, inside the window only
        c = pd.Series(np.asarray(close, dtype=float))
        up = (c.diff() > 0).astype(float)
        up[c.diff().isna()] = np.nan
        share = up.rolling(period, min_periods=period).mean()
        return (share - 0.5).to_numpy()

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
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(df), np.nan)
            rec = _recompute_raw(close)
            raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & np.isfinite(raw) & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 1.0
    passed = bool(agreement >= 0.9)
    situation_check = {"agreement": float(agreement), "passed": passed}

    main_name = "slope t of 10-bar excess return regressed on forecast (falling regime, forecast < 0, day-clustered)"
    threshold = "confirm if t >= +2 with mean short excess > 0; reject if t <= -2; else inconclusive; minimum 100 cases on 60 distinct days"
    reading = ("The situation is the raw up-close share minus 0.5 below 0 (down days the majority) with a short forecast, "
               "recomputed from closes where the raw value is not recorded, the regime being left to code; "
               "'cases on the same day summed together' is read as a regression t with residual-score contributions summed per UTC day (day-clustered standard error); "
               "the coin's mean 10-bar return is taken over every grid bar of all its windows; "
               "'fewer than 100 cases on fewer than 60 distinct days' is read as two minimum counts, either one unmet giving not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars with down days the majority "
                           "of the past 20 closes, as the plan's situation requires."),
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
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array(["unknown"] * len(df))
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if trend[i] == "falling" and np.isfinite(fc[i]) and fc[i] < 0 and not pd.isna(ts.iloc[i]):
                    coin_cases.append((r, float(fc[i]), ts.iloc[i].floor("D")))
        if coin_rets:
            mu = float(np.mean(coin_rets))
            for r, f, d in coin_cases:
                rows.append((r - mu, f, d))

    n_cases = len(rows)
    days = sorted(set(d for _, _, d in rows))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    slope = None
    t = None
    mean_short = None
    if n_cases >= 3:
        y = np.array([r[0] for r in rows], dtype=float)
        x = np.array([r[1] for r in rows], dtype=float)
        d = pd.Series([r[2] for r in rows])
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        mean_short = float(np.mean(-y))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = float(y.mean() - b * x.mean())
            e = y - a - b * x
            sc = pd.Series(xc * e).groupby(d.values).sum().to_numpy()
            G = len(sc)
            var_b = float(np.sum(sc ** 2)) / sxx ** 2
            if G > 1:
                var_b *= G / (G - 1)
            slope = b
            if var_b > 0 and np.isfinite(var_b):
                t = float(b / np.sqrt(var_b))
    elif n_cases > 0:
        y = np.array([r[0] for r in rows], dtype=float)
        mean_short = float(np.mean(-y))

    sup_pass = None if mean_short is None else bool(mean_short > 0)
    supporting = {"name": "mean excess return in the short direction", "value": mean_short, "passed": sup_pass}
    main = {
        "name": main_name,
        "value": slope,
        "statistic": None if t is None else {"name": "OLS slope t, day-clustered", "value": float(t)},
        "threshold": threshold,
    }

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = f"The plan's minimum is not reached: {n_cases} cases (minimum 100) on {n_days} distinct days (minimum 60)."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or zero variance), so it meets neither the confirm nor the reject rule."
    elif t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope's t is +2 or more and the mean short-direction excess return is above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope's t is +2 or more but the supporting check (mean short-direction excess return above 0) fails (inconclusive rule)."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: more down days are followed by a relatively higher return (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and +2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
