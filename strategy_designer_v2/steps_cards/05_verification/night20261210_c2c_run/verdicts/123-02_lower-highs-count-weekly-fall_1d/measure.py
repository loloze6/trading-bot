import numpy as np
import pandas as pd
from scipy import stats

H = 7
PERIOD = 10
LH_COL = "debug_info.components.lower_highs.last_history_value"


def _ols_slope_t(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(x)
    if n < 3:
        return None, None
    xm, ym = x.mean(), y.mean()
    sxx = np.sum((x - xm) ** 2)
    if sxx <= 0:
        return None, None
    b = np.sum((x - xm) * (y - ym)) / sxx
    a = ym - b * xm
    resid = y - a - b * x
    s2 = np.sum(resid ** 2) / (n - 2)
    se = np.sqrt(s2 / sxx) if s2 > 0 else 0.0
    if se == 0:
        return float(b), (float(np.inf) if b > 0 else float(-np.inf) if b < 0 else 0.0)
    return float(b), float(b / se)


def _share_lower_highs(high):
    # share of the last PERIOD bars (t-9..t) whose high is below the prior bar's high
    h = pd.Series(np.asarray(high, dtype=float))
    lower = (h < h.shift(1)).astype(float)
    lower[h.shift(1).isna() | h.isna()] = np.nan
    return lower.rolling(PERIOD, min_periods=PERIOD).mean().values


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            if LH_COL in df.columns:
                raw = pd.to_numeric(df[LH_COL], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            recomputed = _share_lower_highs(df["high"].values)
            share = np.where(np.isnan(raw), recomputed, raw)
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            situ = (~np.isnan(share)) & (share > 0)
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "OLS slope of drift-adjusted 7-day short gain on |forecast|"
    main_thr = "confirm: slope > 0 with t >= 2 over >= 100 cases; reject: slope < 0 with t <= -2 over >= 100 cases"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with at least one "
                           "lower high in the last 10 days, so the config does not do what the Fidelity says"
                           if n_active > 0 else "No bar has a non-zero forecast, so the plan's short position on lower highs never shows"),
            "reading": "The situation is a positive share of lower highs over the last 10 days (the forecast is graded by the count), on the short side.",
        }

    # ---------- 2. criterion ----------
    # coin drift: mean 7-day return (and days-2-to-7 return) over all windows, non-overlapping grid
    drift7 = {}
    drift26 = {}
    cases = []  # (coin, r7, r26, absf)
    for coin, wins in bars.items():
        all7, all26 = [], []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1, c7 = close[i], close[i + 1], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and np.isfinite(c7)) or c0 <= 0 or c1 <= 0:
                    continue
                r7 = c7 / c0 - 1.0
                r26 = c7 / c1 - 1.0
                all7.append(r7)
                all26.append(r26)
                if rt[i] == "falling" and ra[i] == "agitated" and np.isfinite(fc[i]):
                    cases.append((coin, r7, r26, abs(fc[i])))
        if all7:
            drift7[coin] = float(np.mean(all7))
            drift26[coin] = float(np.mean(all26))

    n_cases = len(cases)
    x = np.array([c[3] for c in cases], dtype=float)
    y_main = np.array([-(c[1] - drift7[c[0]]) for c in cases], dtype=float)
    y_sup = np.array([-(c[2] - drift26[c[0]]) for c in cases], dtype=float)

    b_main, t_main = _ols_slope_t(x, y_main) if n_cases > 0 else (None, None)
    b_sup, _ = _ols_slope_t(x, y_sup) if n_cases > 0 else (None, None)
    sup_pass = None if b_sup is None else bool(b_sup > 0)

    counts = {"non-overlapping in-regime cases": n_cases}
    reading = ("Cases are falling-agitated bars at positions 0, 7, 14, ... of each window with a 7-bar return inside "
               "the window, flat in-regime bars included with |forecast| = 0; the coin's drift is its mean 7-day return "
               "on the same grid over all its windows, and the days-2-to-7 slope is drift-adjusted the same way with "
               "the coin's mean close[t+1]-to-close[t+7] return; the t is the ordinary OLS slope t.")

    if n_cases < 100:
        status = "not observable"
        decided = f"Fewer than 100 non-overlapping in-regime cases ({n_cases}), the plan's minimum."
    elif b_main is None or t_main is None:
        status = "inconclusive"
        decided = "The slope cannot be estimated (|forecast| does not vary over the cases), so neither rule is met."
    elif b_main > 0 and t_main >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main slope is positive with t >= 2 over at least 100 cases and the days-2-to-7 slope is above 0."
        else:
            status = "inconclusive"
            decided = "The main slope confirms (t >= 2) but the days-2-to-7 slope is not above 0."
    elif b_main < 0 and t_main <= -2:
        status = "rejected"
        decided = "The main slope is negative with t <= -2 over at least 100 cases."
    else:
        status = "inconclusive"
        decided = "The main slope has |t| < 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": b_main,
            "statistic": None if t_main is None else {"name": "OLS slope t", "value": float(t_main)},
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "slope on drift-adjusted short gain close[t+1] to close[t+7] above 0",
            "value": b_sup,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
