import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    BAND = 2.0
    MIN_CASES = 50
    MIN_DAYS = 40

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                return None
        return None

    def _component(df, cid, key="last_history_value"):
        col = "debug_info.components.%s.%s" % (cid, key)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                d = _parse(v)
                val = np.nan
                if isinstance(d, dict) and isinstance(d.get(cid), dict):
                    x = d[cid].get(key)
                    try:
                        val = float(x) if x is not None else np.nan
                    except Exception:
                        val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    def _bets(fc):
        # holding-period bets: a rise of |forecast| on its side of at least the band
        # from its lowest level on that side since the last bet (0 after flat / side change)
        is_bet = np.zeros(len(fc), dtype=bool)
        side, level = 0, 0.0
        for i, f in enumerate(fc):
            if not np.isfinite(f) or f == 0:
                side, level = 0, 0.0
                continue
            s = 1 if f > 0 else -1
            a = abs(f)
            if s != side:
                side, level = s, 0.0
            if a - level >= BAND:
                is_bet[i] = True
                level = a
            else:
                level = min(level, a)
        return is_bet

    n_active = 0
    n_agree = 0
    case_rows = []

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        # normal 2-bar drift of the coin: non-overlapping grid over all windows
        grid_rets = []
        prepared = {}
        for w in sorted(wins.keys()):
            df = wins[w].reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce")
            fwd = close.shift(-H) / close - 1.0
            grid = fwd.iloc[::H].dropna()
            grid_rets.extend(grid.tolist())
            prepared[w] = (df, close, fwd)
        drift = float(np.mean(grid_rets)) if len(grid_rets) else np.nan

        for w, (df, close, fwd) in prepared.items():
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            high = pd.to_numeric(df["high"], errors="coerce")
            low = pd.to_numeric(df["low"], errors="coerce")
            rng = high - low

            # situation from raw component values, prices as fallback
            loc = _component(df, "loc")
            cmp_ = _component(df, "cmp")
            loc_px = (close - low) / rng.replace(0, np.nan)
            cmp_px = 1.0 - rng / rng.rolling(20, min_periods=20).mean()
            loc = loc.where(loc.notna(), loc_px)
            cmp_ = cmp_.where(cmp_.notna(), cmp_px)
            situation = ((cmp_ > 0.0) & (loc >= 0.8 - 1e-12)).fillna(False).values

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

            # cases: short bets, at most one per non-overlapping 2-bar grid cell
            is_bet = _bets(fc)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            seen_cells = set()
            for i in range(len(df)):
                if not (is_bet[i] and fc[i] < 0):
                    continue
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                r = fwd.iloc[i]
                if not np.isfinite(r) or not np.isfinite(drift):
                    continue
                case_rows.append({
                    "coin": coin,
                    "day": ts.iloc[i].floor("D"),
                    "u": -(float(r) - drift),
                    "absf": abs(float(fc[i])),
                })

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.9

    reading = ("Cases are short bets (a rise of the short forecast of at least 2 points, per the holding-period rule), "
               "the first per non-overlapping 2-bar grid cell of each window, measured from the signal close over 2 bars "
               "against the coin's mean 2-bar grid return over all its windows; all coins present in the record are used "
               "(even those not in the plan's list); the supporting check compares cases strictly above vs strictly below "
               "the median |forecast|.")

    thr = "t >= 2 confirms (with >= 50 cases on >= 40 days and the supporting check), t <= -2 rejects"
    mm_name = "mean unusual 2-bar move in the short direction (minus return less drift)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Only %.1f%% of the active bars are short bets on days with range below its 20-day mean and "
                           "close in the top fifth of the range (90%% needed)." % (100 * agreement)),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "u", "absf"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_u = float(cases["u"].mean()) if n_cases else None
    t = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["u"] - cases["u"].mean()
        s = dev.groupby(cases["day"]).sum().values
        D = len(s)
        var = (s ** 2).sum() * D / (D - 1)
        se = np.sqrt(var) / n_cases
        t = float(mean_u / se) if se > 0 else None

    sup_val, sup_pass = None, None
    if n_cases:
        med = cases["absf"].median()
        hi = cases.loc[cases["absf"] > med, "u"]
        lo = cases.loc[cases["absf"] < med, "u"]
        if len(hi) and len(lo):
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"cases": n_cases, "days": n_days}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = "Minimum not reached: %d cases on %d days (need at least 50 cases on at least 40 days)." % (n_cases, n_days)
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed (zero standard error)."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule: t >= 2 with at least 50 cases on at least 40 days, and the supporting check passes."
    elif t <= -2:
        status = "rejected"
        decided = "Reject rule: t <= -2 with at least 50 cases on at least 40 days."
    elif t >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: a confirming t with the supporting check failing."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": mm_name,
            "value": mean_u,
            "statistic": ({"name": "t of the mean, same-day cases summed", "value": t} if t is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean unusual move above-median |forecast| minus below-median",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
