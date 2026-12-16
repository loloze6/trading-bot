import json
import math

import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    COMP = "slip"
    MIN_CASES = 100
    MIN_DAYS = 60

    def _to_dict(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def _raw_component(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _to_dict(v)
                x = np.nan
                if d is not None:
                    c = _to_dict(d.get(COMP))
                    if c is not None and c.get("last_history_value") is not None:
                        try:
                            x = float(c.get("last_history_value"))
                        except Exception:
                            x = np.nan
                vals.append(x)
            return pd.Series(vals, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    def _ts(s):
        if pd.api.types.is_numeric_dtype(s):
            med = float(np.nanmedian(s.values.astype(float))) if len(s) else 0.0
            unit = "ms" if med > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = _raw_component(df)
            # fallback where the component is not recorded: distance below the 20-bar closing high
            fallback = close / close.rolling(20, min_periods=1).max() - 1.0
            raw = raw.where(raw.notna(), fallback)
            active = fc != 0
            situ = raw < -1e-12  # close below its 20-day highest close
            side_ok = fc < 0  # expected side: short (a fall)
            n_active += int(active.sum())
            n_agree += int((active & situ & side_ok).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "OLS slope of 10-bar excess return on |forecast| (rising calm, forecast < 0, grid 0,10,20,...)"
    threshold = "confirm: slope < 0 with t <= -2 and deepest third mean excess < 0; reject: slope > 0 with t >= +2"
    sup_name = "mean excess 10-bar return of deepest third of cases (largest |forecast|) below 0"
    reading = ("Cases are grid bars (positions 0,10,20,... per window) with regime_trend 'rising', regime_agitation 'calm', "
               "forecast < 0 and a 10-bar forward close inside the window; the coin's mean 10-bar return is the mean over "
               "the same non-overlapping grid of all its windows; the deepest third is the round(n/3) cases with the largest "
               "|forecast| (stable sort); the plan's 'fewer is inconclusive' minimum is reported as 'not observable' per the workflow.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars where the close sits below "
                           "its 20-day highest close, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin's mean 10-bar return over all windows (holding the coin)
    coin_mean = {}
    rows = []
    for coin, wins in bars.items():
        all_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = _ts(df["timestamp"])
            rt = df["regime_trend"].astype(str).str.lower().values
            ra = df["regime_agitation"].astype(str).str.lower().values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0 and rt[i] == "rising" and ra[i] == "calm":
                    day = ts.iloc[i]
                    day = day.strftime("%Y-%m-%d") if pd.notna(day) else None
                    coin_rows.append((coin, r, abs(float(f)), day))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan
        for (c, r, a, d) in coin_rows:
            if np.isfinite(coin_mean[coin]):
                rows.append({"coin": c, "excess": r - coin_mean[coin], "absf": a, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "excess", "absf", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].dropna().nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    slope = None
    tval = None
    sup_val = None
    sup_pass = None
    if n_cases >= 3 and cases["absf"].nunique() > 1:
        lr = stats.linregress(cases["absf"].values, cases["excess"].values)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    if n_cases >= 1:
        k = max(1, int(round(n_cases / 3.0)))
        deep = cases.sort_values("absf", ascending=False, kind="mergesort").head(k)
        sup_val = float(deep["excess"].mean())
        sup_pass = bool(sup_val < 0)

    main = {
        "name": main_name,
        "value": slope,
        "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
        "threshold": threshold,
    }
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}
    sit = {"agreement": agreement, "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        missing = []
        if n_cases < MIN_CASES:
            missing.append("%d cases (< 100)" % n_cases)
        if n_days < MIN_DAYS:
            missing.append("%d distinct days (< 60)" % n_days)
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": main,
            "supporting_check": sup,
            "counts": counts,
            "decided_by": "The plan's minimum of 100 cases on 60 distinct days is not reached: " + ", ".join(missing) + ".",
            "reading": reading,
        }

    if slope is not None and tval is not None and slope < 0 and tval <= -2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the slope is negative with t <= -2 and the deepest third's mean excess return is below 0."
    elif slope is not None and tval is not None and slope > 0 and tval >= 2:
        status = "rejected"
        decided = "Reject: the slope is positive with t >= +2, deeper slips are followed by better 10-day returns."
    elif slope is not None and tval is not None and slope < 0 and tval <= -2:
        status = "inconclusive"
        decided = "Inconclusive: a confirming slope (t <= -2) but the deepest third's mean excess return is at or above 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's |t| is below 2 (or undefined), meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
