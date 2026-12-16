import json
import math
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_DAYS = 30

    def _comp(df, cid, key="last_history_value"):
        flat = f"debug_info.components.{cid}.{key}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, v in enumerate(vals):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(cid)
                    if isinstance(c, dict) and key in c:
                        try:
                            x = c[key]
                            out[i] = float(x) if x is not None else np.nan
                        except Exception:
                            pass
        return pd.Series(out)

    # ---------- situation check + cases ----------
    n_active_det = 0
    n_agree = 0
    cases = []  # dicts: coin, day, ret, absf
    coin_grid_rets = {}

    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for wname, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = df0.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            vol = pd.to_numeric(df["volume"], errors="coerce").values.astype(float)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)

            # thin volume: recorded raw log volume ratio, else recomputed from prices
            raw = _comp(df, "thin_volume").values.astype(float)
            vs = pd.Series(vol)
            prior_mean = vs.shift(1).rolling(30, min_periods=30).mean().values
            with np.errstate(divide="ignore", invalid="ignore"):
                recomputed = np.log(vol / prior_mean)
            lvr = np.where(np.isfinite(raw), raw, recomputed)

            prev_close = np.concatenate([[np.nan], close[:-1]])
            up_det = np.isfinite(prev_close) & np.isfinite(close)
            up = up_det & (close > prev_close)
            thin_det = np.isfinite(lvr)
            thin = thin_det & (lvr < 0)

            active = f != 0
            det = active & up_det & thin_det
            n_active_det += int(det.sum())
            n_agree += int((det & up & thin & (f < 0)).sum())

            # non-overlapping grid returns for drift
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)

            # short bets
            prev_side = 0
            low = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                fi = f[i]
                if fi < 0:
                    m = -fi
                    if prev_side != -1:
                        low = 0.0
                    if m - low >= BAND:
                        bet[i] = True
                        low = m
                    else:
                        low = min(low, m)
                    prev_side = -1
                elif fi > 0:
                    prev_side = 1
                    low = 0.0
                else:
                    prev_side = 0
                    low = 0.0

            # one case per grid cell: first bet in the cell
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                day = ts.iloc[t].floor("D") if pd.notna(ts.iloc[t]) else None
                if day is None:
                    continue
                coin_cases.append({"coin": coin, "day": str(day.date()),
                                   "ret": close[t + H] / close[t] - 1.0,
                                   "absf": abs(f[t])})
        coin_grid_rets[coin] = grid_rets
        drift = float(np.mean(grid_rets)) if len(grid_rets) > 0 else np.nan
        for c in coin_cases:
            if np.isfinite(drift):
                c["um"] = -(c["ret"] - drift)
                cases.append(c)

    agreement = (n_agree / n_active_det) if n_active_det > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Situation = close above the previous close in the same window and the recorded log volume ratio "
               "(recomputed from volumes where not recorded) below 0, short side, with bars whose previous close or "
               "30-day volume mean cannot be known left out of the agreement; a case is the first short bet "
               "(forecast falling at least 2 points from its least-short level since the last bet, from 0 after flat "
               "or a side change) in each 5-bar grid cell of a window; drift is the coin's mean non-overlapping 5-bar "
               "return pooled over its windows; t is clustered by calendar day of the signal; the stronger half is "
               "|forecast| strictly above the median, the weaker half at or below it; fewer than 30 case-days gives "
               "'not observable'.")

    main_name = "mean short-direction unusual 5-bar move per case (vs coin drift)"
    threshold = "confirm: mean > 0 with t >= 2 over >= 30 case-days and supporting check passes; reject: t <= -2 over >= 30 case-days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"case-days": None},
            "decided_by": (f"Only {agreement:.1%} of active bars are thin up days (close up, volume below its prior "
                           f"30-day mean) with a short forecast, below the 90% needed: the config does not short "
                           f"exactly the plan's situation."),
            "reading": reading,
        }

    n_cases = len(cases)
    days = sorted(set(c["day"] for c in cases))
    n_days = len(days)

    mean_um = None
    tval = None
    if n_cases > 0:
        x = np.array([c["um"] for c in cases], dtype=float)
        mean_um = float(x.mean())
        if n_days >= 2:
            dev = x - mean_um
            per_day = {}
            for c, d in zip(cases, dev):
                per_day[c["day"]] = per_day.get(c["day"], 0.0) + d
            s = np.array(list(per_day.values()))
            var = float(np.sum(s ** 2)) * n_days / (n_days - 1) / (n_cases ** 2)
            se = math.sqrt(var) if var > 0 else 0.0
            tval = float(mean_um / se) if se > 0 else None

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        absf = np.array([c["absf"] for c in cases], dtype=float)
        x = np.array([c["um"] for c in cases], dtype=float)
        med = float(np.median(absf))
        strong = x[absf > med]
        weak = x[absf <= med]
        if len(strong) > 0 and len(weak) > 0:
            sup_val = float(strong.mean() - weak.mean())
            sup_pass = bool(sup_val >= 0)

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case-days, below the plan's minimum of 30."
    elif tval is not None and tval >= 2 and mean_um > 0:
        if sup_pass is True:
            status = "confirmed"
            decided = "Mean short-direction unusual move above 0 with t >= 2 over at least 30 case-days, and the stronger half does at least as well as the weaker half."
        else:
            status = "inconclusive"
            decided = "A confirming t (>= 2, mean > 0) but the stronger half does worse than the weaker half (or the split could not be made)."
    elif tval is not None and tval <= -2:
        status = "rejected"
        decided = "Mean short-direction unusual move has t <= -2 over at least 30 case-days: thin up days are followed by moves above the coin's drift."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or cannot be computed) with at least 30 case-days."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_um,
            "statistic": ({"name": "t of the mean, cases of one day pooled", "value": tval} if tval is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "stronger-half minus weaker-half mean unusual move (split at median |forecast|)",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"case-days": int(n_days), "cases": int(n_cases)},
        "decided_by": decided,
        "reading": reading,
    }
