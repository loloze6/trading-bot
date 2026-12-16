import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "swing_excess"
    H = 20
    BAND = 2.0
    MIN_CASES = 30
    VOL_P, BASE_P = 10, 60

    def _parse_comp(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _raw_values(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            raw = pd.to_numeric(df[col], errors="coerce").astype(float)
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_parse_comp).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index, dtype=float)
        # Fallback where the component is not recorded: recompute from prices (inside the window).
        r = df["close"].astype(float).pct_change()
        s10 = r.rolling(VOL_P, min_periods=VOL_P).std()
        s60 = r.rolling(BASE_P, min_periods=BASE_P).std()
        rec = s10 / s60 - 1.0
        rec = rec.where(s60 > 0)
        return raw.where(raw.notna(), rec)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin in sorted(bars.keys()):
        for win in bars[coin].keys():
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            if "timestamp" in df.columns:
                df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
                df = df.sort_values("timestamp").reset_index(drop=True)
            else:
                df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float)
            raw = _raw_values(df)
            active = fc != 0
            agree = active & (raw > 0) & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
            prepared[(coin, win)] = (df, fc)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "mean unusual 20-day move in the short direction (net of the coin's mean 20-day return)"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 on >= 30 cases and slope < 0; reject: t <= -2 on >= 30 cases"
    reading = ("A case is the first bet (short forecast deepening >= 2 points below its shallowest short level since the "
               "last bet, reset to 0 when flat and at each window start) in each 20-bar grid cell counted from the "
               "window's first row, with its 20-bar forward return required to end inside the window; the drift is the "
               "coin's mean 20-bar return on the non-overlapping grid of all its windows; the t clusters cases by UTC "
               "day with a G/(G-1) correction; the slope regresses (return - drift) on |forecast| at the signal bar.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the 10-day return "
                           "std exceeds the 60-day one, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. drift per coin ----------
    drift = {}
    for coin in sorted(bars.keys()):
        rets = []
        for (c, w), (df, fc) in prepared.items():
            if c != coin:
                continue
            close = df["close"].astype(float).values
            for p in range(0, len(close) - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. cases ----------
    cases = []  # (day, unusual_short, adj_ret, abs_forecast)
    for (coin, win) in sorted(prepared.keys(), key=lambda k: (k[0], str(k[1]))):
        df, fc = prepared[(coin, win)]
        close = df["close"].astype(float).values
        f = fc.values
        n = len(f)
        ref = 0.0
        bet_bars = []
        for i in range(n):
            m = -f[i] if f[i] < 0 else 0.0
            if m <= 0:
                ref = 0.0
                continue
            if m - ref >= BAND - 1e-12:
                bet_bars.append(i)
                ref = m
            else:
                ref = min(ref, m)
        seen_cells = set()
        for i in bet_bars:
            cell = i // H
            if cell in seen_cells:
                continue
            seen_cells.add(cell)
            if i + H >= n:
                continue
            a, b = close[i], close[i + H]
            if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                continue
            d = drift.get(coin, np.nan)
            if not np.isfinite(d):
                continue
            ret = b / a - 1.0
            adj = ret - d
            if "timestamp" in df.columns and pd.notna(df["timestamp"].iloc[i]):
                day = str(df["timestamp"].iloc[i].date())
            else:
                day = "%s_%s_%d" % (coin, win, i)
            cases.append((day, -adj, adj, abs(f[i])))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    G = len(days)

    mean_u = None
    t_val = None
    if n_cases > 0:
        u = np.array([c[1] for c in cases], dtype=float)
        mean_u = float(u.mean())
        if G > 1:
            dev = pd.Series(u - mean_u, index=[c[0] for c in cases]).groupby(level=0).sum().values
            var = (G / (G - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
            se = np.sqrt(var)
            t_val = float(mean_u / se) if se > 0 else None

    slope = None
    if n_cases >= 3:
        x = np.array([c[3] for c in cases], dtype=float)
        y = np.array([c[2] for c in cases], dtype=float)
        if np.std(x) > 0:
            slope = float(stats.linregress(x, y).slope)
    slope_pass = (slope is not None) and (slope < 0)

    counts = {"cases": n_cases, "days with cases": G}
    main = {"name": main_name, "value": mean_u,
            "statistic": ({"name": "t of the mean, cases of a day together", "value": t_val} if t_val is not None else None),
            "threshold": threshold}
    supp = {"name": "slope of drift-adjusted 20-day return on |forecast|", "value": slope,
            "passed": (slope_pass if slope is not None else None)}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 30 cases (%d), the plan's minimum count, so the data could not show the idea." % n_cases
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and mean_u > 0 and slope_pass:
        status = "confirmed"
        decided = "Mean unusual move in the short direction is above 0 with t >= 2 on at least 30 cases, and the supporting slope is below 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "Mean unusual move in the short direction has t <= -2 on at least 30 cases: the coin beats its drift after the swing rises."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting slope is not below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
