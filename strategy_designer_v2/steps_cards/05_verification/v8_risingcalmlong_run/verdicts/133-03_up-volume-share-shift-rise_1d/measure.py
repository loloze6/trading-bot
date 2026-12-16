import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.upvol_shift.last_history_value"
    PERIOD, BASE = 10, 20

    def recompute_raw(df):
        # UpDayVolumeShareComponent "change": share of volume on up-close days over the last 10 bars
        # minus the same share over the 20 bars before them (within the window only).
        c = df["close"].astype(float).values
        v = df["volume"].astype(float).values
        up = np.zeros(len(c), dtype=bool)
        up[1:] = c[1:] > c[:-1]
        upv = np.where(up, v, 0.0)
        out = np.full(len(c), np.nan)
        for t in range(len(c)):
            s0 = t - PERIOD - BASE + 1
            if s0 < 1:
                continue
            r_v = v[t - PERIOD + 1:t + 1].sum()
            b_v = v[s0:t - PERIOD + 1].sum()
            if r_v <= 0 or b_v <= 0:
                continue
            out[t] = upv[t - PERIOD + 1:t + 1].sum() / r_v - upv[s0:t - PERIOD + 1].sum() / b_v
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
                rec = recompute_raw(df)
                raw = np.where(np.isnan(raw), rec, raw)
            active = np.nan_to_num(fc, nan=0.0) != 0
            n_active += int(active.sum())
            agree = active & (fc > 0) & (raw > 0)
            n_agree += int(np.nansum(agree))
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 5-bar forward excess return on forecast, in-regime grid bars"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"
    reading = ("Grid = rows 0,5,10,... of each window with close[t+5] inside the window; the coin's mean is the mean "
               "of its grid 5-bar returns over all windows (all regimes); the slope is OLS with intercept and its t uses "
               "day-clustered (CR1) standard errors so same-day cases count as one; the situation check counts an active "
               "bar as agreeing when forecast > 0 and the raw up-volume-share change > 0 (regime left to the regime "
               "columns); unmet minimum counts give 'not observable' per the workflow rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"in-regime grid cases": None, "in-regime grid cases with forecast above 0": None},
            "decided_by": ("Fewer than 90% of active bars are long bars with a grown up-day volume share "
                           "(agreement %s)." % (None if agreement is None else round(agreement, 4))),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for t in range(0, len(df) - H, H):
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                inreg = (str(df.at[t, "regime_trend"]) == "rising") and (str(df.at[t, "regime_agitation"]) == "calm")
                coin_rows.append((r, fc[t], inreg, ts.iloc[t].normalize()))
        if not coin_rows:
            continue
        mean_r = float(np.mean([x[0] for x in coin_rows]))
        for r, f, inreg, day in coin_rows:
            if inreg and np.isfinite(f):
                rows.append((r - mean_r, f, day))

    n_cases = len(rows)
    n_pos = int(sum(1 for x in rows if x[1] > 0))
    counts = {"in-regime grid cases": n_cases, "in-regime grid cases with forecast above 0": n_pos}

    slope = None
    tstat = None
    if n_cases >= 3:
        y = np.array([x[0] for x in rows], dtype=float)
        f = np.array([x[1] for x in rows], dtype=float)
        days = np.array([x[2] for x in rows])
        X = np.column_stack([np.ones(n_cases), f])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            slope = float(beta[1])
            meat = np.zeros((2, 2))
            uniq = pd.unique(days)
            G = len(uniq)
            idx = pd.Series(np.arange(n_cases)).groupby(pd.Series(days)).indices
            for g, ii in idx.items():
                s = X[ii].T @ e[ii]
                meat += np.outer(s, s)
            if G > 1 and n_cases > 2:
                corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
                V = corr * XtX_inv @ meat @ XtX_inv
                se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
                tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    main = {"name": main_name, "value": slope,
            "statistic": None if tstat is None else {"name": "slope t (day-clustered)", "value": tstat},
            "threshold": threshold}

    if n_cases < 150 or n_pos < 60:
        status = "not observable"
        decided = ("Minimum counts not reached: %d in-regime grid cases (need 150), %d with forecast above 0 (need 60)."
                   % (n_cases, n_pos))
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 (confirm rule)."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
