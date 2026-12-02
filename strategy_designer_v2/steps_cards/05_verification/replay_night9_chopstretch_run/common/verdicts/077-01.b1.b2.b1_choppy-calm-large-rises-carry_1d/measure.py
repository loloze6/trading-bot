import json
import ast
import numpy as np
import pandas as pd
from scipy import stats

H = 7
BAND = 2.0
VSR_THRESHOLD = 2.0
COMP = "swing_rise"


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if val is None:
        return None
    if isinstance(val, float) and np.isnan(val):
        return None
    if isinstance(val, str):
        s = val.strip()
        if not s:
            return None
        try:
            return json.loads(s)
        except Exception:
            try:
                return ast.literal_eval(s)
            except Exception:
                return None
    return None


def _component_series(df, comp, field):
    flat = "debug_info.components.%s.%s" % (comp, field)
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
    out = []
    if "debug_info.components" in df.columns:
        for v in df["debug_info.components"].tolist():
            d = _parse_components(v)
            x = np.nan
            if isinstance(d, dict):
                c = d.get(comp)
                if isinstance(c, dict) and field in c:
                    try:
                        x = float(c[field])
                    except Exception:
                        x = np.nan
            out.append(x)
        return pd.Series(out, dtype=float)
    return pd.Series([np.nan] * len(df), dtype=float)


def _to_days(ts):
    if pd.api.types.is_numeric_dtype(ts):
        mx = float(np.nanmax(ts.values)) if len(ts) else 0.0
        unit = "ms" if mx > 1e11 else "s"
        t = pd.to_datetime(ts, unit=unit, utc=True)
    else:
        t = pd.to_datetime(ts, utc=True)
    return t.dt.strftime("%Y-%m-%d").reset_index(drop=True)


def _vsr_from_prices(close):
    ret14 = close / close.shift(14) - 1.0
    sd30 = close.pct_change().rolling(30, min_periods=30).std(ddof=1)
    return ret14 / (sd30 * np.sqrt(14.0))


def _bets(fc):
    """Bar indices where the forecast rises on the long side by at least the band
    from its lowest long level since the last bet (from 0 after flat / side change)."""
    bets = []
    side = 0
    low = 0.0
    for i, f in enumerate(fc):
        if not np.isfinite(f) or f == 0:
            side = 0
            low = 0.0
            continue
        s = 1 if f > 0 else -1
        a = abs(f)
        if s != side:
            side = s
            low = 0.0
        if a - low >= BAND - 1e-12:
            if s == 1:
                bets.append(i)
            low = a
        else:
            low = min(low, a)
    return bets


def measure(bars):
    reading = ("Situation checked as the raw 14-day swing-scaled return (swing_rise last_history_value, "
               "recomputed from closes only where unrecorded) >= 2.0 with a positive forecast, the choppy-calm "
               "profile left to code; cases are long bets (forecast rise >= 2 points from its low since the last "
               "bet, from 0 after flat) kept once per 7-bar grid cell from each window's first row with the 7-bar "
               "return inside the window; drift is the coin's mean non-overlapping 7-bar return over all its windows; "
               "the day-clustered t sums deviations per UTC day with a G/(G-1) correction; the minimum counts "
               "(30 cases, 20 days) are applied as 'not observable'.")

    n_active = 0
    n_agree = 0
    cases = []  # (unusual, entry_pp, day)

    for coin, wins in bars.items():
        # normal drift of the coin: non-overlapping 7-bar returns over all windows
        drift_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).reset_index(drop=True)
            n = len(df)
            for p in range(0, n - H, H):
                c0, c1 = close.iloc[p], close.iloc[p + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    drift_rets.append(c1 / c0 - 1.0)
            prepared.append((df, close, fc))

        drift = float(np.mean(drift_rets)) if drift_rets else np.nan

        for df, close, fc in prepared:
            n = len(df)
            lhv = _component_series(df, COMP, "last_history_value")
            ppv = _component_series(df, COMP, "post_pipeline_value")
            vsr_px = _vsr_from_prices(close)
            vsr = lhv.where(lhv.notna(), vsr_px)

            # situation check
            act = fc.values != 0
            n_active += int(act.sum())
            ok = act & (fc.values > 0) & (vsr.values >= VSR_THRESHOLD)
            n_agree += int(ok.sum())

            # cases
            days = _to_days(df["timestamp"])
            used_cells = set()
            for i in _bets(fc.values.astype(float)):
                cell = i // H
                if cell in used_cells:
                    continue
                used_cells.add(cell)
                if i + H >= n:
                    continue
                c0, c1 = close.iloc[i], close.iloc[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0) or not np.isfinite(drift):
                    continue
                unusual = (c1 / c0 - 1.0) - drift
                cases.append((float(unusual), float(ppv.iloc[i]) if np.isfinite(ppv.iloc[i]) else np.nan,
                              days.iloc[i]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean unusual 7-bar move of long cases (return minus coin's normal 7-bar drift)"
    thr = "confirm: mean > 0 with t >= 2 (and correlation > 0); reject: mean < 0 with t <= -2"
    sup_name = "correlation of entry swing_rise post_pipeline_value with unusual move"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with the 14-day "
                           "swing-scaled return at or above 2 (agreement %.3f): the config does not trade the "
                           "plan's situation on its side." % agreement),
            "reading": reading,
        }

    x = np.array([c[0] for c in cases], dtype=float)
    pp = np.array([c[1] for c in cases], dtype=float)
    dys = [c[2] for c in cases]
    n_cases = int(len(x))
    n_days = int(len(set(dys)))

    mean = float(np.mean(x)) if n_cases > 0 else None
    t = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(x - x.mean()).groupby(pd.Series(dys)).sum().values
        G = len(dev)
        var = (G / (G - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t = float(mean / se)

    corr = None
    m = np.isfinite(pp) & np.isfinite(x)
    if m.sum() >= 3 and np.std(pp[m]) > 0 and np.std(x[m]) > 0:
        corr = float(stats.pearsonr(pp[m], x[m])[0])
    corr_pass = None if corr is None else bool(corr > 0)

    counts = {"cases": n_cases, "distinct days": n_days}
    sit = {"agreement": None if agreement is None else float(agreement), "passed": passed}
    mm = {"name": main_name, "value": mean,
          "statistic": None if t is None else {"name": "t of the mean, cases of one day taken together", "value": t},
          "threshold": thr}
    sc = {"name": sup_name, "value": corr, "passed": corr_pass}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = ("The plan's minimum is not reached: %d cases (needs 30) on %d distinct days (needs 20)."
                   % (n_cases, n_days))
    elif t is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and t >= 2:
        if corr_pass:
            status = "confirmed"
            decided = "Mean unusual move positive with t >= 2 and the supporting correlation above 0: the confirm rule."
        else:
            status = "inconclusive"
            decided = "A confirming t with a correlation of 0 or below (or not computable) is inconclusive by the plan."
    elif mean < 0 and t <= -2:
        status = "rejected"
        decided = "Mean unusual move negative with t <= -2: the reject rule."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2: inconclusive by the plan."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": mm,
        "supporting_check": sc,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
