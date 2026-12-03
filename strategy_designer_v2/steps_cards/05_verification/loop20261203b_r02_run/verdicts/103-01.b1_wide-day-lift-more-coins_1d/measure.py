import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.range_expansion.last_history_value"

    # ---------- 1. Situation check: wide day (range / 20-day mean range - 1 > 0), long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            rng = pd.to_numeric(df["high"], errors="coerce") - pd.to_numeric(df["low"], errors="coerce")
            mean_rng = rng.rolling(20, min_periods=20).mean()
            recomputed = (rng / mean_rng.replace(0, np.nan)) - 1.0
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            sit_long = (raw > 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((active & sit_long).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are wide days (range over its 20-day "
                           "mean range above 1) with a long forecast, as the plan's situation and side require."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_rows.append({
                    "coin": coin,
                    "day": ts.iloc[i].strftime("%Y-%m-%d"),
                    "ret": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "inreg": (rt[i] == "choppy") and (ra[i] == "calm"),
                })
        if coin_rows:
            cmean = float(np.mean([r["ret"] for r in coin_rows]))
            for r in coin_rows:
                r["ex"] = r["ret"] - cmean
            rows.extend(coin_rows)

    d = pd.DataFrame(rows, columns=["coin", "day", "ret", "fc", "inreg", "ex"])
    reg = d[d["inreg"].astype(bool)].dropna(subset=["fc", "ex"]) if len(d) else d
    pos = reg[reg["fc"] > 0] if len(reg) else reg

    n_cases = int(len(pos))
    n_days = int(pos["day"].nunique()) if n_cases else 0
    n_reg = int(len(reg))

    # Forecast-weighted mean excess return, t with cases of one day taken together
    wmean = None
    t = None
    if n_cases > 0 and pos["fc"].sum() > 0:
        wts = pos["fc"].values.astype(float)
        x = pos["ex"].values.astype(float)
        W = wts.sum()
        wmean = float((wts * x).sum() / W)
        dev = pd.Series(wts * (x - wmean)).groupby(pos["day"].values).sum().values
        D = len(dev)
        if D >= 2:
            var = (D / (D - 1.0)) * float((dev ** 2).sum()) / (W ** 2)
            if var > 0:
                t = float(wmean / np.sqrt(var))

    # Supporting check: Spearman over all in-regime grid bars
    rho = None
    if n_reg >= 3 and reg["fc"].nunique() > 1 and reg["ex"].nunique() > 1:
        r, _ = stats.spearmanr(reg["fc"].values, reg["ex"].values)
        if np.isfinite(r):
            rho = float(r)
    sup_pass = None if rho is None else bool(rho > 0)

    counts = {
        "forecast-positive grid cases": n_cases,
        "distinct days": n_days,
        "in-regime grid bars": n_reg,
    }

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided_by = (f"The plan's minimum of 30 forecast-positive grid cases on at least 20 distinct days is not reached "
                      f"({n_cases} cases on {n_days} days).")
    elif t is None:
        status = "inconclusive"
        decided_by = "The t of the forecast-weighted mean excess return could not be computed, so neither rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided_by = "The forecast-weighted mean excess 5-bar return has t >= 2 and the Spearman correlation is positive."
    elif t >= 2:
        status = "inconclusive"
        decided_by = "t >= 2 but the supporting Spearman correlation is not positive."
    elif t <= -2:
        status = "rejected"
        decided_by = "The forecast-weighted mean excess 5-bar return has t <= -2."
    else:
        status = "inconclusive"
        decided_by = "The t of the forecast-weighted mean excess 5-bar return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": "forecast-weighted mean excess 5-bar return on in-regime grid bars with forecast > 0",
            "value": wmean,
            "statistic": None if t is None else {"name": "t of the weighted mean, clustered by day", "value": t},
            "threshold": "confirm if t >= 2 (with positive Spearman); reject if t <= -2",
        },
        "supporting_check": {
            "name": "Spearman(forecast, excess 5-bar return) over all in-regime grid bars > 0",
            "value": rho,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": ("The coin's mean 5-bar return is taken over all its grid bars in all windows (in and out of regime), "
                    "the t uses the forecast-weighted deviations summed per UTC day with a D/(D-1) correction, and the "
                    "minimum 'fewer than 30 cases on fewer than 20 days' is read as requiring both at least 30 cases and "
                    "at least 20 distinct days, a shortfall giving 'not observable'."),
    }
