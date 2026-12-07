import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.up_share.last_history_value"
    MIN_GRID = 100
    MIN_POS = 30

    # ---------- 1. Situation check: up-close share over 20 days > 0.5, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float)
            diff = close.diff()
            up = (diff > 0).astype(float).where(diff.notna())
            recomputed = up.rolling(20, min_periods=20).mean() - 0.5
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            n_active += int(active.sum())
            agree = active & (fc > 0) & (raw > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed_sit = True if agreement is None else bool(agreement >= 0.9)

    main_name = "slope of 10-day forward return (minus coin mean) on forecast, in-regime 10-bar grid, pooled"
    threshold = "confirm: slope t >= 2 with supporting check passing; reject: slope t <= -2"

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars where more than half of the last 20 closes were up, so the forecast does not follow the plan's situation and side.",
            "reading": "The situation is a positive centred 20-day up-close share (raw value > 0, recomputed from closes where not recorded) with a positive forecast; the regime is not part of this check.",
        }

    # ---------- 2. Main measure ----------
    def in_regime(d):
        return (d["regime_trend"].astype(str) == "rising") & (d["regime_agitation"].astype(str) == "calm")

    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's mean 10-day return over all windows (non-overlapping grid, all bars)
        all_r = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float).values
            n = len(d)
            grid = np.arange(0, n, H)
            grid = grid[grid + H < n]
            r = close[grid + H] / close[grid] - 1.0
            all_r.extend(list(r[np.isfinite(r)]))
            prepared.append((d, grid, r))
        if len(all_r) == 0:
            continue
        mu = float(np.mean(all_r))
        for d, grid, r in prepared:
            reg = in_regime(d).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            for i, g in enumerate(grid):
                if reg[g] and np.isfinite(fc[g]) and np.isfinite(r[i]):
                    xs.append(float(fc[g]))
                    ys.append(float(r[i] - mu))

    x = np.array(xs)
    y = np.array(ys)
    n_grid = int(len(x))
    n_pos = int((x > 0).sum()) if n_grid else 0

    slope = None
    tstat = None
    if n_grid >= 3:
        xm = x.mean()
        sxx = float(((x - xm) ** 2).sum())
        if sxx > 0:
            slope = float(((x - xm) * (y - y.mean())).sum() / sxx)
            intercept = y.mean() - slope * xm
            resid = y - intercept - slope * x
            s2 = float((resid ** 2).sum() / (n_grid - 2))
            se = np.sqrt(s2 / sxx)
            tstat = float(slope / se) if se > 0 else None

    # ---------- 3. Supporting check: book Sharpe vs holding Sharpe on regime days ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float)
            nxt = close.shift(-1) / close - 1.0
            pos = pd.to_numeric(d["postRebalance_current_allocation"], errors="coerce")
            reg = in_regime(d)
            day = pd.to_datetime(d["timestamp"], utc=True).dt.floor("D")
            sub = pd.DataFrame({"day": day, "coin": coin, "book": pos * nxt, "hold": nxt})[reg.values]
            sub = sub.dropna(subset=["book", "hold"])
            rows.append(sub)

    book_sh = hold_sh = None
    sup_val = None
    sup_pass = None
    if rows:
        allr = pd.concat(rows, ignore_index=True)
        if len(allr) > 0:
            daily = allr.groupby("day")[["book", "hold"]].mean().sort_index()
            if len(daily) >= 2:
                def sharpe(s):
                    sd = s.std(ddof=1)
                    return float(s.mean() / sd * np.sqrt(365)) if sd > 0 else None
                book_sh = sharpe(daily["book"])
                hold_sh = sharpe(daily["hold"])
                if book_sh is not None and hold_sh is not None:
                    sup_val = book_sh - hold_sh
                    sup_pass = bool(book_sh > hold_sh)
                else:
                    sup_pass = False
    if sup_pass is None:
        sup_pass = False

    # ---------- 4. Decision ----------
    if n_grid < MIN_GRID or n_pos < MIN_POS:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_grid} in-regime grid cases (needs 100) "
                   f"and {n_pos} with a forecast above 0 (needs 30).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the book's in-regime Sharpe exceeds holding's: the confirm rule."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: the reject rule."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails: inconclusive by the plan's rule."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2: inconclusive by the plan's rule."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if tstat is None else {"name": "OLS slope t", "value": tstat},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "book Sharpe minus holding Sharpe on regime days, before costs",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {
            "grid cases in the regime": n_grid,
            "grid cases with a forecast above 0": n_pos,
        },
        "decided_by": decided,
        "reading": ("The regime is bars with regime_trend 'rising' and regime_agitation 'calm'. The grid is positions 0, 10, 20 of each window "
                    "with a full 10-bar forward return, kept when in regime. The coin's mean 10-day return is taken on the same grid over all "
                    "its windows and all its bars. The slope's t is the ordinary least-squares t of the pooled regression with an intercept. "
                    "The supporting check compares Sharpes of daily means over in-regime coin-days of position x next-close return "
                    "against the coin's next-close return."),
    }
