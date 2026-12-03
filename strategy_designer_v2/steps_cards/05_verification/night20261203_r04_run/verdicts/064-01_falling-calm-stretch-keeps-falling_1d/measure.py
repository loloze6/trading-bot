import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.stretch.last_history_value"

    def recompute_raw(df):
        c = df["close"].astype(float)
        sma = c.rolling(20, min_periods=20).mean()
        rets = c.pct_change()
        sd = rets.rolling(20, min_periods=20).std(ddof=1)
        return ((c - sma) / sma) / sd

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rc = recompute_raw(df)
            raw = raw.where(raw.notna(), rc)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "t of the OLS slope of excess 5-bar return on forecast (falling calm grid cases, forecast < 0)"
    thr = "confirm: slope > 0 with t >= 2 and supporting mean > 0; reject: slope t <= -2 or supporting t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           "Fewer than 90% of active bars are bars where the close is below its 20-day SMA with a short forecast, "
                           "as the Fidelity's situation and short side require."),
            "reading": "Situation = raw stretch value < 0 (recomputed from closes where not recorded), side = forecast < 0; regime left out of this check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        drift_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                drift_rets.append(r)
                if tr[i] == "falling" and ag[i] == "calm" and np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((r, float(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        if not drift_rets:
            continue
        drift = float(np.mean(drift_rets))
        for r, f, d in coin_cases:
            rows.append((r - drift, f, d))

    n_cases = len(rows)
    n_days = len(set(d for _, _, d in rows))
    counts = {"grid cases": int(n_cases), "distinct days": int(n_days)}
    reading = ("Cases are grid bars (positions 0,5,10,... of each window) with a full 5-bar forward return inside the window; "
               "normal drift is the coin's mean non-overlapping 5-bar return over all its windows; slope t is the ordinary OLS t; "
               "the supporting t is the mean over its standard error with deviations summed per UTC day, without small-sample correction; "
               "the plan's minimum counts, when unmet, give 'not observable'.")

    slope = None
    t_slope = None
    sup_mean = None
    t_sup = None
    if n_cases >= 3:
        y = np.array([a for a, _, _ in rows])
        x = np.array([b for _, b, _ in rows])
        xm = x.mean()
        sxx = float(((x - xm) ** 2).sum())
        if sxx > 0:
            slope = float(((x - xm) * (y - y.mean())).sum() / sxx)
            icpt = y.mean() - slope * xm
            resid = y - icpt - slope * x
            s2 = float((resid ** 2).sum() / (n_cases - 2))
            se = np.sqrt(s2 / sxx)
            t_slope = float(slope / se) if se > 0 else None
        s = -y
        sup_mean = float(s.mean())
        dev = pd.Series(s - sup_mean).groupby([d for _, _, d in rows]).sum().values
        se_m = np.sqrt(float((dev ** 2).sum())) / n_cases
        t_sup = float(sup_mean / se_m) if se_m > 0 else None

    sup_passed = None if sup_mean is None else bool(sup_mean > 0)
    main = {"name": main_name, "value": t_slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": thr}
    supporting = {"name": "mean unusual move in the short direction (minus excess 5-bar return)",
                  "value": sup_mean, "passed": sup_passed}
    sc = {"agreement": float(agreement), "passed": True}

    if n_cases < 30 or n_days < 20:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": f"The plan's minimum of 30 grid cases on 20 distinct days is not reached ({n_cases} cases on {n_days} days).",
                "reading": reading}

    if (t_slope is not None and t_slope <= -2) or (t_sup is not None and t_sup <= -2):
        status = "rejected"
        decided = (f"Reject rule met: slope t = {t_slope}, supporting mean t = {t_sup} (one of them <= -2).")
    elif slope is not None and t_slope is not None and slope > 0 and t_slope >= 2:
        if sup_passed:
            status = "confirmed"
            decided = f"Confirm rule met: slope positive with t = {t_slope:.2f} >= 2 and the supporting mean {sup_mean:.5f} > 0."
        else:
            status = "inconclusive"
            decided = "The slope meets the confirm rule but the supporting check's mean is not above 0, so the result is inconclusive."
    else:
        status = "inconclusive"
        decided = f"Neither confirm nor reject rule met (slope t = {t_slope}, supporting mean t = {t_sup})."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": supporting, "counts": counts,
            "decided_by": decided, "reading": reading}
