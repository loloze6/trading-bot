import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 8
    BAND = 2.0
    RAW = "debug_info.components.quiet_fall.last_history_value"
    MIN_CASES = 300
    MIN_DAYS = 100

    def quiet_hours(df):
        """Recompute 'quiet hour' (30-day slot volume below the median hour), from volume only.
        Returns float array: 1 quiet, 0 busy, nan when fewer than 20 days of history in the window."""
        ts = pd.to_datetime(df["timestamp"], utc=True)
        day = ts.dt.floor("D")
        hour = ts.dt.hour.values
        vol = pd.to_numeric(df["volume"], errors="coerce").values
        tmp = pd.DataFrame({"day": day.values, "hour": hour, "vol": vol})
        P = tmp.pivot_table(index="day", columns="hour", values="vol", aggfunc="mean")
        P = P.reindex(columns=range(24))
        full_days = pd.date_range(P.index.min(), P.index.max(), freq="D", tz=P.index.tz)
        P = P.reindex(full_days)
        R = P.rolling(30, min_periods=20).mean().values  # mean over days d-29..d, per slot
        day_pos = pd.Index(full_days).get_indexer(day.values)
        n = len(df)
        out = np.full(n, np.nan)
        slots = np.arange(24)
        for i in range(n):
            d = day_pos[i]
            h = hour[i]
            if d < 1:
                continue
            cur = R[d]
            prev = R[d - 1]
            means = np.where(slots <= h, cur, prev)  # later slots not yet seen today
            if np.isnan(means).any():
                continue
            med = np.median(means)
            out[i] = 1.0 if means[h] < med else 0.0
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(len(df), np.nan))
            close = pd.to_numeric(df["close"], errors="coerce").values
            opn = pd.to_numeric(df["open"], errors="coerce").values
            q = quiet_hours(df)
            # where volume history is too short, fall back on the component's own raw value
            q_fb = np.where(np.isnan(q), (np.nan_to_num(raw, nan=0.0) > 0).astype(float), q)
            quiet = q_fb > 0.5
            n = len(df)
            fell = np.zeros(n, dtype=bool)
            start = None
            for i in range(n):
                if quiet[i]:
                    if start is None:
                        start = i
                    ref = close[start - 1] if start >= 1 else opn[start]
                    if np.isfinite(ref) and np.isfinite(close[i]) and ref > 0:
                        fell[i] = close[i] / ref - 1.0 < 0
                else:
                    start = None
            situation = quiet & fell
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    main_name = "mean unusual 8-bar move per case (long), drift removed"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars of a quiet-hour run "
                           "that fell (quiet hours recomputed from 30-day slot volume, fall from closes)."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, forecast, unusual)
    for coin, wins in bars.items():
        # normal 8-bar drift of the coin over all its windows, non-overlapping grid
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            fwd = np.full(n, np.nan)
            if n > H:
                fwd[: n - H] = close[H:] / close[: n - H] - 1.0
            g = fwd[np.arange(0, n, H)]
            grid_rets.extend(g[np.isfinite(g)].tolist())
            prepared.append((df, fwd))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for df, fwd in prepared:
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            bet = np.zeros(n, dtype=int)
            side = 0
            base = 0.0
            for i in range(n):
                f = fc[i]
                s = 1 if f > 0 else (-1 if f < 0 else 0)
                if s == 0:
                    side = 0
                    base = 0.0
                    continue
                if s != side:
                    side = s
                    base = 0.0
                a = abs(f)
                if a - base >= BAND:
                    bet[i] = s
                    base = a
                else:
                    base = min(base, a)
            seen_cells = set()
            for i in np.where(bet != 0)[0]:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if not np.isfinite(fwd[i]):
                    continue
                d = int(bet[i])
                if d <= 0:  # the idea's side is long only
                    continue
                unusual = d * (fwd[i] - drift)
                cases.append((ts.iloc[i].floor("D"), float(fc[i]), float(unusual)))

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "fc", "u"])
        n_days = int(cdf["day"].nunique())
    else:
        cdf = pd.DataFrame(columns=["day", "fc", "u"])
        n_days = 0
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_u = float(cdf["u"].mean()) if n_cases > 0 else None
    t_val = None
    if n_cases > 1:
        dev = cdf["u"] - mean_u
        day_sums = dev.groupby(cdf["day"]).sum().values
        se = np.sqrt(np.sum(day_sums ** 2)) / n_cases
        t_val = float(mean_u / se) if se > 0 else None
    rho = None
    if n_cases > 2 and cdf["fc"].nunique() > 1 and cdf["u"].nunique() > 1:
        r = stats.spearmanr(cdf["fc"].values, cdf["u"].values).correlation
        rho = float(r) if np.isfinite(r) else None
    sup_pass = None if rho is None else bool(rho > 0)

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of {MIN_CASES} cases over {MIN_DAYS} distinct days is not reached "
                   f"({n_cases} cases, {n_days} days).")
    elif mean_u is not None and t_val is not None and mean_u > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 and the Spearman correlation is above 0."
    elif mean_u is not None and t_val is not None and mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2."
    elif t_val is not None and t_val >= 2 and not sup_pass:
        status = "inconclusive"
        decided = "The t is confirming but the Spearman correlation is 0 or below, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t with each day's cases as one piece of evidence",
                                                     "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "Spearman(forecast at signal bar, unusual move) > 0",
                             "value": rho, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first long bet (forecast rise >= 2 points from its lowest level since the last bet, "
                    "from 0 after a flat) in each 8-bar grid cell counted from each window's first row; the drift is "
                    "the coin's mean 8-bar return on that grid over all its windows; the day-clustered t uses no "
                    "small-sample correction; the situation check recomputes quiet hours from timestamp-hour volume "
                    "over 30 days (falling back on raw > 0 where a window has under 20 days of history) and the fall "
                    "from the close before the quiet run; fewer than 300 cases or 100 days is reported as "
                    "'not observable'."),
    }
