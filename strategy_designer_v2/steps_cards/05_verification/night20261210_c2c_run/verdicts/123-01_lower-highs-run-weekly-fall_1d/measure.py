import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 7
    RUN_COL = "debug_info.components.lower_highs_run.last_history_value"
    MAX_BARS = 30

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    def run_from_prices(high):
        h = num(high).to_numpy(dtype=float)
        out = np.zeros(len(h))
        for i in range(1, len(h)):
            if np.isfinite(h[i]) and np.isfinite(h[i - 1]) and h[i] < h[i - 1]:
                out[i] = min(out[i - 1] + 1, MAX_BARS)
            else:
                out[i] = 0.0
        return out

    # ---------- prepare per coin/window frames ----------
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            d = df.reset_index(drop=True).copy()
            for c in ("close", "high", "forecast"):
                d[c] = num(d[c])
            rec = num(d[RUN_COL]) if RUN_COL in d.columns else pd.Series(np.nan, index=d.index)
            recomputed = pd.Series(run_from_prices(d["high"]), index=d.index)
            d["_run"] = rec.where(rec.notna(), recomputed)
            d["_in_regime"] = (d["regime_trend"].astype(str) == "falling") & \
                              (d["regime_agitation"].astype(str) == "agitated")
            prepared[coin][w] = d

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in prepared.items():
        for w, d in wins.items():
            fc = d["forecast"]
            active = fc.notna() & (fc != 0)
            situation = d["_in_regime"] & (d["_run"] >= 1) & (fc < 0)
            n_active += int(active.sum())
            n_agree += int((active & situation).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "pooled OLS slope of 7-bar excess return (vs holding) on run of lower highs, falling agitated grid bars"
    main_thr = "confirm: slope < 0 with t <= -2 (and supporting slope < 0); reject: slope > 0 with t >= +2"
    sup_name = "pooled OLS slope of excess return close[t+1]->close[t+7] on run length"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"grid cases in the regime": None, "cases with a run of 2 or more": None},
            "decided_by": ("No bar has a non-zero forecast, so the config never takes the plan's short on runs of lower highs in the falling agitated regime."
                           if agreement is None else
                           f"Only {agreement:.3f} of active bars are short bars in the falling agitated regime with today's high below yesterday's (run >= 1), below the 90 % required."),
            "reading": "The situation is a falling agitated bar (record's regime columns) with a run of lower highs of at least 1 (recorded raw value, recomputed from highs where not recorded), on the short side.",
        }

    # ---------- 2. criterion ----------
    # Holding: coin's mean 7-bar return (and mean close[t+1]->close[t+7] return) over all windows, on the grid.
    rows = []
    for coin, wins in prepared.items():
        hold7, hold16 = [], []
        coin_rows = []
        for w, d in wins.items():
            c = d["close"].to_numpy(dtype=float)
            n = len(c)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                r7 = c[i + H] / c[i] - 1.0
                r16 = c[i + H] / c[i + 1] - 1.0
                if np.isfinite(r7):
                    hold7.append(r7)
                if np.isfinite(r16):
                    hold16.append(r16)
                if bool(d["_in_regime"].iloc[i]):
                    coin_rows.append((float(d["_run"].iloc[i]), r7, r16))
        m7 = np.mean(hold7) if hold7 else np.nan
        m16 = np.mean(hold16) if hold16 else np.nan
        for run, r7, r16 in coin_rows:
            rows.append((run, r7 - m7, r16 - m16))

    arr = np.array(rows, dtype=float) if rows else np.zeros((0, 3))
    ok_main = np.isfinite(arr[:, 0]) & np.isfinite(arr[:, 1]) if len(arr) else np.array([], dtype=bool)
    x = arr[ok_main, 0] if len(arr) else np.array([])
    y = arr[ok_main, 1] if len(arr) else np.array([])
    n_cases = int(len(x))
    n_run2 = int(np.sum(x >= 2)) if n_cases else 0

    def ols(xv, yv):
        if len(xv) < 3 or np.var(xv) == 0:
            return None, None
        res = stats.linregress(xv, yv)
        t = res.slope / res.stderr if res.stderr and res.stderr > 0 else None
        return float(res.slope), (float(t) if t is not None and np.isfinite(t) else None)

    slope, t = ols(x, y)

    ok_sup = np.isfinite(arr[:, 0]) & np.isfinite(arr[:, 2]) if len(arr) else np.array([], dtype=bool)
    sslope, _ = ols(arr[ok_sup, 0], arr[ok_sup, 2]) if len(arr) else (None, None)
    sup_pass = None if sslope is None else bool(sslope < 0)

    counts = {"grid cases in the regime": n_cases, "cases with a run of 2 or more": n_run2}

    if n_cases < 100:
        status = "not observable"
        decided = f"Fewer than 100 grid cases in the regime ({n_cases})."
    elif n_run2 < 30:
        status = "not observable"
        decided = f"Fewer than 30 cases with a run of 2 or more ({n_run2})."
    elif slope is None or t is None:
        status = "inconclusive"
        decided = "The main slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope < 0 and t <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "The main slope is negative with t <= -2 and the supporting slope (close[t+1] to close[t+7]) is below 0."
        else:
            status = "inconclusive"
            decided = "A confirming main slope (t <= -2) whose supporting check fails (slope from close[t+1] to close[t+7] not below 0)."
    elif slope > 0 and t >= 2:
        status = "rejected"
        decided = "The main slope is positive with t >= +2: longer runs of lower highs are followed by more rise than holding."
    else:
        status = "inconclusive"
        decided = "The main t is between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t", "value": t} if t is not None else None,
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": sslope, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Grid bars are positions 0, 7, 14, ... of each window whose regime_trend is falling and regime_agitation agitated and which have a close 7 bars ahead in the same window; "
                    "the run is the recorded raw value, recomputed from the window's highs (capped at 30) where not recorded; holding is the coin's mean of the same return (7-bar, and close[t+1] to close[t+7] for the supporting check) over all grid bars of all its windows; "
                    "the t is the ordinary least-squares t of the slope on the pooled cases."),
    }
