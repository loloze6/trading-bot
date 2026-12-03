import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 7
    BAND = 2.0
    COMP = "below_monthly_low"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _parse_comp(v):
        if v is None:
            return np.nan
        if isinstance(v, float) and np.isnan(v):
            return np.nan
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return np.nan
        if isinstance(v, dict):
            c = v.get(COMP)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    return float(x) if x is not None else np.nan
                except Exception:
                    return np.nan
        return np.nan

    def raw_values(df):
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_parse_comp).astype(float)
        # fallback from prices, inside the window only: percent distance from prior 30-bar closing low
        close = pd.to_numeric(df["close"], errors="coerce")
        prior_low = close.shift(1).rolling(30, min_periods=30).min()
        recomputed = (close / prior_low - 1.0) * 100.0
        return raw.fillna(recomputed)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = raw_values(df)
            active = f != 0
            situ = (raw < 0) & (f > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess 7-bar return of the bets in the regime (over the coin's mean 7-bar return)"
    threshold = "confirm: t >= 2 and slope > 0 with >= 30 cases; reject: t <= -2 with >= 30 cases"
    reading = ("Bets are long forecast rises of >= 2 points from the lowest level since the last bet (from 0 after a flat), "
               "only on bars with regime_trend 'falling' and regime_agitation 'agitated', the first such bet per 7-bar cell "
               "(cells counted from each window's first row) kept and dropped if its 7-bar return leaves the window; "
               "the coin's drift is its mean 7-bar grid return over all its windows; t is clustered by signal day "
               "(deviations summed per day, K/(K-1) correction); the minimums read as at least 30 cases and at least "
               "20 distinct days, either missing giving 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with the close below the "
                           "prior 30-day closing low (raw distance < 0), as the Fidelity's situation requires."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, excess, forecast)
    for coin, wins in bars.items():
        # coin drift: mean 7-bar grid return over all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                r = c[p + H] / c[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").to_numpy()
            n = len(df)
            ref = 0.0
            taken_cells = set()
            for i in range(n):
                fi = f[i]
                is_bet = False
                if fi <= 0:
                    ref = 0.0
                else:
                    if fi - ref >= BAND:
                        is_bet = True
                        ref = fi
                    else:
                        ref = min(ref, fi)
                if not is_bet:
                    continue
                if not (rt[i] == "falling" and ra[i] == "agitated"):
                    continue
                cell = i // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if i + H >= n:
                    continue
                r = c[i + H] / c[i] - 1.0
                if not np.isfinite(r):
                    continue
                cases.append((days[i], r - drift, fi))

    n_cases = len(cases)
    n_days = len(set(d for d, _, _ in cases))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = None
    t_val = None
    slope = None
    if n_cases > 0:
        x = np.array([e for _, e, _ in cases], dtype=float)
        fc = np.array([q for _, _, q in cases], dtype=float)
        dd = pd.Series(x - x.mean(), index=pd.Index([d for d, _, _ in cases]))
        mean_ex = float(x.mean())
        K = n_days
        if K > 1:
            s = dd.groupby(level=0).sum().to_numpy()
            var = (K / (K - 1.0)) * np.sum(s ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            if se > 0:
                t_val = float(mean_ex / se)
        if n_cases > 2 and np.std(fc) > 0:
            slope = float(stats.linregress(fc, x).slope)

    slope_pass = None if slope is None else bool(slope > 0)

    def result(status, decided):
        return {
            "status": status,
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": mean_ex,
                             "statistic": ({"name": "t of the mean, cases summed per day", "value": t_val}
                                           if t_val is not None else None),
                             "threshold": threshold},
            "supporting_check": {"name": "slope of excess 7-bar return on the signal-bar forecast",
                                 "value": slope, "passed": slope_pass},
            "counts": counts,
            "decided_by": decided,
            "reading": reading,
        }

    if n_cases < 30 or n_days < 20:
        return result("not observable",
                      "The plan's minimum of 30 cases on 20 distinct days is not reached (%d cases on %d days)."
                      % (n_cases, n_days))
    if t_val is None:
        return result("inconclusive", "The t could not be computed (zero spread), so neither the confirm nor the reject rule is met.")
    if t_val >= 2 and slope_pass:
        return result("confirmed", "Mean excess return t >= 2 and the slope above 0, with at least 30 cases.")
    if t_val <= -2:
        return result("rejected", "Mean excess return t <= -2 with at least 30 cases.")
    if t_val >= 2:
        return result("inconclusive", "t >= 2 but the slope is at or below 0 (or undefined), which the plan calls inconclusive.")
    return result("inconclusive", "t lies between -2 and 2, which the plan calls inconclusive.")
