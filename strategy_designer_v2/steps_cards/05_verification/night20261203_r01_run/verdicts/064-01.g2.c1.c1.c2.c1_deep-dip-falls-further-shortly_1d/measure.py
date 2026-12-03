import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    COMP = "fall10"
    MIN_DAYS = 30

    def _raw_component(df):
        """Raw last_history_value of fall10, recomputed from closes where it is not recorded."""
        n = len(df)
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        flat_col = "debug_info.components.%s.last_history_value" % COMP
        if flat_col in df.columns:
            raw = pd.to_numeric(df[flat_col], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                x = np.nan
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        lv = c.get("last_history_value")
                        try:
                            x = float(lv) if lv is not None else np.nan
                        except Exception:
                            x = np.nan
                vals.append(x)
            raw = pd.Series(vals, index=df.index, dtype=float)
        close = pd.to_numeric(df["close"], errors="coerce")
        recomputed = close / close.shift(10) - 1.0
        raw = raw.where(raw.notna(), recomputed)
        return raw

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_component(df)
            active = fc.notna() & (fc != 0) & raw.notna()
            n_active += int(active.sum())
            n_agree += int((active & (raw < 0) & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "|forecast|-weighted mean drift-removed 3-bar return in the short's direction"
    thr = "confirm: mean > 0 with t >= 2 and correlation > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars where the coin's 10-day return is negative, as the plan's situation requires.",
            "reading": "Agreement is the share of active bars (forecast != 0, with a known 10-day return) where the raw 10-day return is below 0 and the forecast is short; the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        # drift: mean non-overlapping 3-bar return over all windows of the coin
        all_r = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            grid = np.arange(0, n, H)
            for i in grid:
                if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] != 0:
                    all_r.append(close[i + H] / close[i] - 1.0)
            per_win.append(df)
        if len(all_r) == 0:
            continue
        drift = float(np.mean(all_r))
        for df in per_win:
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(fc[i]) and fc[i] < 0):
                    continue
                if not (trend[i] == "rising" and agit[i] == "agitated"):
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] != 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                ex = r - drift
                rows.append({
                    "day": ts.iloc[i].strftime("%Y-%m-%d"),
                    "fc": float(fc[i]),
                    "w": abs(float(fc[i])),
                    "ex": ex,
                    "y": -ex,
                })

    n_cases = len(rows)
    cases = pd.DataFrame(rows) if n_cases else pd.DataFrame(columns=["day", "fc", "w", "ex", "y"])
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": int(n_cases), "distinct days": n_days}

    reading = ("Cases are grid bars (positions 0,3,6,... of each window) with forecast < 0 and regime_trend 'rising' and "
               "regime_agitation 'agitated' and a close 3 bars later in the window; drift is the coin's mean non-overlapping "
               "3-bar return over all its windows; the t is the weighted mean over a day-clustered standard error "
               "(weighted deviations summed per UTC day, G/(G-1) correction); the correlation is unweighted Pearson between "
               "forecast and drift-removed return; the plan's 'at least 30 cases on distinct days' is read as at least 30 distinct days.")

    if n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "correlation of forecast with drift-removed 3-bar return", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "Fewer than the plan's minimum of 30 cases on distinct days.",
            "reading": reading,
        }

    w = cases["w"].values.astype(float)
    y = cases["y"].values.astype(float)
    sw = w.sum()
    m = float((w * y).sum() / sw)
    cases["dev"] = w * (y - m)
    per_day = cases.groupby("day")["dev"].sum().values
    G = len(per_day)
    var = (per_day ** 2).sum() / (sw ** 2) * (G / (G - 1.0))
    se = float(np.sqrt(var))
    t = float(m / se) if se > 0 else float("nan")

    fcv = cases["fc"].values.astype(float)
    exv = cases["ex"].values.astype(float)
    if np.std(fcv) > 0 and np.std(exv) > 0:
        corr = float(np.corrcoef(fcv, exv)[0, 1])
    else:
        corr = float("nan")
    corr_pass = bool(np.isfinite(corr) and corr > 0)

    if np.isfinite(t) and m > 0 and t >= 2:
        if corr_pass:
            status = "confirmed"
            decided = "Weighted mean excess fall is above 0 with t >= 2 and the supporting correlation is above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "A confirming t >= 2 with a correlation at or below 0 is inconclusive by the plan."
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "Weighted mean excess move in the short's direction is below 0 with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": m,
            "statistic": {"name": "t of weighted mean, cases of one day summed", "value": t if np.isfinite(t) else None},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "correlation of forecast with drift-removed 3-bar return",
            "value": corr if np.isfinite(corr) else None,
            "passed": corr_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
