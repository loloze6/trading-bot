import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_CASES = 30
    EPS = 1e-9

    def situation_mask(df):
        close = df["close"].astype(float).reset_index(drop=True)
        n = len(close)
        low30 = close.rolling(30, min_periods=30).min()
        low_dist = (close / low30 - 1.0) * 100.0
        ret30 = (close / close.shift(30) - 1.0) * 100.0
        computable = low_dist.notna() & ret30.notna()
        sit = (low_dist <= 2.0 + EPS) & (ret30 >= -10.0 - EPS) & (ret30 <= 10.0 + EPS)
        if "regime" in df.columns:
            reg = (df["regime"].reset_index(drop=True).astype(str) == "mean_reversion")
        else:
            reg = pd.Series(False, index=range(n))
        out = np.where(computable.values, sit.values, reg.values)
        return pd.Series(out.astype(bool), index=range(n))

    def find_bets(fc):
        bets = np.zeros(len(fc), dtype=bool)
        ref = 0.0
        for i, f in enumerate(fc):
            if not np.isfinite(f) or f >= 0:
                ref = 0.0
                continue
            if abs(f) - abs(ref) >= BAND - EPS:
                bets[i] = True
                ref = f
            else:
                if abs(f) < abs(ref):
                    ref = f
        return bets

    # ---------- situation check and preparation ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            d = df.reset_index(drop=True).copy()
            d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce")
            d["close"] = pd.to_numeric(d["close"], errors="coerce")
            sit = situation_mask(d)
            fc = d["forecast"].fillna(0.0).values
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & sit.values & (fc < 0)).sum())
            prepared[coin][w] = (d, sit)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean 5-bar unusual move (return minus coin drift) in the short direction over short bets"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 over >= 30 cases and Spearman > 0; reject: mean < 0 with t <= -2 over >= 30 cases"
    reading = ("Situation recomputed from closes per window (close within 2 % of the 30-close low incl. bar t, 30-bar return in percent within +/-10 %), "
               "falling back on the recorded regime where a window lacks 30 bars of history; a case is the first bet (forecast fall of >= 2 points from its "
               "least-negative level since the last bet, reset at flat) in each 5-bar grid cell from each window's first row, with drift the coin's mean "
               "non-overlapping 5-bar return over all its windows, t clustered by signal day without small-sample correction, and the supporting check "
               "uses grid bars where that same situation holds.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars of the plan's situation "
                           "(close within 2 % of its 30-day closing low after a 30-day return within +/-10 %)."),
            "reading": reading,
        }

    # ---------- drift per coin ----------
    drift = {}
    for coin, wins in prepared.items():
        rets = []
        for w, (d, sit) in wins.items():
            c = d["close"].values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    case_vals = []
    case_days = []
    sup_fc = []
    sup_ret = []
    for coin, wins in prepared.items():
        dr = drift[coin]
        if not np.isfinite(dr):
            continue
        for w, (d, sit) in wins.items():
            c = d["close"].values
            fc = d["forecast"].values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            bets = find_bets(fc)
            n = len(d)
            for start in range(0, n, H):
                end = min(start + H, n)
                idx = np.where(bets[start:end])[0]
                if len(idx) > 0:
                    t = start + int(idx[0])
                    if t + H < n and np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0:
                        r = c[t + H] / c[t] - 1.0
                        case_vals.append(-(r - dr))
                        tt = ts.iloc[t]
                        case_days.append(str(tt.date()) if pd.notna(tt) else f"{coin}_{w}_{t}")
                # supporting check on grid bar
                p = start
                if p + H < n and sit.iloc[p] and np.isfinite(c[p]) and np.isfinite(c[p + H]) \
                        and c[p] > 0 and np.isfinite(fc[p]):
                    sup_fc.append(float(fc[p]))
                    sup_ret.append(c[p + H] / c[p] - 1.0 - dr)

    n_cases = len(case_vals)
    n_days = len(set(case_days))
    mean_val = float(np.mean(case_vals)) if n_cases > 0 else None
    t_val = None
    if n_cases > 1:
        x = np.asarray(case_vals)
        dev = pd.Series(x - x.mean()).groupby(pd.Series(case_days)).sum().values
        var_mean = float(np.sum(dev ** 2)) / (n_cases ** 2)
        if var_mean > 0:
            t_val = float(x.mean() / np.sqrt(var_mean))

    sup_value = None
    sup_passed = None
    if len(sup_fc) >= 3 and np.std(sup_fc) > 0 and np.std(sup_ret) > 0:
        rho = stats.spearmanr(sup_fc, sup_ret).correlation
        if np.isfinite(rho):
            sup_value = float(rho)
            sup_passed = bool(rho > 0)
    if sup_passed is None and n_cases >= 0:
        sup_passed = None

    counts = {"cases": n_cases, "days of cases": n_days, "supporting grid bars in situation": len(sup_fc)}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Fewer than 30 cases ({n_cases}): the plan's minimum count is not reached."
    elif mean_val is not None and t_val is not None and mean_val > 0 and t_val >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "Confirm rule: mean unusual move in the short direction above 0 with t >= 2 over at least 30 cases, and the Spearman check is above 0."
        else:
            status = "inconclusive"
            decided = "Inconclusive rule: a confirming main measure whose supporting Spearman check fails."
    elif mean_val is not None and t_val is not None and mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "Reject rule: mean unusual move in the short direction below 0 with t <= -2 over at least 30 cases."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t between -2 and 2 (or undefined) with at least 30 cases."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": ({"name": "t of the mean, cases of one day taken together", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "Spearman of forecast vs 5-bar return minus drift on grid bars in the situation",
            "value": sup_value,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
