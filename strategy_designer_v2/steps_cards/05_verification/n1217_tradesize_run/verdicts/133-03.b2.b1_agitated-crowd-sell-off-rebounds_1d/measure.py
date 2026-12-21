import json
import numpy as np
import pandas as pd

COMP_ID = "crowd_burst_fall"
HORIZON = 2
BAND = 2.0


def _raw_series(df):
    col = "debug_info.components.%s.last_history_value" % COMP_ID
    if col in df.columns:
        return pd.to_numeric(df[col], errors="coerce")
    out = []
    if "debug_info.components" in df.columns:
        for v in df["debug_info.components"].tolist():
            val = np.nan
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        val = float(x) if x is not None else np.nan
                    except Exception:
                        val = np.nan
            out.append(val)
        return pd.Series(out, index=df.index, dtype=float)
    return pd.Series(np.nan, index=df.index, dtype=float)


def _bets(fc):
    """Bars where a long bet opens: forecast rises >= BAND above its lowest long level since the last bet."""
    bets = np.zeros(len(fc), dtype=bool)
    anchor = 0.0
    for i, f in enumerate(fc):
        if not np.isfinite(f) or f <= 0:
            anchor = 0.0
            continue
        if f - anchor >= BAND:
            bets[i] = True
            anchor = f
        else:
            anchor = min(anchor, f)
    return bets


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin in sorted(bars.keys()):
        prepared[coin] = {}
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w].copy()
            if "timestamp" in df.columns:
                df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
                df = df.sort_values("timestamp").reset_index(drop=True)
            else:
                df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(float)
            opn = pd.to_numeric(df["open"], errors="coerce").to_numpy(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(float)
            raw = _raw_series(df).to_numpy(float)
            prev = np.roll(close, 1)
            prev[0] = np.nan
            day_ret = close / prev - 1.0
            # first bar of a window: no previous close inside the window -> use the bar's own move
            fall = np.where(np.isfinite(day_ret), day_ret < 0, close < opn)
            situation = fall & np.isfinite(raw) & (raw != 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())
            prepared[coin][w] = (df, close, fc)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else bool(agreement >= 0.9)
    situation_check = {"agreement": agreement, "passed": passed}

    main_name = "mean unusual 2-day return after a long bet opens (grid bars), before costs"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    reading = ("Situation = a one-day fall (close below previous close in the window, the bar's open on a window's first bar) "
               "with the component's raw value non-zero (which the Fidelity says encodes the count burst and size drop), side long; "
               "cases are only grid bars (positions 0, 2, ... of each window) on which a long bet opens, without an extra regime filter; "
               "t clusters case deviations summed per UTC day; the supporting check compares the top floor(n/2) "
               "against the bottom floor(n/2) cases by forecast; the plan's 'fewer than 30 cases on 30 distinct days' is "
               "applied as a minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a one-day fall with "
                           "the crowd-burst component active, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, ret, forecast)
    coin_mean = {}
    for coin, wins in prepared.items():
        all_rets = []
        for w, (df, close, fc) in wins.items():
            n = len(close)
            bets = _bets(fc)
            for i in range(0, n, HORIZON):
                if i + HORIZON >= n:
                    continue
                r = close[i + HORIZON] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                all_rets.append(r)
                if bets[i] and fc[i] > 0:
                    if "timestamp" in df.columns:
                        day = df["timestamp"].iloc[i].normalize()
                    else:
                        day = i
                    cases.append((coin, day, r, fc[i]))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    rows = [(c, d, r - coin_mean[c], f) for (c, d, r, f) in cases if np.isfinite(coin_mean[c])]
    n_cases = len(rows)
    days = sorted(set(str(r[1]) for r in rows))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_u = None
    t_val = None
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        x = np.array([r[2] for r in rows], float)
        mean_u = float(x.mean())
        dkeys = [str(r[1]) for r in rows]
        sums = pd.Series(x - mean_u).groupby(pd.Series(dkeys)).sum().to_numpy(float)
        D = len(sums)
        if D > 1:
            var_total = (sums ** 2).sum() * D / (D - 1)
            se = np.sqrt(var_total) / n_cases
            t_val = float(mean_u / se) if se > 0 else None
        f = np.array([r[3] for r in rows], float)
        h = n_cases // 2
        if h >= 1:
            order = np.argsort(f, kind="mergesort")
            low = x[order[:h]]
            high = x[order[n_cases - h:]]
            sup_val = float(high.mean() - low.mean())
            sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": mean_u,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": t_val} if t_val is not None else None),
            "threshold": threshold}
    supporting = {"name": "mean unusual return, larger-forecast half minus smaller-forecast half",
                  "value": sup_val, "passed": sup_pass}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = "Minimum not reached: the plan needs at least 30 cases on 30 distinct days (got %d cases on %d days)." % (n_cases, n_days)
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule: mean unusual 2-day return above 0 with t >= 2, and the larger-forecast half beats the smaller."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "Reject rule: mean unusual 2-day return below 0 with t <= -2."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: t >= 2 but the supporting check (larger minus smaller forecast half above 0) fails."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
