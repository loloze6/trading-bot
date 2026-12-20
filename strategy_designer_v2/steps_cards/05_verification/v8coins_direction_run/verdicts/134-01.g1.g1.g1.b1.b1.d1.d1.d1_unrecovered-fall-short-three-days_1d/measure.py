import json
import numpy as np
import pandas as pd


def _component_value(cell, comp_id, key="last_history_value"):
    """Read a component's recorded value from the debug_info.components cell (dict or JSON string)."""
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
    c = d.get(comp_id)
    if not isinstance(c, dict):
        return np.nan
    v = c.get(key)
    try:
        return float(v)
    except Exception:
        return np.nan


def _slide_raw(df):
    """Recorded raw value of the 'slide' component (2-bar vol-scaled return), NaN where absent."""
    col = "debug_info.components.slide.last_history_value"
    if col in df.columns:
        return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
    if "debug_info.components" in df.columns:
        return np.array([_component_value(c, "slide") for c in df["debug_info.components"]], dtype=float)
    return np.full(len(df), np.nan)


def _short_bets(f):
    """Bars where the forecast makes a short bet: a rise of its short size of >= 2 points from its
    lowest short size since its last bet (from 0 after a flat, a long, or the window's start)."""
    bets = np.zeros(len(f), dtype=bool)
    ref = 0.0
    for i, v in enumerate(f):
        if not np.isfinite(v) or v >= 0:
            ref = 0.0
            continue
        m = -v
        if m < ref:
            ref = m
        if m - ref >= 2.0 - 1e-12:
            bets[i] = True
            ref = m
    return bets


def measure(bars):
    H = 3
    BAND = 2.0

    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)

            r1 = close.pct_change()
            vol = r1.rolling(20, min_periods=20).std()
            vs1 = (r1 / vol).to_numpy(dtype=float)  # 1-bar return in usual 20-day moves
            sharp_lag2 = np.full(len(df), np.nan)
            if len(df) > 2:
                sharp_lag2[2:] = vs1[:-2]
            sharp = np.where(np.isfinite(sharp_lag2), sharp_lag2 <= -2.0, np.nan)
            # fallback where prices of the window cannot give the value: the detector's own decision
            reg = df["regime"].astype(str).to_numpy() if "regime" in df.columns else np.array([""] * len(df))
            sharp_fb = (reg == "trending")
            sharp_b = np.where(np.isfinite(sharp), sharp == 1, sharp_fb)

            c = close.to_numpy(dtype=float)
            below = np.full(len(df), np.nan)
            if len(df) > 2:
                below[2:] = (c[2:] < c[:-2]).astype(float)
            slide = _slide_raw(df)
            below = np.where(np.isfinite(below), below, np.where(np.isfinite(slide), (slide < 0).astype(float), np.nan))
            below_b = below == 1

            active = fc != 0
            situ = sharp_b & below_b & (fc < 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean unusual short-side 3-bar move per case"
    threshold = "confirm: mean > 0 with t >= 2 and check passing; reject: mean < 0 with t <= -2"
    reading = ("Situation recomputed from prices (1-bar return two bars ago over the 20-bar std of daily returns <= -2, "
               "close below the close two bars earlier, forecast negative), falling back to the detector's 'trending' "
               "regime and the recorded slide value where the window's prices are too short; cases are the first short "
               "bet in each 3-bar grid cell of a window; the median split excludes cases exactly at the median; t is "
               "clustered by UTC day with a G/(G-1) correction; fewer than 30 case days gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in the situation on the short side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars two days after a fall of "
                           "2 usual moves or more with the close still below the fall day's close."
                           if n_active > 0 else "The forecast is never active, so the config never takes the plan's situation."),
            "reading": reading,
        }

    # ---------------- 2. Criterion ----------------
    rows = []
    for coin, wins in bars.items():
        drift_samples = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            # normal drift: non-overlapping 3-bar returns on the window's grid
            for i in range(0, n - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    drift_samples.append(c[i + H] / c[i] - 1.0)
            bets = _short_bets(fc)
            for cell_start in range(0, n, H):
                idx = [j for j in range(cell_start, min(cell_start + H, n)) if bets[j]]
                if not idx:
                    continue
                j = idx[0]
                if j + H >= n or not (np.isfinite(c[j]) and np.isfinite(c[j + H])) or c[j] <= 0:
                    continue
                coin_cases.append((ts.iloc[j].strftime("%Y-%m-%d"), c[j + H] / c[j] - 1.0, abs(fc[j])))
        if not coin_cases or not drift_samples:
            continue
        drift = float(np.mean(drift_samples))
        for day, r, af in coin_cases:
            rows.append({"day": day, "unusual": -(r - drift), "absf": af, "coin": coin})

    cases = pd.DataFrame(rows, columns=["day", "unusual", "absf", "coin"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct case days": n_days, "cases": n_cases}

    mean_u = float(cases["unusual"].mean()) if n_cases else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["unusual"] - mean_u
        s = dev.groupby(cases["day"]).sum().to_numpy(dtype=float)
        G = len(s)
        var = (G / (G - 1)) * np.sum(s ** 2) / (n_cases ** 2)
        if var > 0:
            t_val = float(mean_u / np.sqrt(var))

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = float(cases["absf"].median())
        above = cases.loc[cases["absf"] > med, "unusual"]
        below = cases.loc[cases["absf"] < med, "unusual"]
        if len(above) > 0 and len(below) > 0:
            sup_val = float(above.mean() - below.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    stat = {"name": "t of the mean, cases clustered by day", "value": t_val} if t_val is not None else None
    main = {"name": main_name, "value": mean_u, "statistic": stat, "threshold": threshold}
    support = {"name": "above-median |forecast| cases minus below-median cases, mean unusual short move",
               "value": sup_val, "passed": sup_pass}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct case days, below the plan's minimum of 30."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t cannot be computed (no spread across days), so neither rule is met."
    elif mean_u > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual short-side move is positive with t >= 2 and above-median cases beat below-median ones."
    elif mean_u > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual short-side move is negative with t <= -2: the coin rises more than its drift."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
