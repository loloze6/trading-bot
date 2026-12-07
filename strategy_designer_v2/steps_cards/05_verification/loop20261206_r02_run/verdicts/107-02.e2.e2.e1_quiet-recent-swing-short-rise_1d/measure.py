import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    COMP = "quiet_swing"
    RAW_COL = f"debug_info.components.{COMP}.last_history_value"

    def _raw_series(df):
        if RAW_COL in df.columns:
            return pd.to_numeric(df[RAW_COL], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                val = np.nan
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            val = float(x) if x is not None else np.nan
                        except Exception:
                            val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: recent 20-day swing below the prior year's swing (centred ratio < 0); side: long
            agree = active & raw.notna() & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation = recorded raw centred ratio below 0 with a positive forecast (a bar with no recorded raw value "
               "counts as not agreeing); coin mean 10-day return = mean of that coin's non-overlapping grid returns over "
               "all its windows; slope t = pooled OLS with intercept of demeaned grid return on forecast over regime grid "
               "cases; supporting check = mean over regime days of (mean over in-regime coins of allocation x next-close "
               "return) minus (mean of the same coins' next-close returns), before costs.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars agreeing": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the 20-day swing is below "
                           "the prior year's swing with a long forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. main measure ----------
    rows = []  # coin, fwd return, forecast, in_regime
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append((coin, c1 / c0 - 1.0, fc[i], rt[i] == "rising" and ra[i] == "calm"))
    g = pd.DataFrame(rows, columns=["coin", "ret", "fc", "reg"])
    if len(g):
        g["ret_dm"] = g["ret"] - g.groupby("coin")["ret"].transform("mean")
        gr = g[g["reg"] & g["fc"].notna() & g["ret_dm"].notna()]
    else:
        gr = g
    n_reg = int(len(gr))
    n_pos = int((gr["fc"] > 0).sum()) if n_reg else 0

    slope = None
    tval = None
    if n_reg >= 3 and gr["fc"].nunique() > 1:
        x = gr["fc"].values.astype(float)
        y = gr["ret_dm"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ beta
        dof = len(y) - 2
        s2 = float(resid @ resid) / dof
        cov = s2 * np.linalg.inv(X.T @ X)
        se = float(np.sqrt(cov[1, 1]))
        slope = float(beta[1])
        tval = float(slope / se) if se > 0 else None

    # ---------- supporting check ----------
    recs = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            ret1 = close.shift(-1) / close - 1.0
            alloc = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce")
            reg = (df["regime_trend"].astype(str) == "rising") & (df["regime_agitation"].astype(str) == "calm")
            day = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            m = reg & ret1.notna() & alloc.notna()
            for d, a, r in zip(day[m], alloc[m], ret1[m]):
                recs.append((d, a * r, r))
    sup_val = None
    sup_pass = None
    n_days = 0
    if recs:
        s = pd.DataFrame(recs, columns=["day", "book", "hold"])
        daily = s.groupby("day")[["book", "hold"]].mean()
        n_days = int(len(daily))
        sup_val = float((daily["book"] - daily["hold"]).mean())
        sup_pass = bool(sup_val > 0)

    counts = {"grid cases in the regime": n_reg,
              "cases with a forecast above 0": n_pos,
              "regime days of the book": n_days}

    main = {"name": "pooled slope of demeaned 10-day forward return on forecast, regime grid",
            "value": slope,
            "statistic": {"name": "OLS slope t", "value": tval} if tval is not None else None,
            "threshold": "confirm: slope > 0 with t >= 2 (and supporting check > 0); reject: slope < 0 with t <= -2"}
    supp = {"name": "book minus holding, mean daily return on regime days, before costs",
            "value": sup_val, "passed": sup_pass}

    if n_reg < 100 or n_pos < 30:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_reg} grid cases in the regime (need 100) and {n_pos} cases "
                   f"with a forecast above 0 (need 30).")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the supporting check is above 0."
        else:
            status = "inconclusive"
            decided = "A positive t >= 2 with a failed supporting check is inconclusive."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
