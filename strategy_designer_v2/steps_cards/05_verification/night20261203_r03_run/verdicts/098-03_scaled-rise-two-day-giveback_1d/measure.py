import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.scaled_rise.last_history_value"
    PPV = "debug_info.components.scaled_rise.post_pipeline_value"
    H = 2

    def _ts(df):
        return pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

    def _recompute_raw(close):
        # day's return over the mean absolute daily return of the last 30 days (current day included)
        r = close / close.shift(1) - 1.0
        base = r.abs().rolling(30, min_periods=30).mean()
        out = r / base
        out[base == 0] = np.nan
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rec = _recompute_raw(close)
            raw = raw.where(raw.notna(), rec)
            active = fc != 0
            situation = raw > 0  # a rising day: positive scaled return
            agree = active & situation & (fc < 0)  # expected side: short
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    threshold_txt = ("confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; "
                     "otherwise inconclusive; minimum 100 grid bars of nonzero forecast on at least 30 distinct days")
    main_name = ("slope of 2-day forward excess return (over normal 2-day drift) on post_pipeline_value, "
                 "rising calm bars, non-overlapping 2-bar grid")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars on a rising day, short": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are rising days (positive scaled "
                           "return) held short, as the plan's Fidelity requires."
                           if n_active > 0 else
                           "The record has no bar with a nonzero forecast, so the plan's short-on-rising-day situation never shows in the book."),
            "reading": "Situation = raw scaled return > 0 (recomputed from closes where not recorded), expected side short; regime not part of the check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        # normal 2-day drift: mean of non-overlapping 2-bar returns over all windows of the coin
        drift_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            grid = np.arange(0, n, H)
            fwd = np.full(len(grid), np.nan)
            ok = grid + H < n
            fwd[ok] = close[grid[ok] + H] / close[grid[ok]] - 1.0
            drift_rets.extend([x for x in fwd if np.isfinite(x)])
            per_win.append((df, grid, fwd))
        if len(drift_rets) == 0:
            continue
        drift = float(np.mean(drift_rets))
        for df, grid, fwd in per_win:
            ts = _ts(df).to_numpy()
            trend = df["regime_trend"].astype(str).to_numpy()
            agit = df["regime_agitation"].astype(str).to_numpy()
            if PPV in df.columns:
                ppv = pd.to_numeric(df[PPV], errors="coerce").to_numpy(dtype=float)
            else:
                ppv = np.full(len(df), np.nan)
            for k, i in enumerate(grid):
                if not (trend[i] == "rising" and agit[i] == "calm"):
                    continue
                if not np.isfinite(fwd[k]) or not np.isfinite(ppv[i]):
                    continue
                day = pd.Timestamp(ts[i]).tz_convert("UTC").normalize() if pd.Timestamp(ts[i]).tzinfo else pd.Timestamp(ts[i]).normalize()
                rows.append((day, float(ppv[i]), float(fwd[k] - drift)))

    if rows:
        S = pd.DataFrame(rows, columns=["day", "x", "y"])
    else:
        S = pd.DataFrame(columns=["day", "x", "y"])

    nz = S[S["x"] != 0] if len(S) else S
    n_nz = int(len(nz))
    n_days_nz = int(nz["day"].nunique()) if n_nz else 0
    counts = {
        "grid bars of nonzero forecast": n_nz,
        "distinct days of those bars": n_days_nz,
        "rising calm grid bars in the regression": int(len(S)),
        "distinct days in the regression": int(S["day"].nunique()) if len(S) else 0,
    }
    reading = ("Normal 2-day drift = the coin's mean non-overlapping 2-bar return over all its windows and regimes; "
               "grid bars missing post_pipeline_value are left out; the slope's t uses day-clustered standard errors "
               "(CR1, G/(G-1)); 'nonzero forecast' means nonzero post_pipeline_value on the regression's grid bars.")

    slope = None
    tval = None
    if len(S) >= 3 and S["x"].var() > 0:
        x = S["x"].to_numpy(float)
        y = S["y"].to_numpy(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc * xc))
        slope = float(np.sum(xc * (y - y.mean())) / sxx)
        a = y.mean() - slope * x.mean()
        e = y - a - slope * x
        score = pd.Series(xc * e).groupby(S["day"].to_numpy()).sum().to_numpy()
        G = len(score)
        if G > 1:
            var = (G / (G - 1)) * float(np.sum(score ** 2)) / sxx ** 2
            if var > 0:
                tval = float(slope / np.sqrt(var))

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, day-clustered", "value": tval} if tval is not None else None),
            "threshold": threshold_txt}

    if n_nz < 100 or n_days_nz < 30:
        status = "not observable"
        decided = (f"The plan's minimum is not reached: {n_nz} grid bars of nonzero forecast (minimum 100) "
                   f"on {n_days_nz} distinct days (minimum 30).")
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "Confirm rule met: the slope is positive with t >= 2."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule met: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
