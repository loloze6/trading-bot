import numpy as np
import pandas as pd
from scipy import stats  # noqa: F401  (kept for completeness; t-values are computed directly)


def measure(bars):
    H = 10          # plan horizon, bars
    VOL_N = 20      # usual daily move: 20-day standard deviation of daily returns
    K = 2.0         # fall of 2 or more usual daily moves
    LAG = 2         # the fall happened two bars ago
    MIN_CASES = 30  # plan: fewer than 30 independent cases -> no verdict

    def _cluster_ols(y, X, groups):
        # OLS with standard errors clustered by group (cases of one day taken together)
        y = np.asarray(y, dtype=float)
        X = np.asarray(X, dtype=float)
        n, k = X.shape
        XtX_inv = np.linalg.pinv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        meat = np.zeros((k, k))
        g_arr = np.asarray(groups)
        uniq = pd.unique(g_arr)
        G = len(uniq)
        for g in uniq:
            m = g_arr == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
        if G > 1 and n > k:
            c = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
        else:
            c = 1.0
        V = c * (XtX_inv @ meat @ XtX_inv)
        se = np.sqrt(np.clip(np.diag(V), 0, None))
        t = np.where(se > 0, beta / np.where(se > 0, se, 1.0), np.nan)
        return beta, se, t, G

    total_active = 0
    agree = 0
    cases = []  # dicts: coin, fwd, forecast, day

    for coin, wins in bars.items():
        # coin's mean 10-day return over all its windows, non-overlapping grid 0, H, 2H, ...
        grid_rets = []
        prepared = {}
        for w, df in wins.items():
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            prepared[w] = d
            c = d["close"].astype(float).values
            for i in range(0, len(c) - H, H):
                if c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        coin_mean = float(np.mean(grid_rets)) if len(grid_rets) else np.nan

        for w, d in prepared.items():
            close = d["close"].astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            r = close.pct_change()
            sd_incl = r.rolling(VOL_N, min_periods=VOL_N).std()   # 20 returns up to and including the fall day
            sd_excl = sd_incl.shift(1)                             # 20 returns before the fall day
            fall = ((r <= -K * sd_incl) & sd_incl.notna()) | ((r <= -K * sd_excl) & sd_excl.notna())
            fall_lag = fall.shift(LAG, fill_value=False).astype(bool)
            below = (close < close.shift(LAG)).fillna(False).astype(bool)
            situation = (fall_lag & below).values

            active = fc != 0
            total_active += int(active.sum())
            agree += int((active & situation & (fc < 0)).sum())

            # cases: forecast < 0, first one per coin within any 10 bars (inside the window)
            cvals = close.values
            last_kept = -10**9
            for i in np.where(fc < 0)[0]:
                if i - last_kept < H:
                    continue
                last_kept = i
                if i + H < len(cvals) and cvals[i] > 0 and np.isfinite(cvals[i + H]) and np.isfinite(coin_mean):
                    fwd = cvals[i + H] / cvals[i] - 1.0
                    cases.append({
                        "coin": coin,
                        "excess": fwd - coin_mean,
                        "forecast": float(fc[i]),
                        "day": d["timestamp"].iloc[i].strftime("%Y-%m-%d"),
                    })

    agreement = (agree / total_active) if total_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    reading = ("Situation computed from closes inside each window: a bar holds it when the daily return two bars "
               "earlier is at or below -2 times the 20-day standard deviation of daily returns (counting the fall "
               "day in that window or not) and its close is below that fall day's close; cases are the first bar "
               "with forecast < 0 per coin and window, then the next allowed 10 or more bars later, dropping cases "
               "without a 10-bar forward close in the window; the coin's mean 10-day return is from the "
               "non-overlapping grid of all its windows; the slope and mean t are clustered by UTC day; the "
               "plan's '30 independent cases' minimum is read as 30 such cases and treated as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": total_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars of the plan's "
                           "situation (a fall of 2+ usual daily moves two bars ago, not recovered by today's close)"
                           if total_active > 0 else "The record has no active bar, so the situation cannot be matched."),
            "reading": reading,
        }

    n = len(cases)
    n_days = len(set(c["day"] for c in cases))
    counts = {"independent cases": n, "days": n_days}
    main_name = "slope of 10-day excess return on forecast"
    threshold = "slope t >= +2 confirms (with supporting check); t <= -2 rejects"

    if n < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "mean short-direction excess 10-day return, t >= 2",
                                 "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n} independent cases, fewer than the plan's minimum of 30.",
            "reading": reading,
        }

    y = np.array([c["excess"] for c in cases])
    x = np.array([c["forecast"] for c in cases])
    days = np.array([c["day"] for c in cases])

    slope = None
    slope_t = None
    if np.nanstd(x) > 0:
        beta, se, t, _ = _cluster_ols(y, np.column_stack([np.ones(n), x]), days)
        slope = float(beta[1])
        slope_t = float(t[1]) if np.isfinite(t[1]) else None

    short_ex = -y
    b0, se0, t0, _ = _cluster_ols(short_ex, np.ones((n, 1)), days)
    sup_mean = float(b0[0])
    sup_t = float(t0[0]) if np.isfinite(t0[0]) else None
    sup_pass = bool(sup_mean > 0 and sup_t is not None and sup_t >= 2.0)

    if slope_t is not None and slope_t >= 2.0 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is +2 or more and the supporting check passes."
    elif slope_t is not None and slope_t <= -2.0:
        status = "rejected"
        decided = "The slope's t is -2 or less: deeper slides are followed by smaller falls or by rises."
    elif slope_t is not None and slope_t >= 2.0:
        status = "inconclusive"
        decided = "A confirming slope (t >= +2) whose supporting check fails."
    else:
        status = "inconclusive"
        decided = ("The slope's t lies between -2 and +2." if slope_t is not None
                   else "The slope cannot be estimated (no spread in the forecast), so neither rule is met.")

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, clustered by day", "value": slope_t}
                          if slope_t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean short-direction excess 10-day return, t >= 2 (clustered by day)",
            "value": sup_mean,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
