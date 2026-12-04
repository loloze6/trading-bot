import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"
    BAND = 2.0
    H = 3

    def _raw_component(df):
        n = len(df)
        flat = f"debug_info.components.{COMP}.last_history_value"
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if flat in df.columns:
            out = pd.to_numeric(df[flat], errors="coerce").astype(float)
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].tolist():
                x = np.nan
                try:
                    d = v
                    if isinstance(d, str):
                        d = json.loads(d)
                    if isinstance(d, dict):
                        c = d.get(COMP)
                        if isinstance(c, dict):
                            lv = c.get("last_history_value")
                            if lv is not None:
                                x = float(lv)
                except Exception:
                    x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        # where not recorded, recompute from prices (inside the window only)
        close = df["close"].astype(float)
        r1 = close / close.shift(1) - 1.0
        base = r1.abs().rolling(20, min_periods=20).mean()
        recomputed = r1 / base.replace(0, np.nan)
        out = out.where(out.notna(), recomputed)
        return out

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _raw_component(df)
            active = f.notna() & (f != 0)
            situ = raw.notna() & (raw < 0) & (f > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 3-bar unusual return on signal forecast"
    threshold = "confirm: slope t >= 2 with mean unusual move > 0; reject: slope t <= -2"
    reading = ("Cases are bets (forecast rise of at least 2 from its lowest long level since the last bet, "
               "reset at 0) on bars with regime_trend 'choppy' and regime_agitation 'agitated', the first such "
               "bet in each 3-bar grid cell (positions 0,3,6,... per window), dropped when close[t+3] is outside "
               "the window; normal drift is the coin's mean non-overlapping 3-bar return over all its windows "
               "pooled; the slope is OLS with intercept and its t uses a day-clustered standard error "
               "(G/(G-1) correction); minimum counts are read as at least 100 cases and at least 60 distinct days.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": ("Fewer than 90% of the active bars are down days (raw scaled return < 0) with a long "
                           "forecast, as the Fidelity's situation and side require."
                           if agreement is not None else
                           "No active bar in the record: the forecast never takes the plan's situation."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # normal drift of the coin: mean non-overlapping 3-bar return over all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).to_numpy()
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").astype(float).fillna(0.0).to_numpy()
            c = df["close"].astype(float).to_numpy()
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            n = len(df)

            # bets on the long side
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            for t in range(n):
                ft = f[t]
                if ft <= 0:
                    low = 0.0
                    continue
                if ft - low >= BAND:
                    bet[t] = True
                    low = ft
                else:
                    low = min(low, ft)

            seen_cells = set()
            for t in range(n):
                if not bet[t]:
                    continue
                if not (rt[t] == "choppy" and ra[t] == "agitated"):
                    continue
                cell = t // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H])) or c[t] == 0:
                    continue
                ret = c[t + H] / c[t] - 1.0
                xs.append(float(f[t]))
                ys.append(ret - drift)
                days.append(ts.iloc[t])

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days)))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_unusual = float(np.mean(y)) if n_cases > 0 else None
    supp_pass = (mean_unusual > 0) if mean_unusual is not None else None

    slope = None
    t_stat = None
    if n_cases >= 3:
        xbar = x.mean()
        dx = x - xbar
        sxx = float(np.sum(dx * dx))
        if sxx > 0:
            slope = float(np.sum(dx * (y - y.mean())) / sxx)
            intercept = y.mean() - slope * xbar
            e = y - intercept - slope * x
            sc = pd.Series(dx * e).groupby(pd.Index(days)).sum().to_numpy()
            G = len(sc)
            if G > 1:
                var = float(np.sum(sc ** 2)) / (sxx ** 2) * G / (G - 1)
                if var > 0:
                    t_stat = float(slope / np.sqrt(var))

    main = {
        "name": main_name,
        "value": slope,
        "statistic": ({"name": "slope t, clustered by day", "value": t_stat} if t_stat is not None else None),
        "threshold": threshold,
    }
    supporting = {"name": "mean unusual move of the cases (long side)", "value": mean_unusual,
                  "passed": supp_pass}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan's minimum of 100 cases on at least 60 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_stat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_stat >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean unusual move is above 0 (confirm rule)."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "A confirming slope t with a mean unusual move at or below 0 is inconclusive."
    elif t_stat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
