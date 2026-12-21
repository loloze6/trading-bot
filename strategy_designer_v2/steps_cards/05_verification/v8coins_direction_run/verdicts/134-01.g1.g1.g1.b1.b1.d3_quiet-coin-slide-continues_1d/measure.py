import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_CASES = 30
    FALL_LEVEL = -2.0
    EPS = 1e-9

    # ---------- 1. Situation check ----------
    # The plan's situation: the bar two days after a one-day fall of at least 2 usual daily moves.
    # A usual move is the std of the last 20 daily returns, ending on the fall day.
    # The expected side is short: the outcome is a fall.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float)
            ret1 = close / close.shift(1) - 1.0
            vol20 = ret1.rolling(20, min_periods=20).std(ddof=1)
            vs = ret1 / vol20
            fall_lag2 = vs.shift(2)  # value of the fall day, two bars before t
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            computable = fall_lag2.notna() & np.isfinite(fall_lag2)
            mask = active & computable
            n_active += int(mask.sum())
            situ = fall_lag2 <= FALL_LEVEL + EPS
            agree = mask & situ & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = (
        "Situation recomputed from closes inside each window (1-bar return over the 20-bar std, ddof 1, "
        "including the fall day, read 2 bars back, <= -2), active bars whose fall day lacks 20 returns of "
        "in-window history are left out of the agreement; a case is the first short bet (forecast falling "
        "at least 2 points below its least-negative level since the last bet, reset at 0 or a long) in each "
        "10-bar grid cell of a window counted from its first row, its 10-bar return taken inside the window; "
        "the coin's mean 10-bar return is the mean over non-overlapping grid returns of all its windows pooled; "
        "the slope t is the OLS slope over its standard error."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": (
                "Fewer than 90 % of the bars with a non-zero forecast are short bars two days after a one-day "
                "fall of at least 2 usual daily moves, as the plan's Fidelity requires."
                if n_active > 0 else
                "No active bar could be checked against the plan's situation."
            ),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    excess_list = []
    absf_list = []
    for coin, wins in bars.items():
        # coin's normal drift: mean 10-bar return over non-overlapping grid of all windows
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float).values
            n = len(close)
            for p in range(0, n - H, H):
                if p + H < n and np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            prepared.append(d)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for d in prepared:
            close = d["close"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            n = len(close)
            ref = 0.0
            bets = []
            for t in range(n):
                f = fc[t]
                if f >= 0:
                    ref = 0.0
                    continue
                m = -f
                if m - ref >= BAND - EPS:
                    bets.append(t)
                    ref = m
                else:
                    ref = min(ref, m)
            seen_cells = set()
            for t in bets:
                cell = t // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                excess_list.append(-(r - drift))
                absf_list.append(abs(fc[t]))

    n_cases = len(excess_list)
    ex = np.array(excess_list, dtype=float)
    af = np.array(absf_list, dtype=float)

    mean_ex = float(np.mean(ex)) if n_cases > 0 else None
    slope = None
    t_slope = None
    if n_cases >= 3 and np.ptp(af) > 0:
        lr = stats.linregress(af, ex)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    support_passed = (mean_ex > 0) if mean_ex is not None else None

    main = {
        "name": "OLS slope of short-side excess 10-bar return on absolute forecast",
        "value": slope,
        "statistic": {"name": "slope t", "value": t_slope} if t_slope is not None else None,
        "threshold": "confirm if slope t >= 2 (with mean excess > 0); reject if slope t <= -2; at least 30 cases",
    }
    supporting = {
        "name": "mean short-side excess 10-bar return > 0",
        "value": mean_ex,
        "passed": support_passed,
    }
    counts = {"cases": n_cases}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} cases, below the plan's minimum of 30 cases."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the absolute forecast), so neither the confirm nor the reject rule is met."
    elif t_slope >= 2:
        if support_passed:
            status = "confirmed"
            decided = "The slope's t is 2 or more and the mean short-side excess return is above 0, with at least 30 cases."
        else:
            status = "inconclusive"
            decided = "The slope's t is 2 or more but the mean short-side excess return is at or below 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 30 cases."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
