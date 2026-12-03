import json
import numpy as np
import pandas as pd
from scipy import stats


def _component_raw(df, comp_id):
    """Raw value (last_history_value) of a strategy component, NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % comp_id
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, v in enumerate(df["debug_info.components"].tolist()):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict) and isinstance(d.get(comp_id), dict):
            x = d[comp_id].get("last_history_value")
            try:
                out[i] = float(x)
            except (TypeError, ValueError):
                pass
    return out


def _clustered_t(x, days):
    x = np.asarray(x, dtype=float)
    n = len(x)
    if n < 2:
        return None
    m = x.mean()
    dev = pd.Series(x - m).groupby(np.asarray(days)).sum().to_numpy()
    g = len(dev)
    if g < 2:
        return None
    var = (dev ** 2).sum() / (n ** 2) * (g / (g - 1.0))
    if not np.isfinite(var) or var <= 0:
        return None
    return float(m / np.sqrt(var))


def measure(bars):
    band = 2.0
    active_total = 0
    active_ok = 0
    cases = []  # (unusual_move, |forecast|, day)

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        # coin drift: mean of within-window daily returns over all windows
        all_rets = []
        prepared = {}
        for w in sorted(wins.keys()):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            nxt = np.full(len(close), np.nan)
            if len(close) > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0
            all_rets.extend([r for r in nxt if np.isfinite(r)])
            prepared[w] = (df, close, fc, nxt)
        drift = float(np.mean(all_rets)) if all_rets else np.nan

        for w in sorted(prepared.keys()):
            df, close, fc, nxt = prepared[w]
            n = len(close)
            raw_loss = _component_raw(df, "run_loss")
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.strftime("%Y-%m-%d").to_numpy()

            # situation: up close right after >= 2 consecutive lower closes (from prices, inside the window)
            situ = np.zeros(n, dtype=bool)
            for t in range(n):
                if t >= 3:
                    c0, c1, c2, c3 = close[t], close[t - 1], close[t - 2], close[t - 3]
                    if np.all(np.isfinite([c0, c1, c2, c3])):
                        situ[t] = (c0 > c1) and (c1 < c2) and (c2 < c3)
                else:
                    # history before the window's first bars is not recorded: use the recorded raw run loss
                    situ[t] = np.isfinite(raw_loss[t]) and raw_loss[t] > 0
            for t in range(n):
                if fc[t] != 0:
                    active_total += 1
                    if situ[t] and fc[t] < 0:
                        active_ok += 1

            # cases: rise of the short-side forecast of >= band from its lowest level since last bet
            ref = 0.0
            for t in range(n):
                s = max(-fc[t], 0.0)
                if s <= 0:
                    ref = 0.0
                    continue
                if s - ref >= band:
                    ref = s
                    if np.isfinite(nxt[t]) and np.isfinite(drift):
                        cases.append((-(nxt[t] - drift), s, days[t]))
                else:
                    ref = min(ref, s)

    agreement = (active_ok / active_total) if active_total > 0 else None
    passed = agreement is not None and agreement >= 0.90
    main_name = "mean next-day short-side unusual move on case bars (return minus coin drift, sign flipped)"
    thr = "confirm: positive with day-clustered t >= 2; reject: negative with t <= -2"
    reading = ("Situation computed from closes inside each window (recorded run_loss raw value used on the first three "
               "bars, whose prior closes are not recorded); cases are all forecast bets of >= 2 points on the short side "
               "with no further regime filter; the |forecast| split puts cases above the median in the deeper half and at "
               "or below it in the shallower half; the plan's 'fewer than 30 case days' rule is applied as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"distinct case days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars that close up right after "
                           "at least two consecutive lower closes, as the Fidelity's situation requires."),
            "reading": reading,
        }

    x = np.array([c[0] for c in cases], dtype=float)
    a = np.array([c[1] for c in cases], dtype=float)
    d = np.array([c[2] for c in cases])
    n_days = int(len(set(d.tolist()))) if len(cases) else 0
    counts = {"distinct case days": n_days, "cases": int(len(cases))}

    m = float(x.mean()) if len(x) else None
    t_main = _clustered_t(x, d) if len(x) else None

    diff = None
    t_w = None
    if len(x):
        med = float(np.median(a))
        deep = x[a > med]
        shal = x[a <= med]
        if len(deep) > 0 and len(shal) > 0:
            diff = float(deep.mean() - shal.mean())
            if len(deep) > 1 and len(shal) > 1:
                r = stats.ttest_ind(deep, shal, equal_var=False)
                if np.isfinite(r.statistic):
                    t_w = float(r.statistic)
    sup_pass = (diff is not None and diff > 0)
    supporting = {"name": "deeper-minus-shallower mean unusual move (split at median |forecast|)",
                  "value": diff, "passed": bool(sup_pass) if diff is not None else None}
    main = {"name": main_name, "value": m,
            "statistic": ({"name": "t with same-day cases as one", "value": t_main} if t_main is not None else None),
            "threshold": thr}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 distinct case days (%d), the plan's minimum." % n_days
    elif (m is not None and t_main is not None and m < 0 and t_main <= -2):
        status = "rejected"
        decided = "Reject: the main measure is negative with t <= -2 (break days followed by rises beyond drift)."
    elif (diff is not None and t_w is not None and diff < 0 and t_w <= -2):
        status = "rejected"
        decided = "Reject: the deeper-minus-shallower difference is negative with Welch t <= -2."
    elif (m is not None and t_main is not None and m > 0 and t_main >= 2 and sup_pass):
        status = "confirmed"
        decided = "Confirm: the main measure is positive with t >= 2 and the deeper-minus-shallower difference is above 0."
    elif (m is not None and t_main is not None and m > 0 and t_main >= 2):
        status = "inconclusive"
        decided = ("Inconclusive: the main measure meets the confirm rule but the deeper-minus-shallower difference is "
                   "at or below 0 with Welch t above -2.")
    else:
        status = "inconclusive"
        decided = "Inconclusive: the main measure's t lies between -2 and 2 and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
