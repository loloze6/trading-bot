import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    COMP = "scaled_fall"

    def _raw_from_components(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if col in df.columns:
            out = pd.to_numeric(df[col], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                x = np.nan
                try:
                    d = v
                    if isinstance(d, str):
                        d = json.loads(d)
                    if isinstance(d, dict):
                        c = d.get(COMP)
                        if isinstance(c, str):
                            c = json.loads(c)
                        if isinstance(c, dict) and c.get("last_history_value") is not None:
                            x = float(c.get("last_history_value"))
                except Exception:
                    x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        # Recompute where not recorded: 30-day return / std of last 30 daily returns (inside the window)
        close = pd.to_numeric(df["close"], errors="coerce")
        r30 = close / close.shift(30) - 1.0
        sd = close.pct_change().rolling(30).std(ddof=1)
        recomputed = r30 / sd.replace(0, np.nan)
        return out.where(out.notna(), recomputed)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_from_components(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & raw.notna() & (raw < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "OLS slope of excess 10-day return on forecast (regime bars, 10-bar grid, coins pooled)"
    threshold = "confirm: slope t >= 2 with mean excess return of forecast>0 cases > 0; reject: slope t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars on the situation's side": n_agree},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars where the coin's "
                          "volatility-scaled 30-day return is negative (the plan's fall side, long).",
            "reading": "The situation was taken as the raw scaled_fall value below 0 with a positive forecast; the regime was not part of this check.",
        }

    # ---------- 2. criterion ----------
    # coin's mean 10-day return over all windows (non-overlapping grid, all bars)
    coin_mean = {}
    cases = []  # (coin, forecast, fwd return)
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if tr[i] == "falling" and ag[i] == "agitated" and np.isfinite(fc[i]):
                    coin_cases.append((float(fc[i]), r))
        if len(all_rets) > 0:
            m = float(np.mean(all_rets))
            coin_mean[coin] = m
            for f, r in coin_cases:
                cases.append((coin, f, r - m))

    n_cases = len(cases)
    f_arr = np.array([c[1] for c in cases], dtype=float)
    x_arr = np.array([c[2] for c in cases], dtype=float)
    pos = f_arr > 0
    n_pos = int(pos.sum())

    slope = None
    t_slope = None
    if n_cases >= 3 and np.var(f_arr) > 0:
        res = stats.linregress(f_arr, x_arr)
        slope = float(res.slope)
        if res.stderr is not None and np.isfinite(res.stderr) and res.stderr > 0:
            t_slope = float(res.slope / res.stderr)

    mean_pos = float(np.mean(x_arr[pos])) if n_pos > 0 else None
    sup_passed = None if mean_pos is None else bool(mean_pos > 0)

    counts = {
        "grid cases with a forecast above 0": n_pos,
        "regime grid cases": n_cases,
    }

    if n_pos < 30:
        status = "not observable"
        decided_by = "Fewer than the plan's minimum of 30 grid cases with a forecast above 0 (%d)." % n_pos
    elif t_slope is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and sup_passed:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the mean excess 10-day return of the forecast>0 cases is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the mean excess return of the forecast>0 cases is 0 or less."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 10-day return of grid cases with forecast > 0",
            "value": mean_pos,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": "Regime bars are those with regime_trend 'falling' and regime_agitation 'agitated' on the 0,10,20,... grid of each window. Each coin's mean 10-day return is taken over that same grid across all its windows and all its bars. The slope is a pooled OLS fit of excess return on forecast that includes the zero-forecast regime cases. Fewer than 30 forecast>0 cases gives 'not observable', per the workflow's rule on minimum counts.",
    }
