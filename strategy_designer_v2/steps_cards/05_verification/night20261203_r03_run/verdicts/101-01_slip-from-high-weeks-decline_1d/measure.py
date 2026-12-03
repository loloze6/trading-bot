import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    RAW = "debug_info.components.slip.last_history_value"

    def _ts(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            unit = "ms" if np.nanmax(np.abs(v.values)) > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # fallback from prices where the component is not recorded: sign of close minus 20-bar high close
            hi = c.rolling(H, min_periods=H).max()
            below_px = (c < hi)
            below_px = below_px.where(hi.notna(), other=np.nan)
            sit = pd.Series(np.where(raw.notna(), raw < 0,
                                     np.where(below_px.notna(), below_px.astype(float) > 0, False)),
                            index=df.index).astype(bool)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the close is "
                           "below its 20-day high close (the plan's slip situation, short side)"
                           if n_active > 0 else "The forecast is never non-zero, so the plan's short slip situation is never traded."),
            "reading": "Situation = raw slip value below 0 (close below its 20-day high close) with a negative forecast; regime not part of the check.",
        }

    # ---------- 2. criterion ----------
    rows = []  # (coin, day, forecast, fwd_ret)
    drift = {}
    for coin, wins in bars.items():
        all_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = _ts(df["timestamp"])
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H])) or c[i] <= 0:
                    continue
                r = c[i + H] / c[i] - 1.0
                all_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_rows.append((coin, ts.iloc[i].strftime("%Y-%m-%d"), float(fc[i]), float(r)))
        if all_rets:
            drift[coin] = float(np.mean(all_rets))
            rows.extend(coin_rows)

    if rows:
        d = pd.DataFrame(rows, columns=["coin", "day", "fc", "ret"])
        d["adj"] = d["ret"] - d["coin"].map(drift)
        d["x"] = d["fc"].abs()
        d = d.dropna(subset=["adj", "x"])
    else:
        d = pd.DataFrame(columns=["coin", "day", "fc", "ret", "adj", "x"])

    n_cases = int(len(d))
    n_days = int(d["day"].nunique()) if n_cases else 0

    slope = None
    tstat = None
    if n_cases >= 3 and d["x"].nunique() > 1:
        X = np.column_stack([np.ones(n_cases), d["x"].values.astype(float)])
        y = d["adj"].values.astype(float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        slope = float(beta[1])
        groups = d["day"].values
        G = len(np.unique(groups))
        if G >= 2:
            meat = np.zeros((2, 2))
            for g in np.unique(groups):
                m = groups == g
                s = X[m].T @ e[m]
                meat += np.outer(s, s)
            k = 2
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / max(n_cases - k, 1))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    sup = d[d["fc"] <= -10]
    sup_mean = float(sup["adj"].mean()) if len(sup) else None
    sup_pass = (bool(sup_mean < 0) if sup_mean is not None else None)

    counts = {"cases": n_cases, "distinct days": n_days, "supporting cases (forecast <= -10)": int(len(sup))}

    if n_cases < 30 or n_days < 15:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases over 15 distinct days is not reached "
                   f"({n_cases} cases over {n_days} days).")
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope < 0 and tstat <= -2:
        if sup_pass is True:
            status = "confirmed"
            decided = "The slope is negative with t <= -2 and the mean drift-adjusted return of cases with forecast <= -10 is below 0."
        else:
            status = "inconclusive"
            decided = "The slope is negative with t <= -2 but the supporting check fails, which the plan rules inconclusive."
    elif slope > 0 and tstat >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: deeper slips are followed by better drift-adjusted 20-day returns."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2, which the plan rules inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "slope of drift-adjusted 20-bar return on abs(forecast)",
            "value": slope,
            "statistic": ({"name": "OLS slope t, day-clustered", "value": tstat} if tstat is not None else None),
            "threshold": "confirm: slope < 0 with t <= -2 (and supporting mean < 0); reject: slope > 0 with t >= +2",
        },
        "supporting_check": {
            "name": "mean drift-adjusted 20-bar return of cases with forecast <= -10",
            "value": sup_mean,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are grid bars (positions 0, 20, 40, ... of each window) with forecast < 0 and a 20-bar forward "
                    "return inside the window, with no extra regime filter; the drift is the coin's mean grid 20-bar return "
                    "over all its windows; 'cases of one day pooled' is read as an OLS slope with standard errors clustered by UTC day; "
                    "the plan's minimum counts unmet give 'not observable' as the workflow requires."),
    }
