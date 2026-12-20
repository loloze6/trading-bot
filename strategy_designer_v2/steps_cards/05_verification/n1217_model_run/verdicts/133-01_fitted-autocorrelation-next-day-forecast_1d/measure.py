import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.ac_times_move.last_history_value"

    # ---------- 1. Situation check ----------
    # Fidelity: the situation is the 60-day lag-one autocorrelation times the last move.
    # The side is long when that product is positive (the next move follows the last),
    # and short when it is negative (the next move reverses).
    # The component's raw value is that product (corr(-r, next r) * z(-r) = autocorr * z(r)),
    # so a bar of the situation on the expected side has sign(forecast) == sign(raw).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = (pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns
                   else pd.Series(np.nan, index=df.index))
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            agree = active & raw.notna() & (raw != 0) & (np.sign(raw) == np.sign(f))
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "pooled slope of next-day return minus coin mean daily return on forecast"
    threshold = "confirm t >= 2 with the check passing; reject t <= -2; otherwise inconclusive"
    reading = ("A bar's situation and side are read from the sign of the component's raw value, "
               "which is the autocorrelation times the last move, and a missing raw value counts as disagreement; "
               "the slope is ordinary least squares with an intercept and its usual t; "
               "the coin's mean daily return is the mean of all its within-window next-day returns over all windows; "
               "a coin counts towards the minimum if it has at least one bar with a non-zero forecast; "
               "a coin whose slope cannot be computed (fewer than 3 bars, or a constant forecast) counts as not positive.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"bars with a non-zero forecast": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have a forecast sign equal to the sign "
                           "of autocorrelation times last move, which is the side the Fidelity sets."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs_all, ys_all = [], []
    per_coin = {}
    for coin, wins in bars.items():
        # First pass: the coin's mean daily return over all windows.
        rets_all = []
        pieces = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            d = df.sort_values("timestamp") if "timestamp" in df.columns else df
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            nxt = np.full(len(c), np.nan)
            nxt[:-1] = c[1:] / c[:-1] - 1.0
            rets_all.append(nxt[np.isfinite(nxt)])
            pieces.append((f, nxt))
        if not pieces:
            continue
        allr = np.concatenate(rets_all) if rets_all else np.array([])
        if len(allr) == 0:
            continue
        mu = float(np.mean(allr))

        # Second pass: the bars with a non-zero forecast, and their excess next-day returns.
        cx, cy = [], []
        for f, nxt in pieces:
            m = np.isfinite(f) & (f != 0) & np.isfinite(nxt)
            cx.append(f[m])
            cy.append(nxt[m] - mu)
        cx = np.concatenate(cx)
        cy = np.concatenate(cy)
        if len(cx) == 0:
            continue
        per_coin[coin] = (cx, cy)
        xs_all.append(cx)
        ys_all.append(cy)

    n_bars = int(sum(len(v[0]) for v in per_coin.values()))
    n_coins = int(len(per_coin))
    counts = {"bars with a non-zero forecast": n_bars, "coins": n_coins}

    def ols(x, y):
        if len(x) < 3 or np.std(x) == 0:
            return None, None
        r = stats.linregress(x, y)
        t = r.slope / r.stderr if r.stderr and r.stderr > 0 else None
        return float(r.slope), (float(t) if t is not None else None)

    slope, t = (None, None)
    if n_bars > 0:
        slope, t = ols(np.concatenate(xs_all), np.concatenate(ys_all))

    n_pos = 0
    for coin, (cx, cy) in per_coin.items():
        s, _ = ols(cx, cy)
        if s is not None and s > 0:
            n_pos += 1
    check_passed = bool(n_pos >= 7)
    counts["coins with a positive slope"] = int(n_pos)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold}
    support = {"name": "per-coin slope positive in at least 7 of the 12 coins",
               "value": int(n_pos), "passed": check_passed}

    if n_bars < 1000 or n_coins < 8:
        status = "not observable"
        decided = (f"The minimum count is not reached: {n_bars} bars with a non-zero forecast over {n_coins} coins, "
                   "against the plan's minimum of at least 1,000 bars over at least 8 coins.")
    elif t is None:
        status = "inconclusive"
        decided = "The pooled slope's t could not be computed, so neither the confirm rule nor the reject rule is met."
    elif t >= 2 and check_passed:
        status = "confirmed"
        decided = "The pooled slope has t >= 2 and the slope is positive in at least 7 of the 12 coins."
    elif t <= -2:
        status = "rejected"
        decided = "The pooled slope has t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "The pooled slope has t >= 2, but the supporting check fails, which the plan rules inconclusive."
    else:
        status = "inconclusive"
        decided = "The pooled slope's t lies between -2 and 2, which the plan rules inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
