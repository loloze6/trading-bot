import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_DAYS = 30
    MIN_HALF = 15

    def _parse_comp(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str) and x.strip():
            try:
                v = json.loads(x)
                return v if isinstance(v, dict) else None
            except Exception:
                return None
        return None

    def raw_component(df, cid):
        col = "debug_info.components.%s.last_history_value" % cid
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, x in enumerate(vals):
                d = _parse_comp(x)
                if not d:
                    continue
                c = d.get(cid)
                if isinstance(c, dict):
                    v = c.get("last_history_value")
                    try:
                        out[i] = float(v) if v is not None else np.nan
                    except Exception:
                        pass
        return out

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fall = raw_component(df, "fall_usual")      # 1-day return / mean abs return (sign = day's return)
            depth = raw_component(df, "depth_below_ma")  # % distance of close to SMA200
            prev = np.concatenate([[np.nan], close[:-1]])
            dayret_px = close / prev - 1.0
            for i in range(len(df)):
                if f[i] == 0:
                    continue
                n_active += 1
                dr = fall[i] if np.isfinite(fall[i]) else dayret_px[i]
                dp = depth[i]
                if np.isfinite(dr) and np.isfinite(dp) and dr < 0 and dp < 0 and f[i] > 0:
                    n_agree += 1

    base_main = {
        "name": "mean unusual 3-bar move per long bet case",
        "value": None,
        "statistic": None,
        "threshold": "confirm: mean > 0 with day-clustered t >= 2 (and top-minus-bottom difference > 0); reject: t <= -2",
    }
    reading = ("Situation read from raw fall_usual (sign of the day's return) and depth_below_ma (<0 = close below SMA200) "
               "on bars with forecast != 0, expected long; a case is the first long bet (forecast rise >= 2 from its lowest "
               "positive level since the last bet, from 0 after flat, reset at each window start) in each 3-bar grid cell "
               "of its window, its return taken from that bet's close over 3 bars inside the window, minus the coin's mean "
               "non-overlapping 3-bar grid return over all its windows; the t clusters deviations by UTC day with a G/(G-1) "
               "correction; halves split by forecast at the signal ranked descending, n//2 each with the median case dropped "
               "when n is odd; the plan's day and half minimums are treated as minimum counts giving 'not observable'.")

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": base_main,
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0, "top half cases": 0, "bottom half cases": 0},
            "decided_by": "No bar has a non-zero forecast, so there are no cases (fewer than 30 distinct days).",
            "reading": reading,
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": base_main,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of active bars are long bets on a down day closing below the 200-day SMA, "
                           "as the plan's Fidelity situation requires (90%% needed)." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- cases ----------
    cases = []  # (coin, day, ret, forecast)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(close) - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            base = 0.0
            seen_cells = set()
            for i in range(len(df)):
                if f[i] <= 0:
                    base = 0.0
                    continue
                if f[i] - base >= BAND:
                    base = f[i]
                    cell = i // H
                    if cell in seen_cells:
                        continue
                    seen_cells.add(cell)
                    if i + H < len(df):
                        r = close[i + H] / close[i] - 1.0
                        if np.isfinite(r) and np.isfinite(drift.get(coin, np.nan)):
                            cases.append((coin, ts.iloc[i].normalize(), r - drift[coin], float(f[i])))
                else:
                    base = min(base, f[i])

    n = len(cases)
    u = np.array([c[2] for c in cases], dtype=float)
    fc = np.array([c[3] for c in cases], dtype=float)
    days = [c[1] for c in cases]
    n_days = len(set(days))

    mean_u = float(np.mean(u)) if n else None
    t_main = None
    if n >= 2 and n_days >= 2:
        dev = pd.Series(u - u.mean()).groupby(pd.Series(days)).sum().to_numpy()
        G = len(dev)
        var = (G / (G - 1)) * np.sum(dev ** 2) / n ** 2
        se = np.sqrt(var)
        t_main = float(mean_u / se) if se > 0 else None

    order = np.argsort(-fc, kind="mergesort") if n else np.array([], dtype=int)
    k = n // 2
    top = u[order[:k]] if n else np.array([])
    bot = u[order[n - k:]] if n else np.array([])
    diff = float(top.mean() - bot.mean()) if k > 0 else None
    welch = None
    if k >= 2:
        tt = stats.ttest_ind(top, bot, equal_var=False)
        welch = float(tt.statistic) if np.isfinite(tt.statistic) else None

    counts = {"cases": int(n), "distinct days": int(n_days),
              "top half cases": int(len(top)), "bottom half cases": int(len(bot))}
    main = {
        "name": "mean unusual 3-bar move per long bet case",
        "value": mean_u,
        "statistic": {"name": "day-clustered t", "value": t_main} if t_main is not None else None,
        "threshold": "confirm: mean > 0 with day-clustered t >= 2 (and top-minus-bottom difference > 0); reject: t <= -2",
    }
    sup_pass = (welch > 0) if welch is not None else None
    supporting = {"name": "top-half minus bottom-half mean unusual move (Welch t)",
                  "value": welch, "passed": sup_pass}
    sit = {"agreement": float(agreement), "passed": True}

    if n_days < MIN_DAYS or len(top) < MIN_HALF or len(bot) < MIN_HALF:
        if n_days < MIN_DAYS:
            why = "The cases fall on %d distinct days, fewer than the plan's 30." % n_days
        else:
            why = "A forecast half holds fewer than the plan's 15 cases (top %d, bottom %d)." % (len(top), len(bot))
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": supporting, "counts": counts, "decided_by": why, "reading": reading}

    if (t_main is not None and t_main <= -2) or (welch is not None and welch <= -2):
        status = "rejected"
        decided = ("Reject rule met: the main t is <= -2." if (t_main is not None and t_main <= -2)
                   else "Reject rule met: the top-minus-bottom difference has Welch t <= -2.")
    elif (mean_u is not None and mean_u > 0 and t_main is not None and t_main >= 2
          and diff is not None and diff > 0 and sup_pass):
        status = "confirmed"
        decided = "Confirm rule met: mean unusual move > 0 with t >= 2, and top-minus-bottom difference > 0 with Welch t > 0."
    else:
        status = "inconclusive"
        if mean_u is not None and mean_u > 0 and t_main is not None and t_main >= 2:
            decided = "Main measure meets the confirm rule but the top-minus-bottom check fails (difference or Welch t not > 0), so inconclusive."
        else:
            decided = "Neither confirm nor reject rule met (main t between -2 and 2 or mean not > 0), so inconclusive."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": supporting, "counts": counts, "decided_by": decided, "reading": reading}
