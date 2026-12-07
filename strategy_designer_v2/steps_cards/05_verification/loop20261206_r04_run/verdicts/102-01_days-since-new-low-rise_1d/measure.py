import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.low_recency.last_history_value"

    def _raw_from_prices(low):
        # 30 minus the days since the lowest low of the last 30 bars (most recent occurrence)
        vals = low.to_numpy(dtype=float)
        out = np.full(len(vals), np.nan)
        for t in range(29, len(vals)):
            w = vals[t - 29:t + 1]
            if np.any(~np.isfinite(w)):
                continue
            m = np.min(w)
            last_idx = np.where(w == m)[0][-1]
            days = 29 - last_idx
            out[t] = 30 - days
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(df), np.nan)
            raw_px = _raw_from_prices(pd.to_numeric(df["low"], errors="coerce"))
            raw = np.where(np.isfinite(raw), raw, raw_px)
            active = np.isfinite(fc) & (fc != 0)
            # situation: the days-since-30-day-low value is defined (0..29 days, raw 1..30), side long
            situ = np.isfinite(raw) & (raw >= 1 - 1e-9) & (raw <= 30 + 1e-9)
            ok = active & situ & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(ok.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    threshold_txt = ("confirm: slope t >= 2 and top-minus-bottom-third excess return > 0; "
                     "reject: slope t <= -2; at least 150 grid cases on at least 60 distinct days")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "OLS slope of excess 5-bar return on forecast, in regime",
                             "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of active bars are long positions on bars where the days since the "
                           "30-day low are defined, so the forecast does not do what the Fidelity says."
                           if n_active > 0 else "No active bars: the config never takes the plan's position."),
            "reading": "Situation taken as any bar with a defined days-since-30-day-low value (recorded raw value, "
                       "or recomputed from lows), held long; the regime is left to the code's own check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if tr[i] == "falling" and ag[i] == "agitated":
                    coin_rows.append((coin, r, fc[i], ts.iloc[i]))
        if len(coin_rets) == 0:
            continue
        mu = float(np.mean(coin_rets))
        for (c, r, f, t) in coin_rows:
            rows.append({"coin": c, "excess": r - mu, "forecast": f, "ts": t})

    cases = pd.DataFrame(rows, columns=["coin", "excess", "forecast", "ts"])
    cases = cases.dropna(subset=["excess", "forecast"])
    n_cases = int(len(cases))
    n_days = int(cases["ts"].dropna().dt.normalize().nunique()) if n_cases > 0 else 0
    counts = {"grid cases in the regime": n_cases, "distinct days": n_days}

    reading = ("Grid = rows 0,5,10,... of each window, a case kept if its start bar is falling and agitated and "
               "close 5 bars later is in the window; coin mean = mean of all its grid 5-bar returns over all windows; "
               "thirds = the n//3 lowest and n//3 highest forecasts after a stable sort; the plan's minimum counts "
               "lead to 'not observable' as the workflow states.")

    slope = None
    t_slope = None
    if n_cases >= 3 and np.var(cases["forecast"].to_numpy()) > 0:
        res = stats.linregress(cases["forecast"].to_numpy(dtype=float), cases["excess"].to_numpy(dtype=float))
        slope = float(res.slope)
        t_slope = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    diff = None
    welch_t = None
    sup_pass = None
    if n_cases >= 3:
        s = cases.sort_values("forecast", kind="mergesort").reset_index(drop=True)
        k = n_cases // 3
        if k >= 2:
            bot = s["excess"].iloc[:k].to_numpy(dtype=float)
            top = s["excess"].iloc[-k:].to_numpy(dtype=float)
            diff = float(top.mean() - bot.mean())
            wt = stats.ttest_ind(top, bot, equal_var=False)
            welch_t = float(wt.statistic) if np.isfinite(wt.statistic) else None
            sup_pass = bool(diff > 0)

    main = {"name": "OLS slope of excess 5-bar return on forecast, in regime",
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold_txt}
    sup = {"name": "top-minus-bottom-third mean excess 5-bar return (Welch t %s)" %
                   ("n/a" if welch_t is None else "%.3f" % welch_t),
           "value": diff, "passed": sup_pass}

    if n_cases < 150 or n_days < 60:
        status = "not observable"
        decided = ("Minimum not reached: %d grid cases in the regime (needs 150) on %d distinct days (needs 60)."
                   % (n_cases, n_days))
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: slope t >= 2 and the top-minus-bottom-third difference is positive."
    elif t_slope <= -2:
        status = "rejected"
        decided = "Reject rule met: slope t <= -2, longer stretches without a new low followed by lower excess returns."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: slope t >= 2 but the top-minus-bottom-third difference is not positive."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: slope t between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
