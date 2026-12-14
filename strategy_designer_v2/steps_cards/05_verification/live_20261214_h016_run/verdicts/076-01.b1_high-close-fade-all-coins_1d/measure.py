import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "close_loc"
    BAND = 2.0
    MIN_DAYS = 100

    def _raw_component(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].tolist()):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and c.get("last_history_value") is not None:
                        try:
                            out[i] = float(c["last_history_value"])
                        except Exception:
                            pass
        return out

    def _close_loc_from_prices(df):
        h = df["high"].to_numpy(dtype=float)
        l = df["low"].to_numpy(dtype=float)
        c = df["close"].to_numpy(dtype=float)
        rng = h - l
        with np.errstate(divide="ignore", invalid="ignore"):
            v = 2.0 * (c - l) / rng - 1.0
        v[~np.isfinite(v)] = 0.0
        return v

    active_n = 0
    agree_n = 0
    case_rows = []

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        # coin's mean 1-bar return over all its windows
        all_rets = []
        prepared = []
        for w in sorted(wins.keys(), key=lambda s: (len(str(s)), str(s))):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].to_numpy(dtype=float)
            nxt = np.append(close[1:], np.nan)
            ret = nxt / close - 1.0
            all_rets.append(ret[np.isfinite(ret)])
            prepared.append((w, df, ret))
        if not prepared:
            continue
        cat = np.concatenate(all_rets) if all_rets else np.array([])
        mu = float(np.mean(cat)) if len(cat) else np.nan

        for w, df, ret in prepared:
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)

            # situation check: close above mid-range (raw component, prices where missing) and short
            raw = _raw_component(df)
            px = _close_loc_from_prices(df)
            loc = np.where(np.isfinite(raw), raw, px)
            act = fc != 0
            active_n += int(act.sum())
            agree_n += int((act & (loc > 0) & (fc < 0)).sum())

            # short bets: a rise of the short forecast of >= BAND from its lowest level since last bet
            trend = df["regime_trend"].astype(str).str.lower().to_numpy()
            agit = df["regime_agitation"].astype(str).str.lower().to_numpy()
            ref = 0.0
            for i in range(len(df)):
                f = fc[i]
                if f >= 0:
                    ref = 0.0
                    continue
                s = -f
                if s - ref >= BAND - 1e-12:
                    ref = s
                    if trend[i] == "choppy" and agit[i] == "agitated" and np.isfinite(ret[i]) and np.isfinite(mu):
                        case_rows.append({
                            "coin": coin,
                            "window": str(w),
                            "ts": df["timestamp"].iloc[i],
                            "day": df["timestamp"].iloc[i].floor("D"),
                            "size": s,
                            "x": -(ret[i] - mu),
                        })
                else:
                    ref = min(ref, s)

    agreement = (agree_n / active_n) if active_n > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation read as raw close location > 0 (recorded last_history_value, recomputed from prices where "
               "missing) with a negative forecast; a case is a short bet (short forecast rising >= 2 from its lowest "
               "level since the last bet) on a choppy agitated bar with a next close in the same window; the t uses "
               "the per-case mean with a day-clustered standard error (deviations from the mean summed per day, "
               "D/(D-1) correction); halves are the n//2 smallest and n//2 largest |forecast| cases, the middle case "
               "dropped when n is odd.")

    main_name = "mean next-day short-direction excess return over the coin's mean daily return (choppy agitated short bets)"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; at least 100 distinct case days"

    if active_n > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(active_n)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars closing above "
                           "mid-range, the plan's situation and side."),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows)
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct case days": n_days, "cases": n_cases}

    mean = None
    tval = None
    if n_cases > 0:
        x = cases["x"].to_numpy(dtype=float)
        mean = float(np.mean(x))
        dev = cases.assign(d=x - mean).groupby("day")["d"].sum().to_numpy(dtype=float)
        D = len(dev)
        if D > 1:
            se = np.sqrt(D / (D - 1.0) * np.sum(dev ** 2)) / n_cases
            tval = float(mean / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        srt = cases.sort_values(["size", "coin", "ts"], kind="mergesort").reset_index(drop=True)
        k = n_cases // 2
        small = srt["x"].iloc[:k]
        large = srt["x"].iloc[n_cases - k:]
        sup_val = float(large.mean() - small.mean())
        sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": mean,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": tval} if tval is not None else None),
            "threshold": threshold}
    supp = {"name": "larger-forecast half minus smaller-forecast half mean excess return",
            "value": sup_val, "passed": sup_pass}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": passed}

    if n_days < MIN_DAYS or tval is None:
        status = "not observable"
        decided = "Fewer than 100 distinct case days (%d), the plan's minimum count." % n_days
    elif mean > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main measure is positive with t >= 2 and the larger-forecast half beats the smaller half."
    elif mean > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The main t is >= 2 but the supporting check failed, which the plan calls inconclusive."
    elif mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The main measure is negative with t <= -2: high closes were followed by strength beyond the coin's drift."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
