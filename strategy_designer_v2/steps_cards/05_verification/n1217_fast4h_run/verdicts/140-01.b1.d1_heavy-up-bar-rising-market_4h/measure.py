import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 6
    BAND = 2.0
    HEAVY = 1.5
    EPS = 1e-9

    def _parse_components(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str) and x.strip():
            for loader in (json.loads, ast.literal_eval):
                try:
                    v = loader(x)
                    if isinstance(v, dict):
                        return v
                except Exception:
                    pass
        return None

    def _vol_log_recorded(df):
        col = "debug_info.components.vol_log.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, x in enumerate(vals):
                d = _parse_components(x)
                if not d:
                    continue
                comp = d.get("vol_log")
                if isinstance(comp, dict):
                    v = comp.get("last_history_value")
                    try:
                        out[i] = float(v)
                    except (TypeError, ValueError):
                        pass
        return out

    # ---------- 1. situation check + case collection ----------
    n_active = 0
    n_agree = 0
    case_rows = []      # (coin, ts, fwd_ret, forecast)
    drift = {}

    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            vol = pd.to_numeric(df["volume"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns \
                else np.array(["unknown"] * len(df))
            n = len(df)

            # up bar: close above previous close (inside the window only)
            prev = np.r_[np.nan, close[:-1]]
            up = close > prev

            # heavy: volume / mean of prior 30 bars >= 1.5, recorded vol_log where present
            vlog = _vol_log_recorded(df)
            prior_mean = pd.Series(vol).shift(1).rolling(30, min_periods=30).mean().to_numpy()
            with np.errstate(divide="ignore", invalid="ignore"):
                ratio_re = vol / prior_mean
            ratio = np.where(np.isfinite(vlog), np.exp(vlog), ratio_re)
            heavy = np.where(np.isfinite(ratio), ratio >= HEAVY - EPS, False)

            situation = up & heavy
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            # non-overlapping 6-bar returns for the coin's normal drift
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)

            # bets: a rise of the long forecast of at least the band from its low since the last bet
            ref = 0.0
            seen_cells = set()
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                is_bet = (f - ref) >= BAND - EPS
                if is_bet:
                    ref = f
                else:
                    ref = min(ref, f)
                    continue
                if trend[i] != "rising":
                    continue
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                coin_cases.append((coin, ts.iloc[i], close[i + H] / close[i] - 1.0, f))
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan
        case_rows.extend(coin_cases)

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "mean unusual 6-bar move of the cases (long), day-pooled t"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2"
    reading = ("Cases are the bets (long forecast rising at least 2 points from its low since the last bet, "
               "or from 0 after a flat), first per 6-bar grid cell of each window, kept only on bars whose "
               "regime_trend is 'rising' since the plan's book is flat outside it; the day-pooled t uses "
               "per-day sums of deviations with a D/(D-1) correction; heavy volume uses the recorded vol_log "
               "raw value (recomputed from prices where missing).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of the plan's "
                           "situation (close above the previous close with volume at least 1.5 times the "
                           "prior 30-bar mean)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    u, fcs, days = [], [], []
    for coin, t, r, f in case_rows:
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        u.append(r - d)
        fcs.append(f)
        days.append(t.strftime("%Y-%m-%d"))
    u = np.asarray(u, dtype=float)
    fcs = np.asarray(fcs, dtype=float)
    n_cases = int(len(u))
    n_days = int(len(set(days)))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_u = float(u.mean()) if n_cases else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(u - u.mean()).groupby(pd.Series(days)).sum().to_numpy()
        var_mean = (dev ** 2).sum() / (n_cases ** 2) * (n_days / (n_days - 1))
        se = np.sqrt(var_mean)
        t_val = float(mean_u / se) if se > 0 else None

    sup_val, sup_pass = None, None
    if n_cases:
        med = np.median(fcs)
        hi, lo = u[fcs > med], u[fcs <= med]
        if len(hi) and len(lo):
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    stat = {"name": "t of the mean, cases of one day pooled", "value": t_val} if t_val is not None else None
    main = {"name": main_name, "value": mean_u, "statistic": stat, "threshold": threshold}
    support = {"name": "mean unusual move above-median forecast minus at-or-below-median",
               "value": sup_val, "passed": sup_pass}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = (f"The plan's minimum counts are not reached ({n_cases} cases against 100, "
                   f"{n_days} distinct days against 50).")
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed (zero spread), so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 and the above-minus-below-median difference is > 0."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
