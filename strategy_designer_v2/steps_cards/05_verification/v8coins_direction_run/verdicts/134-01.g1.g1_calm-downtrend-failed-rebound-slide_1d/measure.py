import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAR = pd.Timedelta(days=1)

    def get_comp(df, cid, field="last_history_value"):
        col = f"debug_info.components.{cid}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                val = np.nan
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict) and isinstance(d.get(cid), dict):
                    try:
                        x = d[cid].get(field)
                        val = float(x) if x is not None else np.nan
                    except Exception:
                        val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    def sharp_fall_variants(close):
        r = close.pct_change()
        fall = r.shift(2)
        vals = []
        for end_shift in (2, 0, 3):
            for ddof in (1, 0):
                sd = r.rolling(20, min_periods=20).std(ddof=ddof).shift(end_shift)
                vals.append(fall / sd)
        v = pd.concat(vals, axis=1)
        computable = v.notna().any(axis=1)
        is_fall = (v <= -2.0 + 1e-9).any(axis=1)
        return is_fall, computable

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_uncomputable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            is_fall, computable = sharp_fall_variants(close)
            active = fc != 0
            act_comp = active & computable
            n_uncomputable += int((active & ~computable).sum())
            n_active += int(act_comp.sum())
            n_agree += int((act_comp & is_fall & (fc < 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    threshold_txt = ("confirm: slope > 0 with t >= 2 and supporting check passes; "
                     "reject: slope < 0 with t <= -2; minimum 30 cases on 30 distinct days")
    main_name = "slope of 10-bar excess return on slide value (day-clustered t)"
    reading = ("The sharp fall is recomputed from closes as the 1-bar return two bars back over the 20-bar std of "
               "daily returns, accepted under any of the usual std conventions (window ending at the fall day, at "
               "the bar, or the day before the fall; ddof 0 or 1), active bars without enough in-window history are "
               "left out of the agreement; cases are bars with regime 'trending', regime_trend 'falling' and "
               "regime_agitation 'calm' that have a slide value and an in-window 10-bar forward return, spaced per "
               "coin by at least 10 days in timestamp; the coin's mean 10-bar return uses the non-overlapping grid "
               "0,10,20,... of every window; the slope's t is cluster-robust by UTC day with a G/(G-1) correction; "
               "the supporting check uses the kept cases with forecast < -2 and fails if there are none.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": (f"Only {agreement:.1%} of the active bars are short bars two days after a fall of 2 or more "
                           "usual daily moves, below the 90 % the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, days, fcs = [], [], [], []
    for coin, wins in bars.items():
        # coin's mean 10-bar return over all windows (non-overlapping grid)
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        coin_mean = float(np.mean(grid_rets))

        cands = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            slide = get_comp(df, "slide").values
            sit = ((df["regime"].astype(str) == "trending")
                   & (df["regime_trend"].astype(str) == "falling")
                   & (df["regime_agitation"].astype(str) == "calm")).values
            for i in np.where(sit)[0]:
                if i + H >= len(c):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                if not np.isfinite(slide[i]):
                    continue
                cands.append((ts.iloc[i], slide[i], c[i + H] / c[i] - 1.0 - coin_mean,
                              fc[i] if np.isfinite(fc[i]) else 0.0))
        cands.sort(key=lambda z: z[0])
        last = None
        for t, s, e, f in cands:
            if last is None or t >= last + H * BAR:
                xs.append(s); ys.append(e); days.append(t.floor("D")); fcs.append(f)
                last = t

    n_cases = len(xs)
    n_days = len(set(days))
    counts = {"cases": n_cases, "distinct days": n_days}

    slope = None
    tstat = None
    if n_cases >= 3:
        x = np.asarray(xs, float); y = np.asarray(ys, float)
        xd = x - x.mean()
        sxx = float(np.sum(xd ** 2))
        if sxx > 0:
            slope = float(np.sum(xd * (y - y.mean())) / sxx)
            a = y.mean() - slope * x.mean()
            res = y - a - slope * x
            score = pd.Series(xd * res).groupby(pd.Series(days).values).sum()
            G = len(score)
            if G > 1:
                var = float(np.sum(score.values ** 2)) / sxx ** 2 * G / (G - 1)
                if var > 0:
                    tstat = float(slope / np.sqrt(var))

    bet = np.asarray(fcs, float) < -2 if n_cases else np.array([], bool)
    if n_cases and bet.sum() > 0:
        sup_val = float(np.mean(-np.asarray(ys, float)[bet]))
        sup_pass = bool(sup_val > 0)
    else:
        sup_val = None
        sup_pass = False
    counts["bet cases (forecast < -2)"] = int(bet.sum()) if n_cases else 0

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = (f"The plan's minimum is not reached: {n_cases} cases on {n_days} distinct days "
                   "(30 cases on 30 distinct days needed).")
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the bets' mean short-side excess return is above 0."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: a deeper slide is followed by a higher 10-bar excess return."
    elif slope > 0 and tstat >= 2:
        status = "inconclusive"
        decided = "The slope confirms (t >= 2) but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if tstat is None else {"name": "slope t, cases summed per day", "value": tstat},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "mean short-side 10-bar excess return on cases with forecast < -2",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
