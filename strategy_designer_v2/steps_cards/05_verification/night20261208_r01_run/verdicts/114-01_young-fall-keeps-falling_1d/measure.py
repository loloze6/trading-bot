import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 20
    MIN_CASES = 100
    T_THR = 2.0
    FA_RAW = "debug_info.components.fall_age.last_history_value"
    FA_PP = "debug_info.components.fall_age.post_pipeline_value"
    OF_PP = "debug_info.components.offset.post_pipeline_value"

    reading = ("Situation = bars where the recorded raw age (fall_age) is negative, meaning the close is below its "
               "200-day mean; the expected side is the sign of the rebuilt centred forecast "
               "(fall_age after transforms + offset after transforms) / 2: short when younger than usual, long when "
               "older, and bars within 0.5 point of zero count as agreeing; the regime is left out of this check; "
               "cases are grid bars 0, 20, 40, ... of each window with regime_trend 'falling', forecast not 0 and a "
               "20-bar forward return inside the window; the coin's mean 20-bar return is taken over all its windows' "
               "grid bars; the slope's t is an OLS slope t with standard errors clustered by UTC day "
               "(cases on the same day have their score contributions summed), with a G/(G-1)*(n-1)/(n-2) "
               "small-sample correction.")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            active = fc != 0
            if not active.any():
                continue
            raw = pd.to_numeric(df[FA_RAW], errors="coerce").values if FA_RAW in df.columns else np.full(len(df), np.nan)
            fpp = pd.to_numeric(df[FA_PP], errors="coerce").values if FA_PP in df.columns else np.full(len(df), np.nan)
            opp = pd.to_numeric(df[OF_PP], errors="coerce").values if OF_PP in df.columns else np.full(len(df), np.nan)
            situation = np.isfinite(raw) & (raw < 0)
            expected = np.clip((fpp + opp) / 2.0, -20, 20)
            exp_ok = np.isfinite(expected)
            side_ok = exp_ok & ((np.sign(expected) == np.sign(fc)) | (np.abs(expected) < 0.5))
            n_active += int(active.sum())
            n_agree += int((active & situation & side_ok).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90

    main_name = "slope of the 20-bar excess return on the forecast (falling-regime grid cases)"
    threshold = "confirm: slope > 0 with t >= 2 on >= 100 cases; reject: slope < 0 with t <= -2 on >= 100 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "grid cases in the falling regime": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are bars where the close is below its "
                           "200-day mean with the forecast on the side the centred age gives (short when younger "
                           "than usual, long when older)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, forecast, ret)
    coin_rets = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            days = ts.dt.floor("D").astype(str).values
            n = len(df)
            for i in range(0, n, HORIZON):
                j = i + HORIZON
                if j >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[j]) and close[i] > 0):
                    continue
                r = close[j] / close[i] - 1.0
                allr.append(r)
                if rt[i] == "falling" and np.isfinite(fc[i]) and fc[i] != 0:
                    cases.append((coin, days[i], float(fc[i]), float(r)))
        coin_rets[coin] = float(np.mean(allr)) if allr else np.nan

    rows = [(d, f, r - coin_rets[c]) for (c, d, f, r) in cases if np.isfinite(coin_rets.get(c, np.nan))]
    n_cases = len(rows)
    n_days = len(set(d for d, _, _ in rows))
    counts = {"grid cases in the falling regime": int(n_cases), "days": int(n_days), "active bars": int(n_active)}

    slope = None
    tval = None
    if n_cases >= 3:
        days_arr = np.array([d for d, _, _ in rows])
        x = np.array([f for _, f, _ in rows], dtype=float)
        y = np.array([e for _, _, e in rows], dtype=float)
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ (X.T @ y)
            e = y - X @ beta
            meat = np.zeros((2, 2))
            uniq = np.unique(days_arr)
            for d in uniq:
                m = days_arr == d
                s = X[m].T @ e[m]
                meat += np.outer(s, s)
            G = len(uniq)
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0)) if G > 1 and n_cases > 2 else 1.0
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, clustered by day", "value": tval} if tval is not None else None),
            "threshold": threshold}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases in the falling regime, fewer than the plan's minimum of 100."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed on the cases, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= T_THR:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 on at least 100 cases (younger falling states are followed by lower excess returns)."
    elif slope < 0 and tval <= -T_THR:
        status = "rejected"
        decided = "The slope is negative with t <= -2 on at least 100 cases (young falling states fall less than old ones)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 on at least 100 cases."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
