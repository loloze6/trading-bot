import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    LHV = "debug_info.components.low_close_width.last_history_value"

    # ---------- 1. Situation check: wide day (range > 20-day mean range), long side ----------
    n_active = 0
    n_agree = 0
    n_active_uncheckable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            rng = (pd.to_numeric(df["high"], errors="coerce") - pd.to_numeric(df["low"], errors="coerce"))
            mean20 = rng.rolling(20, min_periods=20).mean()
            wide = (rng / mean20 - 1.0) > 0.0
            computable = mean20.notna().values
            raw = pd.to_numeric(df[LHV], errors="coerce") if LHV in df.columns else pd.Series(np.nan, index=df.index)
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                if not computable[i]:
                    n_active_uncheckable += 1
                    continue
                n_active += 1
                # raw component must be recorded (strategy regime active) and side long
                if bool(wide.iloc[i]) and fc[i] > 0 and pd.notna(raw.iloc[i]):
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = (agreement is not None) and (agreement >= 0.9)

    reading = ("Wide day is recomputed from prices as the day's high-low range above the rolling 20-bar mean range "
               "including the day (short 1 within long 20), active bars in a window's first 19 rows (no 20-bar history "
               "in the record) are left out of the check; cases are grid bars (positions 0,2,4,... per window) with "
               "forecast > 0 and regime_trend 'choppy' and regime_agitation 'calm', the coin's mean 2-bar return is "
               "taken on the same grid over all its windows, the plan's 'fewer than 30 independent cases' is applied as "
               "the minimum count (status 'not observable'), and the book's daily return on a choppy calm coin-day is "
               "total_portfolio_value[t+1] / postRebalance_total_value[t] - 1 against close[t+1]/close[t] - 1 for holding.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the active bars are wide days (range above the 20-day mean range) with a "
                           "positive (long) forecast, so the config does not do what the plan's Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. Main measure ----------
    # coin mean 2-bar return over all windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(df) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys = [], []
    book_rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            cc = ((df["regime_trend"].astype(str) == "choppy") & (df["regime_agitation"].astype(str) == "calm")).values
            for i in range(0, len(df) - H, H):
                if not cc[i] or not np.isfinite(fc[i]) or fc[i] <= 0:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0) or not np.isfinite(coin_mean[coin]):
                    continue
                xs.append(float(fc[i]))
                ys.append(c[i + H] / c[i] - 1.0 - coin_mean[coin])
            # book on regime days
            tpv = pd.to_numeric(df["total_portfolio_value"], errors="coerce").values
            prv = pd.to_numeric(df["postRebalance_total_value"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(len(df) - 1):
                if not cc[i]:
                    continue
                if not (np.isfinite(tpv[i + 1]) and np.isfinite(prv[i]) and prv[i] > 0
                        and np.isfinite(c[i]) and np.isfinite(c[i + 1]) and c[i] > 0):
                    continue
                book_rows.append((ts.iloc[i].floor("D"), tpv[i + 1] / prv[i] - 1.0, c[i + 1] / c[i] - 1.0))

    n_cases = len(xs)
    slope = None
    t_slope = None
    if n_cases >= 3 and np.std(xs) > 0:
        lr = stats.linregress(np.array(xs), np.array(ys))
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    # supporting check
    sup_val = None
    sup_pass = None
    n_days = 0
    if book_rows:
        bdf = pd.DataFrame(book_rows, columns=["day", "book", "hold"])
        daily = bdf.groupby("day")[["book", "hold"]].mean()
        n_days = int(len(daily))
        sup_val = float(daily["book"].mean() - daily["hold"].mean())
        sup_pass = bool(sup_val > 0)

    counts = {"independent cases": int(n_cases), "choppy calm book days": int(n_days)}
    main = {
        "name": "t of slope of 2-bar excess return on forecast (choppy calm, forecast > 0)",
        "value": t_slope,
        "statistic": {"name": "OLS slope t", "value": t_slope} if t_slope is not None else None,
        "threshold": "confirm if t >= 2 with the supporting check passing; reject if t <= -2; at least 30 independent cases",
    }
    sup = {"name": "book mean daily return minus holding on choppy calm coin-days", "value": sup_val, "passed": sup_pass}
    sc = {"agreement": float(agreement), "passed": True}

    if n_cases < 30 or t_slope is None:
        return {"status": "not observable", "situation_check": sc, "main_measure": main, "supporting_check": sup,
                "counts": counts,
                "decided_by": "Fewer than 30 independent cases (or no computable slope), the plan's minimum count, is not reached.",
                "reading": reading}

    if t_slope >= 2 and sup_pass:
        status, dec = "confirmed", "The slope's t is 2 or more and the book beats holding on its choppy calm days."
    elif t_slope <= -2:
        status, dec = "rejected", "The slope's t is -2 or less."
    elif t_slope >= 2:
        status, dec = "inconclusive", "The slope's t is 2 or more but the supporting check fails."
    else:
        status, dec = "inconclusive", "The slope's t is between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": main, "supporting_check": sup,
            "counts": counts, "decided_by": dec, "reading": reading}
