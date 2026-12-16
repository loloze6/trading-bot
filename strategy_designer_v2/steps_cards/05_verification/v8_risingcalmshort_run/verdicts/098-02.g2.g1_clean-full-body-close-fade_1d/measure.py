import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    MIN_CASES = 30

    def _comp_series(df, comp_id, field="last_history_value"):
        """Raw recorded value of a strategy component, NaN where not recorded."""
        flat = f"debug_info.components.{comp_id}.{field}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, dict):
                    x = c.get(field)
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        out[i] = np.nan
        return out

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            o = df["open"].to_numpy(dtype=float)
            h = df["high"].to_numpy(dtype=float)
            l = df["low"].to_numpy(dtype=float)
            c = df["close"].to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            rng = h - l
            with np.errstate(divide="ignore", invalid="ignore"):
                loc_p = np.where(rng > 0, (c - l) / rng, np.nan)
                body_p = np.where(rng > 0, (c - o) / rng, np.nan)  # signed: an up body
            loc_r = _comp_series(df, "close_at_high")
            body_r = _comp_series(df, "body_share")
            loc = np.where(np.isfinite(loc_r), loc_r, loc_p)
            body_abs = np.where(np.isfinite(body_r), np.abs(body_r), np.abs(body_p))
            up = c > o
            situation = (np.nan_to_num(loc, nan=-1.0) >= 0.95 - 1e-12) & \
                        (np.nan_to_num(body_abs, nan=-1.0) >= 0.9 - 1e-12) & up
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (f < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean unusual 3-bar fall after signal bars (forecast to -2 or below from flat)"
    threshold = "mean > 0 with t >= 2 over at least 30 cases (confirm); mean < 0 with t <= -2 over at least 30 cases (reject)"
    reading = ("A signal bar is a bar with forecast <= -2 whose previous bar in the window had forecast 0 (a window's first "
               "bar counts as coming from flat), the first such bar per 3-bar grid cell from the window's first row is "
               "kept, the situation is close location >= 0.95 and an up body >= 0.9 of the range (recorded raw values where "
               "present, else from prices), drift is the mean of each coin's non-overlapping 3-bar returns over all its "
               "windows, the forecast's size is its absolute value, and the day-clustered t uses per-day sums of "
               "deviations with a D/(D-1) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars on a full up-body day "
                           "closing in the top 5 % of its range, as the plan's Fidelity situation requires."
                           if n_active > 0 else "The forecast is never non-zero, so the config does not trade the plan's situation."),
            "reading": reading,
        }

    # ---------- criterion ----------
    cases = []  # (day, unusual_fall, |forecast|)
    for coin, wins in bars.items():
        grid_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = df["close"].to_numpy(dtype=float)
            n = len(c)
            for p in range(0, n - H, H):
                if c[p] > 0 and np.isfinite(c[p]) and np.isfinite(c[p + H]):
                    grid_rets.append(c[p + H] / c[p] - 1.0)
            per_win.append(df)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for df in per_win:
            c = df["close"].to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(c)
            seen_cells = set()
            for t in range(n):
                prev = f[t - 1] if t > 0 else 0.0
                if not (f[t] <= -2 and prev == 0):
                    continue
                cell = t // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                unusual_fall = -(r - drift)
                day = ts.iloc[t].normalize() if pd.notna(ts.iloc[t]) else None
                cases.append((str(day), unusual_fall, abs(f[t])))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "days": n_days}

    mean_val = None
    t_val = None
    rho = None
    if n_cases > 0:
        x = np.array([v for _, v, _ in cases], dtype=float)
        mean_val = float(x.mean())
        if n_days > 1:
            dev = pd.Series(x - mean_val, index=[d for d, _, _ in cases]).groupby(level=0).sum().to_numpy()
            var = (dev ** 2).sum() / (n_cases ** 2) * (n_days / (n_days - 1))
            se = np.sqrt(var)
            t_val = float(mean_val / se) if se > 0 else None
        if n_cases > 2:
            sz = np.array([s for _, _, s in cases], dtype=float)
            if np.std(sz) > 0 and np.std(x) > 0:
                r_, _ = stats.spearmanr(sz, x)
                rho = float(r_) if np.isfinite(r_) else None
    sup_passed = (rho is not None and rho > 0) if n_cases > 2 else None

    main = {"name": main_name, "value": mean_val,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None),
            "threshold": threshold}
    sup = {"name": "Spearman correlation of |forecast| with the unusual fall", "value": rho, "passed": sup_passed}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} cases, fewer than the plan's minimum of 30."
    elif t_val is not None and mean_val > 0 and t_val >= 2 and sup_passed:
        status = "confirmed"
        decided = "The mean unusual fall is positive with t >= 2 over at least 30 cases, and the Spearman correlation is above 0."
    elif t_val is not None and mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual fall is negative with t <= -2 over at least 30 cases: these days are followed by rises beyond drift."
    else:
        status = "inconclusive"
        if t_val is not None and mean_val > 0 and t_val >= 2:
            decided = "A confirming t whose Spearman correlation between forecast size and unusual fall is not above 0."
        else:
            decided = "The t lies between -2 and 2 (or cannot be computed), meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
