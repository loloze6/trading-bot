import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    RAW = "debug_info.components.range_widening.last_history_value"

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------------- 1. Situation check ----------------
    # Situation (Fidelity): the 3-day mean high-low range against the 20-day mean high-low range has widened
    # (ratio - 1 > 0). Side: a rise -> long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = _num(df["forecast"]) if "forecast" in df.columns else pd.Series(np.nan, index=df.index)
            high = _num(df["high"])
            low = _num(df["low"])
            rng = (high - low).abs()
            recomputed = rng.rolling(3, min_periods=3).mean() / rng.rolling(20, min_periods=20).mean() - 1.0
            if RAW in df.columns:
                raw = _num(df[RAW])
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 2-bar excess return (vs coin's mean 2-bar return) on forecast, in-regime grid cells"
    threshold = "confirm if slope t >= 2 and supporting difference > 0; reject if slope t <= -2; otherwise inconclusive"
    sup_name = "mean excess return of cells with forecast > 0 minus cells with forecast 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the forecast never takes a position, so the plan's long position on a widened range is absent."
                           if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars on which the 3-day mean range exceeds the 20-day mean range."),
            "reading": "The situation is a positive raw range-widening value (recomputed from high-low when not recorded) with a positive forecast; the regime is not part of this check.",
        }

    # ---------------- 2. Criterion ----------------
    fcs, excess = [], []
    for coin, wins in bars.items():
        rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = _num(df["close"]).values
            n = len(df)
            pos = np.arange(0, n, H)
            pos = pos[pos + H < n]
            if len(pos) == 0:
                continue
            ret = close[pos + H] / close[pos] - 1.0
            rt = df["regime_trend"].astype(str).values[pos]
            ra = df["regime_agitation"].astype(str).values[pos]
            fc = _num(df["forecast"]).values[pos]
            rows.append(pd.DataFrame({"ret": ret, "rt": rt, "ra": ra, "fc": fc}))
        if not rows:
            continue
        cdf = pd.concat(rows, ignore_index=True)
        cdf = cdf[np.isfinite(cdf["ret"])]
        if len(cdf) == 0:
            continue
        hold = cdf["ret"].mean()
        sel = cdf[(cdf["rt"] == "choppy") & (cdf["ra"] == "calm") & np.isfinite(cdf["fc"])]
        fcs.extend(sel["fc"].tolist())
        excess.extend((sel["ret"] - hold).tolist())

    fcs = np.asarray(fcs, dtype=float)
    excess = np.asarray(excess, dtype=float)
    n_cells = int(len(fcs))
    n_pos = int((fcs > 0).sum())
    n_zero = int((fcs == 0).sum())

    slope = None
    t = None
    if n_cells >= 3 and np.ptp(fcs) > 0:
        lr = stats.linregress(fcs, excess)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    diff = None
    if n_pos > 0 and n_zero > 0:
        diff = float(excess[fcs > 0].mean() - excess[fcs == 0].mean())
    sup_passed = None if diff is None else bool(diff > 0)

    counts = {"in-regime grid cells": n_cells, "in-regime grid cells with forecast > 0": n_pos,
              "in-regime grid cells with forecast 0": n_zero}

    if n_cells < 100:
        status = "not observable"
        decided = f"Fewer than 100 in-regime grid cells in total ({n_cells})."
    elif n_pos < 30:
        status = "not observable"
        decided = f"Fewer than 30 in-regime grid cells with forecast > 0 ({n_pos})."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no spread in the forecast), so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_passed is True:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting difference is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting difference is at or below 0 (or cannot be computed)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if t is None else {"name": "OLS slope t", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": ("All coins in the record are used (not only the plan's instrument list), the grid is positions 0,2,4,... of each window with "
                    "'holding' the coin's mean 2-bar return on that grid over all its windows (all regimes), and the plan's minimum-count "
                    "shortfalls are reported as 'not observable' as the workflow requires."),
    }
