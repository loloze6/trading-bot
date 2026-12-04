import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.scaled_week.last_history_value"

    def recompute_raw(close):
        # VolatilityScaledReturnComponent(period=5, vol_period=60):
        # 5-day return / (60-day std of daily returns * sqrt(5))
        r1 = close.pct_change()
        sd = r1.rolling(60, min_periods=60).std()
        r5 = close / close.shift(5) - 1.0
        return r5 / (sd * np.sqrt(5.0))

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rec = recompute_raw(close)
            raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: the week's scaled move is a rise (raw > 0); expected side: long
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of excess 10-bar forward return on forecast, rising calm grid bars"
    main_thr = "slope t >= 2 confirms (with check); slope t <= -2 rejects; otherwise inconclusive"
    sup_name = "Welch t of excess 10-bar return, forecast > 0 minus forecast == 0, > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("The config's non-zero forecasts do not fall, at 90 % or more, on bars where the "
                           "coin's scaled 5-day move is a rise with a long forecast, as the Fidelity's situation "
                           "and outcome require." if n_active > 0 else
                           "The record has no bar with a non-zero forecast, so the situation cannot be matched."),
            "reading": "Situation taken as a positive raw scaled 5-day move (last_history_value > 0, recomputed from closes when missing), side long.",
        }

    # ---------- 2. criterion ----------
    rows = []
    coin_all = {}
    for coin, wins in bars.items():
        allret = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                ret = c1 / c0 - 1.0
                allret.append(ret)
                if tr[p] == "rising" and ag[p] == "calm" and np.isfinite(fc[p]):
                    rows.append((coin, ret, float(fc[p])))
        coin_all[coin] = float(np.mean(allret)) if len(allret) else np.nan

    if rows:
        d = pd.DataFrame(rows, columns=["coin", "ret", "fc"])
        d["ex"] = d["ret"] - d["coin"].map(coin_all)
        d = d.dropna(subset=["ex", "fc"])
    else:
        d = pd.DataFrame(columns=["coin", "ret", "fc", "ex"])

    n_cases = int(len(d))
    n_pos = int((d["fc"] > 0).sum()) if n_cases else 0
    n_zero = int((d["fc"] == 0).sum()) if n_cases else 0
    counts = {"grid cases in the regime": n_cases,
              "grid cases at a forecast above 0": n_pos,
              "grid cases at a forecast of 0": n_zero}

    slope = None
    slope_t = None
    if n_cases >= 3 and d["fc"].nunique() > 1:
        lr = stats.linregress(d["fc"].values.astype(float), d["ex"].values.astype(float))
        slope = float(lr.slope)
        if lr.stderr and np.isfinite(lr.stderr) and lr.stderr > 0:
            slope_t = float(lr.slope / lr.stderr)

    welch = None
    if n_pos >= 2 and n_zero >= 2:
        a = d.loc[d["fc"] > 0, "ex"].values.astype(float)
        b = d.loc[d["fc"] == 0, "ex"].values.astype(float)
        tt = stats.ttest_ind(a, b, equal_var=False)
        if np.isfinite(tt.statistic):
            welch = float(tt.statistic)
    sup_pass = None if welch is None else bool(welch > 0)

    reading = ("Coin mean 10-bar return taken over the same non-overlapping grid of all its windows (all regimes); "
               "grid cases in the regime are grid bars whose regime_trend is 'rising' and regime_agitation 'calm' "
               "with a full 10-bar forward return in the window; the plan's minimum counts, which it calls "
               "inconclusive when unmet, are reported as 'not observable' as the workflow requires.")

    main = {"name": main_name, "value": slope,
            "statistic": None if slope_t is None else {"name": "OLS slope t", "value": slope_t},
            "threshold": main_thr}
    sup = {"name": sup_name, "value": welch, "passed": sup_pass}
    sc = {"agreement": agreement, "passed": True}

    if n_cases < 60 or n_pos < 20:
        miss = []
        if n_cases < 60:
            miss.append(f"{n_cases} grid cases in the regime (< 60)")
        if n_pos < 20:
            miss.append(f"{n_pos} cases at a forecast above 0 (< 20)")
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": "Minimum count not reached: " + "; ".join(miss) + ".",
                "reading": reading}

    if slope_t is None:
        status = "inconclusive"
        decided = "The slope t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope_t >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "Slope t >= 2 and the Welch t of forecast>0 minus forecast=0 excess returns is above 0."
    elif slope_t <= -2:
        status = "rejected"
        decided = "Slope t <= -2: larger scaled weekly rises are followed by weaker 10-day returns."
    elif slope_t >= 2:
        status = "inconclusive"
        decided = "Slope t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "Slope t is between -2 and 2, which the plan calls inconclusive."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": decided,
            "reading": reading}
