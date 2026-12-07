import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.er20.last_history_value"
    POST = "debug_info.components.er20.post_pipeline_value"
    MIN_CASES = 30
    MIN_DAYS = 20

    def num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        return np.full(len(df), np.nan)

    def er_from_closes(close, i, period=20):
        if i < period:
            return np.nan
        seg = close[i - period:i + 1]
        denom = np.sum(np.abs(np.diff(seg)))
        if not np.isfinite(denom) or denom == 0:
            return 0.0
        return abs(seg[-1] - seg[0]) / denom

    # ---------- 1. situation check ----------
    # Situation (Fidelity, adapted): the raw 20-day efficiency ratio, used as a graded long size.
    # The situation holds where the ratio is above 0. The side is long (the outcome is a rise).
    # The regime is not part of this check.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = num(df, "forecast")
            raw = num(df, RAW)
            close = num(df, "close")
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                er = raw[i]
                if not np.isfinite(er):
                    er = er_from_closes(close, i)
                if np.isfinite(er) and er > 0 and f > 0:
                    n_agree += 1

    if n_active == 0:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": 0},
            "decided_by": "The book never holds a forecast, so it never takes the long position the plan's situation (a positive 20-day efficiency ratio) calls for.",
            "reading": "With no active bar, the agreement share is undefined and is counted as a failed check.",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of the active bars are long bars with a positive raw 20-day efficiency ratio, as the plan's situation requires.",
            "reading": "The situation is a raw 20-day efficiency ratio above 0 (recomputed from closes where it is not recorded), with the forecast long.",
        }

    # ---------- 2. criterion ----------
    # Each coin's mean 5-bar return over all windows (non-overlapping grid, every bar of the grid).
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = num(df, "close")
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    rets.append(c1 / c0 - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    # Build the cases.
    cases = []
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        for w in sorted(wins.keys(), key=lambda s: str(s)):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = num(df, "close")
            post = num(df, POST)
            raw = num(df, RAW)
            trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array([""] * len(df))
            agit = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else np.array([""] * len(df))
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df) - H, H):
                if trend[i] != "rising" or agit[i] != "calm":
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                if not np.isfinite(coin_mean.get(coin, np.nan)):
                    continue
                exc = (c1 / c0 - 1.0) - coin_mean[coin]
                r20 = np.nan
                if i >= 20 and np.isfinite(close[i - 20]) and close[i - 20] > 0:
                    r20 = close[i] / close[i - 20] - 1.0
                cases.append({
                    "coin": coin,
                    "ts": ts.iloc[i],
                    "day": ts.iloc[i].normalize(),
                    "fc": post[i],
                    "raw": raw[i],
                    "r20": r20,
                    "exc": exc,
                })

    cdf = pd.DataFrame(cases, columns=["coin", "ts", "day", "fc", "raw", "r20", "exc"])
    total_cases = int(len(cdf))

    # Main measure: top third minus bottom third by post_pipeline_value.
    m = cdf.dropna(subset=["fc", "exc"]).copy()
    m = m.sort_values(["fc", "ts", "coin"], kind="mergesort").reset_index(drop=True)
    k = len(m) // 3
    bottom = m.iloc[:k]
    top = m.iloc[len(m) - k:] if k > 0 else m.iloc[0:0]

    n_top, n_bot = int(len(top)), int(len(bottom))
    days_top = int(top["day"].nunique()) if n_top else 0
    days_bot = int(bottom["day"].nunique()) if n_bot else 0

    diff = None
    t = None
    if n_top >= 2 and n_bot >= 2:
        diff = float(top["exc"].mean() - bottom["exc"].mean())
        tt = stats.ttest_ind(top["exc"].to_numpy(), bottom["exc"].to_numpy(), equal_var=False)
        t = float(tt.statistic) if np.isfinite(tt.statistic) else None

    # Supporting check: OLS of excess return on raw ratio and 20-day return.
    s = cdf.dropna(subset=["raw", "r20", "exc"])
    coef = None
    if len(s) >= 4:
        X = np.column_stack([np.ones(len(s)), s["raw"].to_numpy(), s["r20"].to_numpy()])
        y = s["exc"].to_numpy()
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        coef = float(beta[1])
    sup_pass = (coef is not None and coef > 0)

    counts = {
        "cases (rising-calm, non-overlapping 5-bar grid)": total_cases,
        "cases in top third": n_top,
        "cases in bottom third": n_bot,
        "separate days in top third": days_top,
        "separate days in bottom third": days_bot,
        "cases in supporting regression": int(len(s)),
    }

    main = {
        "name": "mean 5-bar excess return, top third minus bottom third by er20 forecast",
        "value": diff,
        "statistic": {"name": "Welch t", "value": t} if t is not None else None,
        "threshold": "confirm: difference > 0 with t >= 2 (and positive ratio coefficient); reject: difference < 0 with t <= -2",
    }
    support = {
        "name": "coefficient of raw ER20 in regression of excess 5-bar return on raw ER20 and 20-day return",
        "value": coef,
        "passed": bool(sup_pass) if coef is not None else None,
    }
    reading = ("Cases are rising-calm bars at positions 0, 5, 10, ... of each window with a 5-bar return inside it, the coin's mean 5-bar return is taken on that grid over all its bars and windows, "
               "the thirds are the lowest and highest floor(n/3) cases by post_pipeline_value (ties ordered by time, then coin), the minimum of 30 cases and 20 separate days applies to each third, "
               "and the 20-day return is close[t]/close[t-20]-1 inside the window (cases without it are left out of the regression only).")

    if n_top < MIN_CASES or n_bot < MIN_CASES or days_top < MIN_DAYS or days_bot < MIN_DAYS or t is None:
        status = "not observable"
        decided = "The plan's minimum of 30 non-overlapping cases in each third, spread over at least 20 separate days, is not reached."
    elif diff > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The top-minus-bottom difference is positive with t >= 2 and the ratio's supporting coefficient is positive."
    elif diff < 0 and t <= -2:
        status = "rejected"
        decided = "The top-minus-bottom difference is negative with t <= -2: straighter climbs are followed by weaker 5-day returns."
    elif diff > 0 and t >= 2 and not sup_pass:
        status = "inconclusive"
        decided = "t >= 2 but the ratio's supporting coefficient is not positive, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The Welch t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
