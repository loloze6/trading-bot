import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    CID = "recent_fall_share"
    MIN_POS_CASES = 100

    def _parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                return json.loads(x)
            except Exception:
                try:
                    return ast.literal_eval(x)
                except Exception:
                    return None
        return None

    def get_raw(df):
        flat = f"debug_info.components.{CID}.last_history_value"
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for x in df["debug_info.components"].values:
                d = _parse(x)
                v = np.nan
                if isinstance(d, dict):
                    c = d.get(CID)
                    if isinstance(c, dict):
                        v = c.get("last_history_value", np.nan)
                try:
                    v = float(v)
                except Exception:
                    v = np.nan
                vals.append(v)
            raw = pd.Series(vals, index=df.index, dtype=float)
        else:
            raw = pd.Series(np.nan, index=df.index, dtype=float)
        # Fallback where the component is not recorded: recompute from the window's closes.
        c = df["close"].astype(float)
        hi = c.rolling(60, min_periods=1).max()
        fall = hi - c
        recent = (c.shift(3) - c).clip(lower=0)
        share = pd.Series(np.where(fall > 0, np.minimum(recent / fall.replace(0, np.nan), 1.0), 0.0),
                          index=df.index).fillna(0.0)
        return raw.where(raw.notna(), share)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = get_raw(df)
            active = f != 0
            agree = active & (raw > 0) & (f > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)
    main_name = "OLS slope of 5-bar excess return on forecast (regime grid cases)"
    threshold = "slope > 0 with t >= 2 confirms (with supporting check); slope < 0 with t <= -2 rejects"
    reading = ("The regression pools all regime grid cases of all coins (forecast 0 included), the excess is over the "
               "coin's mean 5-bar return on the non-overlapping grid of all its windows, regime bars are "
               "regime_trend == 'falling' and regime_agitation == 'agitated', the supporting check's book is the "
               "position held x the coin's next-close return (before costs) on regime coin-days, and the plan's "
               "100-case minimum is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the share of the "
                           "current 60-day leg down that came in the last 3 days is above 0."),
            "reading": reading,
        }

    # ---------- 2. main measure ----------
    xs, ys = [], []
    n_pos = 0
    n_cases = 0
    day_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            reg = ((df["regime_trend"].astype(str) == "falling") &
                   (df["regime_agitation"].astype(str) == "agitated")).values
            n = len(df)
            for i in range(0, n, H):
                if i + H < n and c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    r = c[i + H] / c[i] - 1.0
                    grid_rets.append(r)
                    if reg[i]:
                        cases.append((f[i], r))
            # supporting check data
            alloc = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(n - 1):
                if not reg[i]:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + 1]) and c[i] > 0):
                    continue
                cr = c[i + 1] / c[i] - 1.0
                a = alloc[i] if np.isfinite(alloc[i]) else np.nan
                if not np.isfinite(a):
                    continue
                day_rows.append((ts.iloc[i].floor("D"), coin, a * cr, cr))
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for fv, r in cases:
            xs.append(float(fv))
            ys.append(r - mu)
            n_cases += 1
            if fv > 0:
                n_pos += 1

    slope = None
    tval = None
    if len(xs) >= 3 and np.std(xs) > 0:
        lr = stats.linregress(np.array(xs), np.array(ys))
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    # ---------- supporting check ----------
    sup_val = None
    sup_pass = None
    if day_rows:
        d = pd.DataFrame(day_rows, columns=["day", "coin", "book", "hold"])
        daily = d.groupby("day")[["book", "hold"]].mean().sort_index()

        def sharpe(x):
            x = x.dropna()
            if len(x) < 2:
                return None
            s = x.std(ddof=1)
            if not np.isfinite(s) or s == 0:
                return None
            return float(x.mean() / s * np.sqrt(365))

        sb = sharpe(daily["book"])
        sh = sharpe(daily["hold"])
        if sb is not None and sh is not None:
            sup_val = sb - sh
            sup_pass = bool(sup_val > 0)
        elif sb is None and sh is not None:
            sup_val = None
            sup_pass = False

    counts = {"grid cases with a forecast above 0": n_pos, "regime grid cases": n_cases}
    stat = {"name": "OLS slope t", "value": tval} if tval is not None else None
    supporting = {"name": "regime-day book Sharpe minus holding Sharpe, before costs",
                  "value": sup_val, "passed": sup_pass}

    if n_pos < MIN_POS_CASES:
        status = "not observable"
        decided = (f"Only {n_pos} grid cases with a forecast above 0, below the plan's minimum of "
                   f"{MIN_POS_CASES}.")
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails: a confirming slope with a failed check is inconclusive."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {"name": main_name, "value": slope, "statistic": stat, "threshold": threshold},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
