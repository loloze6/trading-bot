import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    FC = "forecast"
    RAW = "debug_info.components.excess_rise.last_history_value"

    def to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            mx = np.nanmax(np.abs(s.values.astype(float))) if len(s) else 0
            unit = "ms" if mx > 1e11 else "s"
            dt = pd.to_datetime(s, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.floor("D").dt.strftime("%Y-%m-%d").values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    rows = []
    for coin, wins in bars.items():
        # coin's mean daily return over all windows together (returns inside windows only)
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            r = np.full(len(c), np.nan)
            if len(c) > 1:
                r[:-1] = c[1:] / c[:-1] - 1.0
            all_rets.append(r)
        if not all_rets:
            continue
        pooled = np.concatenate(all_rets)
        pooled = pooled[np.isfinite(pooled)]
        coin_mean = float(np.mean(pooled)) if len(pooled) else np.nan

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df[FC], errors="coerce").values.astype(float)
            raw = (pd.to_numeric(df[RAW], errors="coerce").values.astype(float)
                   if RAW in df.columns else np.full(len(df), np.nan))
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            situation = np.isfinite(raw) & (raw > 0)
            n_agree += int((active & situation & (fc > 0)).sum())

            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            nxt = np.full(len(c), np.nan)
            if len(c) > 1:
                nxt[:-1] = c[1:] / c[:-1] - 1.0
            exc = nxt - coin_mean
            in_reg = ((df["regime_trend"].astype(str) == "rising") &
                      (df["regime_agitation"].astype(str) == "calm")).values
            days = to_day(df["timestamp"])
            rows.append(pd.DataFrame({
                "coin": coin, "window": w, "day": days,
                "f": fc, "y": exc, "in_reg": in_reg,
            }))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    threshold_txt = ("confirm: slope > 0 with t >= 2 and supporting mean > 0; "
                     "reject: slope < 0 with t <= -2; else inconclusive")
    reading = ("The situation is the recorded raw component (20-day return over the mean absolute 20-day return "
               "of the past 365 days, minus 1) above 0 with a positive forecast, an active bar without a recorded raw "
               "value counting as not agreeing; the main measure is the OLS slope of next-day excess return on the "
               "forecast over all in-regime coin-days (forecast 0 included), its t from day-clustered standard "
               "errors (scores summed per day, CR1 correction); the minimums are 300 in-regime coin-days with "
               "forecast > 0 over 100 distinct days, and missing them gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} bars with a non-zero forecast are long bars where "
                           "the 20-day return exceeds one usual 20-day move (raw component > 0), below the 90 % needed."),
            "reading": reading,
        }

    data = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame(
        columns=["coin", "window", "day", "f", "y", "in_reg"])
    reg = data[data["in_reg"].astype(bool)]
    reg = reg[np.isfinite(reg["f"].astype(float)) & np.isfinite(reg["y"].astype(float))]

    pos = reg[reg["f"] > 0]
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique())
    counts = {
        "in-regime coin-days with forecast > 0": n_pos,
        "distinct days": n_pos_days,
        "in-regime coin-days": int(len(reg)),
        "in-regime days": int(reg["day"].nunique()),
    }

    # supporting check
    sup_mean = float(pos["y"].mean()) if n_pos > 0 else None
    sup_pass = (sup_mean is not None) and (sup_mean > 0)
    supporting = {"name": "mean next-day excess return, in-regime coin-days with forecast > 0",
                  "value": sup_mean, "passed": bool(sup_pass) if sup_mean is not None else None}

    # main measure: slope with day-clustered t
    slope, tstat = None, None
    if len(reg) >= 3 and reg["f"].astype(float).var() > 0:
        x = reg["f"].values.astype(float)
        y = reg["y"].values.astype(float)
        X = np.column_stack([np.ones(len(x)), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        scores = pd.DataFrame(X * u[:, None], columns=["a", "b"])
        scores["day"] = reg["day"].values
        S = scores.groupby("day")[["a", "b"]].sum().values
        G = S.shape[0]
        N, K = X.shape
        meat = S.T @ S
        V = XtX_inv @ meat @ XtX_inv
        if G > 1 and N > K:
            V = V * (G / (G - 1)) * ((N - 1) / (N - K))
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    main = {
        "name": "slope of next-day excess return on forecast, in rising calm",
        "value": slope,
        "statistic": ({"name": "t (day-clustered)", "value": tstat} if tstat is not None else None),
        "threshold": threshold_txt,
    }

    if n_pos < 300 or n_pos_days < 100:
        status = "not observable"
        decided = (f"The plan's minimum of 300 in-regime coin-days with forecast > 0 over 100 distinct days is not "
                   f"reached ({n_pos} coin-days over {n_pos_days} days).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the supporting mean is above 0, meeting the confirm rule."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check's mean is not above 0: inconclusive."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2, meeting the reject rule."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
