import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "prior_5d_return"
    FLAT_COL = f"debug_info.components.{COMP}.last_history_value"

    def _raw_component(df):
        # Raw value of the component, from a flattened column or from the nested dict column.
        if FLAT_COL in df.columns:
            return pd.to_numeric(df[FLAT_COL], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val) if val is not None else np.nan
                    except Exception:
                        out[i] = np.nan
        return out

    # ---------- collect per bar ----------
    n_active = 0
    n_agree = 0
    case_rows = []  # (coin, day, forecast, next_ret)
    coin_rets = {}

    for coin, wins in bars.items():
        all_r = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").astype(str).to_numpy()
            raw = _raw_component(df)

            n = len(df)
            day_ret = np.full(n, np.nan)
            if n > 1:
                day_ret[1:] = close[1:] / close[:-1] - 1.0
            next_ret = np.full(n, np.nan)
            if n > 1:
                next_ret[:-1] = close[1:] / close[:-1] - 1.0
            all_r.extend([x for x in next_ret[:-1] if np.isfinite(x)])

            for i in range(n):
                f = fc[i]
                if f == 0:
                    continue
                # situation check (first bar of a window: its day move cannot be read inside the window)
                if np.isfinite(day_ret[i]):
                    n_active += 1
                    situ = (day_ret[i] > 0) and np.isfinite(raw[i]) and (raw[i] < 0)
                    if situ and f < 0:
                        n_agree += 1
                if np.isfinite(next_ret[i]):
                    case_rows.append((coin, days[i], f, next_ret[i]))
        coin_rets[coin] = all_r

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Situation checked as a positive close-to-close day move, a negative raw prior_5d_return "
               "and a negative forecast, leaving out of the check active bars on a window's first row (no prior "
               "close inside the window); the minimum of 60 'cases (days)' is read as 60 distinct UTC days "
               "carrying cases and treated as a minimum count (not observable); the t uses per-day sums of "
               "weighted deviations from the weighted mean; the thirds are the floor(n/3) cases with the "
               "largest and smallest |forecast|, each compared on its unweighted mean short gain.")

    main_name = "forecast-weighted mean next-day short gain over the coin's mean daily return"
    threshold = "confirm: > 0 with t >= 2 and supporting check passing; reject: < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90 % of the active bars are short bars on an up day after a negative "
                           "prior 5-day return, the plan's situation and side."),
            "reading": reading,
        }

    coin_mean = {c: (float(np.mean(r)) if len(r) else np.nan) for c, r in coin_rets.items()}

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "f", "r"])
    if len(cases):
        cases["excess"] = cases["r"] - cases["coin"].map(coin_mean)
        cases = cases[np.isfinite(cases["excess"])]
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    value = None
    t = None
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        w = cases["f"].abs().to_numpy()
        g = (-np.sign(cases["f"].to_numpy())) * cases["excess"].to_numpy()  # short gain per case
        W = w.sum()
        value = float(np.sum(-cases["f"].to_numpy() * cases["excess"].to_numpy()) / W)
        dev = w * (g - value)
        dsum = pd.Series(dev).groupby(cases["day"].to_numpy()).sum().to_numpy()
        D = len(dsum)
        if D > 1:
            var = (D / (D - 1)) * np.sum(dsum ** 2) / (W ** 2)
            se = np.sqrt(var)
            t = float(value / se) if se > 0 else None
        k = n_cases // 3
        if k > 0:
            order = np.argsort(w, kind="mergesort")
            low = g[order[:k]].mean()
            high = g[order[-k:]].mean()
            sup_val = float(high - low)
            sup_pass = bool(high > low)

    counts = {"cases": n_cases, "cases (days)": n_days}
    main = {"name": main_name, "value": value,
            "statistic": None if t is None else {"name": "t of the weighted mean, cases of one day summed", "value": t},
            "threshold": threshold}
    sup = {"name": "mean short gain, top third |forecast| minus bottom third", "value": sup_val, "passed": sup_pass}
    sc = {"agreement": float(agreement), "passed": True}

    if n_days < 60:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": f"Only {n_days} days carry cases, under the plan's minimum of 60 cases (days) over all coins.",
                "reading": reading}

    if t is None:
        status = "inconclusive"
        decided = "The t could not be computed, so the result meets neither the confirm nor the reject rule."
    elif value > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The weighted mean short gain is above 0 with t >= 2 and the supporting check passes."
    elif value < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean short gain is below 0 with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": decided, "reading": reading}
