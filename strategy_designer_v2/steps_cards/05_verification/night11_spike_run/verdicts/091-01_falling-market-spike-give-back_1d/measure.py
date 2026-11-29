import numpy as np
import pandas as pd

H = 3
BAND = 2.0
COMP = "debug_info.components.rise_usual.last_history_value"
ACTIVE_REGIMES = {"unknown", "falling"}


def _to_day(ts):
    s = pd.Series(ts)
    if np.issubdtype(s.dtype, np.number):
        mx = s.abs().max()
        unit = "ms" if mx > 1e11 else "s"
        t = pd.to_datetime(s, unit=unit, utc=True)
    else:
        t = pd.to_datetime(s, utc=True)
    return t.dt.floor("D").dt.strftime("%Y-%m-%d").values


def _bets(f):
    """Bars where the forecast rises on its side by at least the band (holding-period bet)."""
    out = np.zeros(len(f), dtype=bool)
    side = 0
    ref = 0.0
    for i, v in enumerate(f):
        if not np.isfinite(v) or v == 0:
            side, ref = 0, 0.0
            continue
        s = 1 if v > 0 else -1
        m = abs(v)
        if s != side:
            side, ref = s, 0.0
        if m - ref >= BAND:
            out[i] = True
            ref = m
        else:
            ref = min(ref, m)
    return out


def measure(bars):
    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce")
            ret1 = (close / close.shift(1) - 1).values
            if COMP in df.columns:
                raw = pd.to_numeric(df[COMP], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            rise = np.where(np.isfinite(raw), raw, ret1)
            reg = df["regime"].astype(str).str.lower().values
            falling = np.isin(reg, list(ACTIVE_REGIMES))
            situ = falling & np.isfinite(rise) & (rise > 0)
            act = f != 0
            n_active += int(act.sum())
            n_agree += int((act & situ & (f < 0)).sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean unusual 3-bar move of the short cases",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 confirms (with size check), t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"distinct days with cases": 0, "cases": 0},
            "decided_by": "The record has no active bar, so no case exists and fewer than 30 distinct days with cases.",
            "reading": "With no active bar the agreement is undefined and the idea could not be shown.",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the active bars are up days in the falling profile with a short forecast, as the Fidelity's situation and side require.",
            "reading": "Falling profile read as the regime with a strategy ('unknown'), up day as a positive raw rise_usual value (daily return where unrecorded).",
        }

    # ---------- drift per coin ----------
    drift = {}
    for coin, wins in bars.items():
        rs = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rs.append(c[p + H] / c[p] - 1)
        drift[coin] = float(np.mean(rs)) if rs else np.nan

    # ---------- cases ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            days = _to_day(df["timestamp"].values)
            bet = _bets(f) & (f < 0)
            n = len(df)
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + idx[0]
                if t + H >= n or not (np.isfinite(c[t]) and np.isfinite(c[t + H])) or c[t] <= 0:
                    continue
                if not np.isfinite(drift[coin]):
                    continue
                r = c[t + H] / c[t] - 1
                u = -(r - drift[coin])
                rows.append((days[t], u, abs(f[t])))

    n_cases = len(rows)
    cases = pd.DataFrame(rows, columns=["day", "u", "absf"])
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_u = float(cases["u"].mean()) if n_cases else None
    tval = None
    if n_cases and n_days >= 2:
        d = cases["u"] - mean_u
        D = d.groupby(cases["day"]).sum().values
        var = (D ** 2).sum() * n_days / (n_days - 1)
        se = np.sqrt(var) / n_cases
        tval = float(mean_u / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases:
        med = cases["absf"].median()
        big = cases.loc[cases["absf"] > med, "u"]
        small = cases.loc[cases["absf"] <= med, "u"]
        if len(big) and len(small):
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"distinct days with cases": n_days, "cases": int(n_cases)}
    reading = ("Falling profile read as the regime with a strategy ('unknown') and up day as a positive raw rise_usual; "
               "a case is the first short bet (forecast rise of >= 2 points) in each 3-bar grid cell from the window's first row, "
               "the larger-rise half is the cases with absolute forecast strictly above the median, and the plan's "
               "'fewer than 30 distinct days' minimum is reported as not observable.")

    main = {"name": "mean unusual 3-bar move of the short cases",
            "value": mean_u,
            "statistic": {"name": "t of the mean, cases of one day summed", "value": tval} if tval is not None else None,
            "threshold": "t >= 2 with a positive mean confirms (with size check); t <= -2 with a negative mean rejects"}
    sup = {"name": "mean unusual move, larger-rise half minus smaller-rise half",
           "value": sup_val, "passed": sup_pass}

    if n_days < 30 or tval is None:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, fewer than the plan's minimum of 30."
    elif mean_u > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 and the larger-rise half gives back more."
    elif mean_u > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The mean unusual move is positive with t >= 2 but the size check fails."
    elif mean_u < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2: large rises in falling markets carry on."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
