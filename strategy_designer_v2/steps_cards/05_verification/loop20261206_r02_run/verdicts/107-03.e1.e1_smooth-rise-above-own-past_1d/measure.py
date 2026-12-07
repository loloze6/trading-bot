import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    COMP_RAW = "debug_info.components.steady_climb.last_history_value"
    COMP_PP = "debug_info.components.steady_climb.post_pipeline_value"

    def _standardise(raw, window=60, min_periods=20):
        # value(t) * 10 / mean(|last `window` raw values|, bar t left out), capped -20..20
        vals = raw.to_numpy(dtype=float)
        out = np.full(len(vals), np.nan)
        for i in range(len(vals)):
            if np.isnan(vals[i]):
                continue
            past = vals[max(0, i - window):i]
            past = past[~np.isnan(past)]
            if len(past) < min_periods:
                out[i] = 0.0
                continue
            m = np.mean(np.abs(past))
            if m == 0:
                out[i] = 0.0
                continue
            out[i] = float(np.clip(vals[i] * 10.0 / m, -20.0, 20.0))
        return pd.Series(out, index=raw.index)

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            # standardised measure s, rebuilt from the raw values
            if COMP_RAW in df.columns:
                s_raw = _standardise(pd.to_numeric(df[COMP_RAW], errors="coerce"))
            else:
                s_raw = pd.Series(np.nan, index=df.index)
            # post-pipeline value of steady_climb = max(s, 10) exactly (engine's own standardise)
            if COMP_PP in df.columns:
                pp = pd.to_numeric(df[COMP_PP], errors="coerce")
            else:
                pp = pd.Series(np.nan, index=df.index)
            situation = pd.Series(False, index=df.index)
            has_pp = pp.notna()
            situation[has_pp] = pp[has_pp] > 10.0
            use_raw = (~has_pp) & s_raw.notna()
            situation[use_raw] = s_raw[use_raw] > 10.0
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "slope of excess 3-bar return on forecast, rising calm grid",
                             "value": None, "statistic": None,
                             "threshold": "slope t >= 2 confirms (with check), <= -2 rejects"},
            "supporting_check": None,
            "counts": {"grid cases with forecast > 0": 0, "coins with forecast > 0 cases": 0},
            "decided_by": "The forecast is never non-zero, so no case of the idea exists.",
            "reading": "Situation = standardised 20/20 volatility-scaled return above 10 (its usual size), long side; no active bars.",
        }

    agreement = n_agree / n_active
    passed = agreement >= 0.90
    reading_check = ("Situation = steady_climb's standardised value s > 10 (above its 60-bar mean size), long side, "
                     "read from its post_pipeline_value (= max(s,10)) and rebuilt from last_history_value where that is missing")
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "slope of excess 3-bar return on forecast, rising calm grid",
                             "value": None, "statistic": None,
                             "threshold": "slope t >= 2 confirms (with check), <= -2 rejects"},
            "supporting_check": None,
            "counts": {},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} bars with a non-zero forecast are long bars where the "
                           "measure stands above its two-month usual level (s > 10); the config's forecast is positive "
                           "where the Fidelity's situation does not hold (e.g. the -10 offset is clipped to 0)."),
            "reading": reading_check + ".",
        }

    # ---------------- 2. criterion ----------------
    rows = []
    for coin, wins in bars.items():
        coin_grid = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_grid.append({
                    "coin": coin,
                    "ret": c1 / c0 - 1.0,
                    "forecast": pd.to_numeric(pd.Series([df["forecast"].iloc[t]]), errors="coerce").iloc[0],
                    "trend": df["regime_trend"].iloc[t],
                    "agit": df["regime_agitation"].iloc[t],
                    "day": ts.iloc[t].normalize().value,
                })
        if not coin_grid:
            continue
        mean_ret = float(np.mean([r["ret"] for r in coin_grid]))
        for r in coin_grid:
            r["excess"] = r["ret"] - mean_ret
            rows.append(r)

    g = pd.DataFrame(rows)
    if len(g):
        g = g[(g["trend"] == "rising") & (g["agit"] == "calm")]
        g = g.dropna(subset=["excess", "forecast"])
    pos = g[g["forecast"] > 0] if len(g) else g
    zero = g[g["forecast"] == 0] if len(g) else g
    n_pos = int(len(pos))
    n_coins = int(pos["coin"].nunique()) if n_pos else 0
    counts = {"grid cases with forecast > 0": n_pos,
              "coins with forecast > 0 cases": n_coins,
              "rising calm grid cases": int(len(g)),
              "days (clusters)": int(g["day"].nunique()) if len(g) else 0}

    # slope with day-clustered SE
    slope, t_slope = None, None
    if len(g) >= 3 and g["forecast"].nunique() > 1:
        y = g["excess"].to_numpy(dtype=float)
        X = np.column_stack([np.ones(len(g)), g["forecast"].to_numpy(dtype=float)])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        days = g["day"].to_numpy()
        for d in np.unique(days):
            m = days == d
            sg = X[m].T @ u[m]
            meat += np.outer(sg, sg)
        G = len(np.unique(days))
        N, K = X.shape
        corr = (G / (G - 1)) * ((N - 1) / (N - K)) if G > 1 and N > K else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None

    # supporting check: Welch t (forecast>0 minus forecast==0)
    welch_t, sup_pass, diff = None, None, None
    if len(pos) >= 2 and len(zero) >= 2:
        res = stats.ttest_ind(pos["excess"].to_numpy(float), zero["excess"].to_numpy(float), equal_var=False)
        if np.isfinite(res.statistic):
            welch_t = float(res.statistic)
            sup_pass = bool(welch_t > 0)
        diff = float(pos["excess"].mean() - zero["excess"].mean())
    elif len(pos) >= 1 or len(zero) >= 1:
        sup_pass = False

    main = {"name": "slope of excess 3-bar return on forecast, rising calm grid (day-clustered)",
            "value": slope,
            "statistic": {"name": "slope t, clustered by day", "value": t_slope} if t_slope is not None else None,
            "threshold": "slope t >= 2 with the check passing confirms; slope t <= -2 rejects"}
    support = {"name": "Welch t, excess return forecast>0 minus forecast=0 (rising calm grid)",
               "value": welch_t, "passed": sup_pass}

    reading = (reading_check + "; the coin's mean 3-bar return is over all its windows' grid bars (all regimes), "
               "the 100-case and 6-coin minimums are counted on the rising calm grid used by the regression, "
               "and a shortfall is reported as not observable.")

    if n_pos < 100 or n_coins < 6:
        status = "not observable"
        decided = (f"Minimum not reached: {n_pos} grid cases with forecast > 0 over {n_coins} coins "
                   "(at least 100 cases over at least 6 coins needed).")
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = f"The slope's t is {t_slope:.2f} (>= 2) and the supporting Welch t is {welch_t:.2f} (> 0)."
    elif t_slope <= -2:
        status = "rejected"
        decided = f"The slope's t is {t_slope:.2f} (<= -2)."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = f"The slope's t is {t_slope:.2f} (>= 2) but the supporting check fails."
    else:
        status = "inconclusive"
        decided = f"The slope's t is {t_slope:.2f}, between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
