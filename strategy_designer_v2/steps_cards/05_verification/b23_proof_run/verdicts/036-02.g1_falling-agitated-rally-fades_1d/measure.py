import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    COMP = "scaled_rise"
    MIN_DAYS = 30

    def get_raw(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        vals = []
        if "debug_info.components" in df.columns:
            for v in df["debug_info.components"].tolist():
                x = np.nan
                try:
                    d = v
                    if isinstance(d, str):
                        d = json.loads(d)
                    if isinstance(d, dict) and COMP in d and isinstance(d[COMP], dict):
                        lv = d[COMP].get("last_history_value")
                        if lv is not None:
                            x = float(lv)
                except Exception:
                    x = np.nan
                vals.append(x)
            return pd.Series(vals, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    def price_ratio(df):
        c = df["close"].astype(float)
        rr = (df["high"].astype(float) - df["low"].astype(float)) / c
        base = rr.rolling(30, min_periods=30).mean()
        ret = c / c.shift(1) - 1.0
        return ret / base

    n_active = 0
    n_agree = 0
    cases = []  # (day, unusual move, |forecast|)

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        # normal drift: mean of non-overlapping 3-bar returns over all windows
        grid_rets = []
        prepared = {}
        for w in sorted(wins.keys(), key=lambda s: (len(str(s)), str(s))):
            df = wins[w].reset_index(drop=True)
            if len(df) == 0:
                continue
            prepared[w] = df
            c = df["close"].astype(float).values
            for i in range(0, len(df), H):
                if i + H < len(df) and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        drift = float(np.mean(grid_rets)) if grid_rets else np.nan

        for w, df in prepared.items():
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = df["close"].astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            regime = df["regime"].astype(str).values

            # situation check
            raw = get_raw(df)
            pr = price_ratio(df)
            ratio = raw.where(raw.notna(), pr).values
            situation = (regime == "mean_reversion") & (np.nan_to_num(ratio, nan=-np.inf) >= 1.0)
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (f < 0)).sum())

            # bets on the short side
            bet = np.zeros(len(df), dtype=bool)
            ref = 0.0
            for i in range(len(df)):
                if f[i] < 0:
                    s = -f[i]
                    if s - ref >= BAND:
                        bet[i] = True
                        ref = s
                    else:
                        ref = min(ref, s)
                else:
                    ref = 0.0

            # one case per grid cell
            for start in range(0, len(df), H):
                idx = [i for i in range(start, min(start + H, len(df))) if bet[i]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= len(df) or not np.isfinite(drift):
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H])) or c[t] == 0:
                    continue
                r = c[t + H] / c[t] - 1.0
                um = -(r - drift)
                cases.append((ts.iloc[t].strftime("%Y-%m-%d"), um, abs(f[t])))

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    main_name = "mean unusual 3-bar move in the short direction per case"
    threshold = "confirm: mean > 0 with t >= 2.0 and check > 0; reject: mean < 0 with t <= -2.0; at least 30 distinct case days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars in the falling agitated regime with a 1-day rise of at least one average daily range (scaled ratio >= 1).",
            "reading": "The falling agitated condition is read from the recorded regime (mean_reversion only passes the trend and agitation vetoes), the ratio from scaled_rise's last_history_value, recomputed from prices where missing.",
        }

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)

    mean = None
    tstat = None
    if n_cases > 0:
        x = np.array([u for _, u, _ in cases], dtype=float)
        mean = float(x.mean())
        dev = pd.Series(x - mean).groupby([d for d, _, _ in cases]).sum().values
        G = len(dev)
        if G > 1:
            var = (dev ** 2).sum() / (n_cases ** 2) * G / (G - 1)
            se = np.sqrt(var)
            tstat = float(mean / se) if se > 0 else None

    check_val = None
    check_pass = None
    if n_cases > 0:
        a = np.array([fa for _, _, fa in cases], dtype=float)
        x = np.array([u for _, u, _ in cases], dtype=float)
        med = np.median(a)
        big = x[a >= med]
        small = x[a < med]
        if len(big) > 0 and len(small) > 0:
            check_val = float(big.mean() - small.mean())
            check_pass = bool(check_val > 0)
        else:
            check_pass = False

    counts = {"cases": int(n_cases), "distinct case days": int(n_days)}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 distinct case days (%d), so the plan's minimum is not reached." % n_days
    elif tstat is None:
        status = "inconclusive"
        decided = "The clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tstat >= 2.0:
        if check_pass:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2.0 and the larger-minus-smaller |forecast| half difference is above 0."
        else:
            status = "inconclusive"
            decided = "The mean unusual move is positive with t >= 2.0 but the supporting check is not above 0, which the plan calls inconclusive."
    elif mean < 0 and tstat <= -2.0:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2.0: the coin rises after these up-days."
    else:
        status = "inconclusive"
        decided = "The clustered t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": None if tstat is None else {"name": "t of the mean, cases clustered by day", "value": tstat},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean unusual move of larger |forecast| half minus smaller half",
            "value": check_val,
            "passed": check_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": "Falling agitated is read from the recorded regime (mean_reversion passes both vetoes); a case is the first short bet (forecast rise of >= 2 points on the short side) in each 3-bar grid cell, its move taken from that bar's close; the check splits cases with |forecast| >= median as the larger half and < median as the smaller; the 30-day minimum maps to 'not observable'.",
    }
