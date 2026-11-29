import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.fall_scaled.last_history_value"

    def raw_from_prices(close):
        # 30-day return over the 20-day std of daily returns (sign is what matters here)
        r30 = close / close.shift(30) - 1.0
        sd20 = close.pct_change().rolling(20).std()
        return r30 / sd20

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rebuilt = raw_from_prices(pd.to_numeric(df["close"], errors="coerce"))
            raw = raw.where(raw.notna(), rebuilt)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: the coin fell over 30 days (raw < 0); expected side: short (forecast < 0)
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "OLS slope of excess 3-bar forward return on forecast (grid bars with forecast < 0, pooled)"
    threshold = "slope t >= +2 confirms (with mean excess < 0); t <= -2 rejects; at least 300 grid cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases with forecast < 0": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars after a 30-day fall "
                           "(raw component < 0) with a short forecast, as the Fidelity requires."),
            "reading": "Situation taken as raw component value < 0 (30-day fall), side short (forecast < 0); "
                       "raw value rebuilt from window prices where not recorded.",
        }

    # ---------- 2. criterion ----------
    xs, ys_raw, coins_s = [], [], []
    coin_mean = {}
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    xs.append(float(fc[i]))
                    ys_raw.append(r)
                    coins_s.append(coin)
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    x = np.array(xs, dtype=float)
    y = np.array([r - coin_mean[c] for r, c in zip(ys_raw, coins_s)], dtype=float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    n_cases = int(len(x))

    slope = None
    t_slope = None
    if n_cases >= 3 and np.var(x) > 0:
        xm, ym = x.mean(), y.mean()
        sxx = float(np.sum((x - xm) ** 2))
        b = float(np.sum((x - xm) * (y - ym)) / sxx)
        a = ym - b * xm
        resid = y - (a + b * x)
        s2 = float(np.sum(resid ** 2) / (n_cases - 2))
        se = np.sqrt(s2 / sxx)
        slope = b
        t_slope = float(b / se) if se > 0 else None

    mean_excess = float(y.mean()) if n_cases > 0 else None
    sup_pass = (mean_excess < 0) if mean_excess is not None else None

    counts = {"grid cases with forecast < 0": n_cases}

    if n_cases < 300:
        status = "not observable"
        decided_by = f"Only {n_cases} grid cases with forecast < 0, fewer than the 300 the plan requires."
    elif t_slope is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed (no variation in the forecast)."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided_by = "The slope's t is +2 or more and the mean excess 3-bar return is below 0."
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is +2 or more but the supporting check (mean excess < 0) fails."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less: deeper falls are followed by stronger next days."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 3-bar return on the same grid bars below 0",
            "value": mean_excess,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": ("The coin's mean 3-bar return is taken over the non-overlapping 3-bar grid of all its windows, "
                    "the slope t is the ordinary OLS t with one pooled regression, and the plan's 'fewer than 300 "
                    "cases' is reported as 'not observable' per the workflow's minimum-count rule."),
    }
