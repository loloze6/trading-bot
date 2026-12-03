import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP_ID = "day_fall"

    def _to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            med = float(np.nanmedian(s.values.astype(float))) if len(s) else 0.0
            unit = "ms" if med > 1e11 else "s"
            dt = pd.to_datetime(s, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.floor("D")

    def _raw_from_components(df):
        flat = f"debug_info.components.{COMP_ID}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" not in df.columns:
            return out
        vals = []
        for v in df["debug_info.components"].values:
            x = np.nan
            try:
                d = v
                if isinstance(d, str):
                    d = json.loads(d)
                if isinstance(d, dict):
                    c = d.get(COMP_ID)
                    if isinstance(c, str):
                        c = json.loads(c)
                    if isinstance(c, dict):
                        lv = c.get("last_history_value")
                        if lv is not None:
                            x = float(lv)
            except Exception:
                x = np.nan
            vals.append(x)
        return pd.Series(vals, index=df.index, dtype=float)

    # ---- gather per-coin data ----
    frames = []
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        coin_rows = []
        for w in sorted(wins.keys()):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            nxt = close.shift(-1) / close - 1.0          # inside the window only
            prev_ret = close / close.shift(1) - 1.0       # PriceEvolution period 1 fallback
            raw = _raw_from_components(df)
            raw = raw.where(raw.notna(), prev_ret)
            tr = df["regime_trend"].astype(str).str.strip().str.lower()
            ag = df["regime_agitation"].astype(str).str.strip().str.lower()
            coin_rows.append(pd.DataFrame({
                "coin": coin,
                "window": w,
                "day": _to_day(df["timestamp"]).values,
                "forecast": fc.values,
                "raw": raw.values,
                "next_ret": nxt.values,
                "in_regime": ((tr == "falling") & (ag == "agitated")).values,
            }))
        if not coin_rows:
            continue
        cdf = pd.concat(coin_rows, ignore_index=True)
        cdf["coin_mean"] = float(np.nanmean(cdf["next_ret"].values)) if cdf["next_ret"].notna().any() else np.nan
        frames.append(cdf)

    threshold_txt = ("slope t >= 2 with positive forecast-weighted mean excess return confirms; "
                     "t <= -2 rejects; otherwise inconclusive; min 50 in-regime bars with forecast > 0 over >= 30 days")
    main_name = "slope of next-day excess return on forecast, in-regime bars (day-clustered t)"
    sup_name = "forecast-weighted mean excess next-day return, in-regime bars with forecast > 0"
    reading = ("Situation check: active bars (forecast != 0) must be down days (day_fall raw value < 0, from "
               "last_history_value, else close/prev close - 1) with a positive forecast; the regression uses every "
               "in-regime bar with a next-day return in the same window (forecast 0 included), excess = next-day return "
               "minus the coin's mean next-day return over all its windows, slope t from OLS with day-clustered standard "
               "errors (CR1 correction); the plan's minimum counts are applied as 'not observable' per the workflow rule.")

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": {"in-regime bars with forecast > 0": 0, "distinct days": 0},
            "decided_by": "No bars in the record: the minimum of 50 in-regime bars with forecast > 0 is not reached.",
            "reading": reading,
        }

    all_df = pd.concat(frames, ignore_index=True)

    # ---- situation check ----
    active = all_df[all_df["forecast"].notna() & (all_df["forecast"] != 0)]
    n_active = int(len(active))
    if n_active > 0:
        ok = (active["raw"] < 0) & (active["forecast"] > 0)
        agreement = float(ok.mean())
        passed = bool(agreement >= 0.90)
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": (f"Only {agreement:.1%} of active bars are down days with a long forecast, while the plan's "
                           "situation is a one-day fall traded long."),
            "reading": reading,
        }

    # ---- criterion ----
    reg = all_df[all_df["in_regime"] & all_df["forecast"].notna() & all_df["next_ret"].notna()
                 & np.isfinite(all_df["coin_mean"])].copy()
    reg["excess"] = reg["next_ret"] - reg["coin_mean"]

    pos = reg[reg["forecast"] > 0]
    n_pos = int(len(pos))
    n_days = int(pos["day"].nunique())
    counts = {"in-regime bars with forecast > 0": n_pos,
              "distinct days": n_days,
              "in-regime bars in the regression": int(len(reg))}

    # supporting check
    wmean = None
    if n_pos > 0 and pos["forecast"].sum() > 0:
        wmean = float((pos["forecast"] * pos["excess"]).sum() / pos["forecast"].sum())
    sup_passed = None if wmean is None else bool(wmean > 0)

    # slope with day-clustered SE
    slope, t_val = None, None
    if len(reg) >= 3 and reg["forecast"].nunique() > 1:
        y = reg["excess"].values.astype(float)
        X = np.column_stack([np.ones(len(reg)), reg["forecast"].values.astype(float)])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        groups = pd.factorize(reg["day"])[0]
        G = int(groups.max()) + 1
        meat = np.zeros((2, 2))
        for g in range(G):
            m = groups == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
        N, K = X.shape
        corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if G > 1 and N > K else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t_val = float(slope / se) if np.isfinite(se) and se > 0 else None

    main = {"name": main_name,
            "value": slope,
            "statistic": None if t_val is None else {"name": "OLS slope t, day-clustered", "value": t_val},
            "threshold": threshold_txt}
    sup = {"name": sup_name, "value": wmean, "passed": sup_passed}
    sit = {"agreement": agreement, "passed": True}

    if n_pos < 50 or n_days < 30:
        missing = []
        if n_pos < 50:
            missing.append(f"{n_pos} in-regime bars with forecast > 0 (minimum 50)")
        if n_days < 30:
            missing.append(f"{n_days} distinct days (minimum 30)")
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": "Minimum count not reached: " + " and ".join(missing) + ".",
                "reading": reading}

    if t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is positive."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "A confirming slope (t >= 2) with a non-positive forecast-weighted mean excess return is inconclusive."
    elif t_val <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: bigger falls are followed by weaker next days."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": decided, "reading": reading}
