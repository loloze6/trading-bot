import numpy as np
import pandas as pd

RAW = "debug_info.components.deep_heavy_break.last_history_value"
H = 3
BAND = 2.0
MIN_DAYS = 30
PERIOD = 6


def _sorted(df):
    df = df.copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    return df.sort_values("timestamp").reset_index(drop=True)


def _bets(fc):
    """Long-side bets: a rise of the forecast of at least BAND from its lowest level since the last bet (0 after flat)."""
    out = np.zeros(len(fc), dtype=bool)
    ref = 0.0
    for i, f in enumerate(fc):
        if not np.isfinite(f) or f <= 0:
            ref = 0.0
            continue
        ref = min(ref, f)
        if f - ref >= BAND:
            out[i] = True
            ref = f
    return out


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = _sorted(df)
            frames[(coin, w)] = d
            close = d["close"].astype(float)
            prior_high = d["high"].astype(float).shift(1).rolling(PERIOD, min_periods=PERIOD).max()
            sit_price = close > prior_high
            raw = d[RAW].astype(float) if RAW in d.columns else pd.Series(np.nan, index=d.index)
            # where the prior 6 bars are not in the record, fall back on the recorded raw component (> 0 only on a breakout)
            sit = np.where(prior_high.notna(), sit_price, raw.fillna(0) > 0)
            fc = d["forecast"].astype(float).fillna(0.0).values
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.9

    main_name = "mean unusual 3-bar move per case (long), before costs"
    threshold = "confirm: mean > 0 with t >= 2 over >= 30 distinct days and upper-minus-lower half > 0; reject: mean < 0 with t <= -2 over >= 30 days"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the close clears the "
                           "prior 6 bars' high, as the Fidelity's situation requires."),
            "reading": "The situation is a close above the highest high of the prior 6 bars of the same window, falling back on the recorded raw component being positive where those 6 bars are not in the record.",
        }

    # ---------- 2. criterion ----------
    # coin's normal drift: mean 3-bar return on the non-overlapping grid of all its windows
    grid_rets = {}
    for (coin, w), d in frames.items():
        c = d["close"].astype(float).values
        idx = np.arange(0, len(c) - H, H)
        r = c[idx + H] / c[idx] - 1.0
        grid_rets.setdefault(coin, []).extend(list(r[np.isfinite(r)]))
    drift = {coin: (float(np.mean(v)) if len(v) else np.nan) for coin, v in grid_rets.items()}

    cases = []
    for (coin, w), d in frames.items():
        c = d["close"].astype(float).values
        fc = d["forecast"].astype(float).values
        bets = _bets(fc)
        raw = d[RAW].astype(float).values if RAW in d.columns else np.full(len(d), np.nan)
        seen = set()
        for i in np.where(bets)[0]:
            cell = i // H
            if cell in seen:
                continue
            seen.add(cell)
            if i + H >= len(c):
                continue
            r = c[i + H] / c[i] - 1.0
            if not np.isfinite(r) or not np.isfinite(drift.get(coin, np.nan)):
                continue
            cases.append({
                "u": r - drift[coin],
                "day": d["timestamp"].iloc[i].strftime("%Y-%m-%d"),
                "raw": raw[i],
            })

    n_cases = len(cases)
    days = sorted(set(x["day"] for x in cases))
    n_days = len(days)

    mean_u = None
    t = None
    if n_cases > 0:
        u = np.array([x["u"] for x in cases])
        mean_u = float(u.mean())
        if n_days >= 2:
            dev = u - mean_u
            s = pd.Series(dev).groupby([x["day"] for x in cases]).sum().values
            se = np.sqrt(n_days / (n_days - 1) * np.sum(s ** 2)) / n_cases
            t = float(mean_u / se) if se > 0 else None

    # supporting check
    diff = None
    sc_passed = None
    rv = [(x["raw"], x["u"]) for x in cases if np.isfinite(x["raw"])]
    if len(rv) >= 2:
        raws = np.array([a for a, _ in rv])
        us = np.array([b for _, b in rv])
        med = np.median(raws)
        up = us[raws > med]
        lo = us[raws <= med]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())
            sc_passed = bool(diff > 0)

    counts = {"cases": n_cases, "distinct days with cases": n_days}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than 30 distinct days with cases ({n_days}), the plan's minimum."
    elif t is None or mean_u is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t >= 2 and sc_passed is True:
        status = "confirmed"
        decided = "The mean unusual move is above 0 with t >= 2 over at least 30 days, and the upper half beats the lower half."
    elif mean_u < 0 and t <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2 over at least 30 days."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 while the upper half of the raw component does not beat the lower half (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": ({"name": "t on per-day summed deviations", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean unusual move, upper minus lower half of raw component at signal bar",
            "value": diff,
            "passed": sc_passed,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first long bet (forecast rise >= 2 from its lowest level since the last bet, reset to 0 when flat) "
                    "in each 3-bar grid cell counted from each window's first row, with the forecast-day taken as the signal bar's UTC date; "
                    "the median split puts raw values above the median in the upper half and the rest in the lower half; "
                    "the t uses the clustered standard error sqrt(D/(D-1) * sum of squared per-day summed deviations) / number of cases."),
    }
