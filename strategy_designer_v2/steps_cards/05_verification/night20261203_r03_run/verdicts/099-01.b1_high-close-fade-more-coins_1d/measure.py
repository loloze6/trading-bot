import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    FC = "forecast"
    RAW = "debug_info.components.close_loc.last_history_value"
    H = 2

    # ---------- 1. Situation check: close location above the day's low, short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d[FC], errors="coerce")
            hi = pd.to_numeric(d["high"], errors="coerce")
            lo = pd.to_numeric(d["low"], errors="coerce")
            cl = pd.to_numeric(d["close"], errors="coerce")
            rng = hi - lo
            loc_px = (cl - lo) / rng.where(rng > 0)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), loc_px)
            else:
                raw = loc_px
            active = fc.notna() & (fc != 0)
            situation = raw.notna() & (raw > 0)
            agree = active & situation & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "Welch t of top minus bottom |forecast| tercile mean 2-day return (rising calm, 2-bar grid)"
    thr = "confirm: t <= -2 with middle tercile between; reject: t >= +2; otherwise inconclusive"
    reading = ("Terciles of |forecast| are assigned within each coin-window (rank-based, ties broken by time order) "
               "among its rising-calm grid bars, then pooled across coin-windows for the Welch t, following the plan's "
               "'comparing within one coin-period'; the grid is positions 0, 2, 4, ... of each window's rows, a bar is "
               "in the regime when regime_trend is 'rising' and regime_agitation is 'calm', and 'between' allows either order.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars with the close above the "
                           "day's low (or there are no active bars), so the config does not do what the Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    groups = {0: [], 1: [], 2: []}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            cl = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d[FC], errors="coerce").values
            tr = d["regime_trend"].astype(str).values
            ag = d["regime_agitation"].astype(str).values
            n = len(d)
            rows = []
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if tr[i] != "rising" or ag[i] != "calm":
                    continue
                if not (np.isfinite(cl[i]) and np.isfinite(cl[i + H]) and np.isfinite(fc[i])) or cl[i] == 0:
                    continue
                rows.append((i, abs(fc[i]), cl[i + H] / cl[i] - 1.0))
            if len(rows) < 3:
                continue
            g = pd.DataFrame(rows, columns=["i", "absf", "ret"])
            r = g["absf"].rank(method="first")
            g["terc"] = pd.qcut(r, 3, labels=[0, 1, 2]).astype(int)
            for k in (0, 1, 2):
                groups[k].extend(g.loc[g["terc"] == k, "ret"].tolist())

    bot = np.array(groups[0], dtype=float)
    mid = np.array(groups[1], dtype=float)
    top = np.array(groups[2], dtype=float)
    counts = {
        "grid cases bottom tercile": int(len(bot)),
        "grid cases middle tercile": int(len(mid)),
        "grid cases top tercile": int(len(top)),
        "grid cases total": int(len(bot) + len(mid) + len(top)),
    }
    sit = {"agreement": float(agreement), "passed": True}

    if min(len(bot), len(mid), len(top)) < 30 or counts["grid cases total"] < 90:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "middle tercile mean between bottom and top", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 30 grid cases per tercile (90 in total) is not reached.",
            "reading": reading,
        }

    diff = float(top.mean() - bot.mean())
    t = stats.ttest_ind(top, bot, equal_var=False).statistic
    t = float(t) if np.isfinite(t) else None
    mb, mm, mt = float(bot.mean()), float(mid.mean()), float(top.mean())
    supp = bool(min(mb, mt) <= mm <= max(mb, mt))

    if t is not None and t <= -2 and supp:
        status = "confirmed"
        dec = "Top-minus-bottom t <= -2 and the middle tercile's mean lies between the bottom and top means."
    elif t is not None and t >= 2:
        status = "rejected"
        dec = "Top-minus-bottom t >= +2: high closes are followed by stronger 2-day returns than low closes."
    elif t is not None and t <= -2:
        status = "inconclusive"
        dec = "t <= -2 but the middle tercile is out of order, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        dec = "The top-minus-bottom t lies between -2 and +2 (or is undefined), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": diff,
                         "statistic": None if t is None else {"name": "Welch t", "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "middle tercile mean between bottom and top", "value": mm, "passed": supp},
        "counts": counts,
        "decided_by": dec,
        "reading": reading,
    }
