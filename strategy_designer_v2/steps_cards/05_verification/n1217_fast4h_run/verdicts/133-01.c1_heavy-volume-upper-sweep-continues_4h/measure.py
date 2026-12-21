import numpy as np
import pandas as pd


def measure(bars):
    H = 3          # horizon in bars
    BAND = 2.0     # minimum rise of the forecast that counts as a bet
    N_PRIOR = 6    # sweep look-back (bars before the current one)
    MIN_CASES = 100
    MIN_DAYS = 80

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}  # (coin, window) -> dataframe with situation flag

    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True).copy()
            high = pd.to_numeric(df["high"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            # highest high of the previous 6 bars, current bar excluded, inside the window only
            prior_high = high.shift(1).rolling(N_PRIOR, min_periods=N_PRIOR).max()
            sit = (high > prior_high) & (close < prior_high)
            sit = sit.fillna(False).astype(bool)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            df["_sit"] = sit.values
            df["_fc"] = fc.values
            df["_close"] = close.values
            prepared[(coin, win)] = df

            active = fc != 0
            n_active += int(active.sum())
            # expected side: long (the outcome is a rise)
            n_agree += int((active & sit & (fc > 0)).sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {
                "name": "mean 3-bar excess return after sweep-bar bets",
                "value": None,
                "statistic": None,
                "threshold": "confirm: mean > 0 with t >= 2 (and upper half above lower half); reject: mean < 0 with t <= -2",
            },
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "The forecast is never non-zero, so no case of the plan could be observed.",
            "reading": "none",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {
                "name": "mean 3-bar excess return after sweep-bar bets",
                "value": None,
                "statistic": None,
                "threshold": "confirm: mean > 0 with t >= 2 (and upper half above lower half); reject: mean < 0 with t <= -2",
            },
            "supporting_check": None,
            "counts": None,
            "decided_by": (
                "Only %.1f%% of the bars with a non-zero forecast are long sweep bars (high above the prior 6-bar "
                "high, close below it), under the 90%% the plan's Fidelity requires." % (100 * agreement)
            ),
            "reading": "none",
        }

    # ---------- 2. coin's normal 3-bar drift (holding the coin) ----------
    coin_rets = {}
    for (coin, win), df in prepared.items():
        c = df["_close"].values
        n = len(c)
        pos = np.arange(0, n - H, H)
        if len(pos) == 0:
            continue
        r = c[pos + H] / c[pos] - 1.0
        r = r[np.isfinite(r)]
        coin_rets.setdefault(coin, []).extend(r.tolist())
    coin_mean = {k: (float(np.mean(v)) if len(v) else np.nan) for k, v in coin_rets.items()}

    # ---------- 3. cases ----------
    cases = []  # (excess, forecast, day)
    for (coin, win), df in prepared.items():
        fc = df["_fc"].values
        sit = df["_sit"].values
        c = df["_close"].values
        ts = pd.to_datetime(df["timestamp"], utc=True)
        n = len(df)

        # bets on the long side: rise of at least BAND from the lowest long level since the last bet
        ref = 0.0
        bet = np.zeros(n, dtype=bool)
        for i in range(n):
            f = fc[i]
            if not np.isfinite(f) or f <= 0:
                ref = 0.0
                continue
            if f - ref >= BAND:
                bet[i] = True
                ref = f
            else:
                ref = min(ref, f)

        used_cells = set()
        for i in range(n):
            if not (bet[i] and sit[i]):
                continue
            cell = i // H
            if cell in used_cells:
                continue
            used_cells.add(cell)
            if i + H >= n:
                continue
            r = c[i + H] / c[i] - 1.0
            m = coin_mean.get(coin, np.nan)
            if not (np.isfinite(r) and np.isfinite(m)):
                continue
            cases.append((r - m, float(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))

    n_cases = len(cases)
    days = sorted(set(d for _, _, d in cases))
    n_days = len(days)

    threshold_txt = (
        "confirm: mean excess > 0 with day-clustered t >= 2 and upper half above lower half; "
        "reject: mean excess < 0 with t <= -2; else inconclusive; at least 100 cases on 80 days"
    )
    reading = (
        "A case is a long bet in the holding-period sense (forecast up by at least 2 from its lowest long level since "
        "the last bet, from 0 after a flat bar) on a recomputed sweep bar, the first such per 3-bar cell counted from "
        "each window's first row; the t is the mean over a day-clustered standard error (deviations summed per UTC day "
        "of the bar's timestamp, with a G/(G-1) correction); the median split puts forecasts above the median in the "
        "upper half and the rest in the lower half."
    )

    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": "mean 3-bar excess return after sweep-bar bets", "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": {"name": "upper-half minus lower-half mean excess", "value": None, "passed": None},
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "The minimum of 100 cases on 80 distinct days is not reached (0 cases).",
            "reading": reading,
        }

    x = np.array([e for e, _, _ in cases], dtype=float)
    f = np.array([q for _, q, _ in cases], dtype=float)
    d = np.array([dd for _, _, dd in cases])
    mean_x = float(np.mean(x))

    dev = pd.Series(x - mean_x).groupby(d).sum().values
    G = len(dev)
    if G > 1:
        se = np.sqrt(np.sum(dev ** 2) * G / (G - 1)) / n_cases
        t = float(mean_x / se) if se > 0 else float("nan")
    else:
        t = float("nan")

    med = float(np.median(f))
    up = x[f > med]
    lo = x[f <= med]
    if len(up) > 0 and len(lo) > 0:
        diff = float(np.mean(up) - np.mean(lo))
        sup_pass = bool(diff > 0)
    else:
        diff = None
        sup_pass = False

    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The plan's minimum of 100 cases on 80 distinct days is not reached (%d cases on %d days)."
                   % (n_cases, n_days))
    elif not np.isfinite(t):
        status = "inconclusive"
        decided = "The t-statistic cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_x > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean excess return is positive with t >= 2 and the upper half's mean excess is above the lower half's."
    elif mean_x > 0 and t >= 2 and not sup_pass:
        status = "inconclusive"
        decided = "t >= 2 but the upper half's mean excess return is not above the lower half's, which the plan calls inconclusive."
    elif mean_x < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess return is negative with t <= -2: the price falls after sweeps."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "mean 3-bar excess return after sweep-bar bets",
            "value": mean_x,
            "statistic": {"name": "t of the mean, cases of one day summed together",
                          "value": (float(t) if np.isfinite(t) else None)},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "upper-half minus lower-half mean excess (split at median forecast)",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
