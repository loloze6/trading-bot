import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "close_loc"

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                return None
        return None

    def raw_close_loc(df):
        # Price version of the component (period 1, high_low, form position): -1 at the low, 0 mid, +1 at the high.
        h = df["high"].astype(float)
        l = df["low"].astype(float)
        c = df["close"].astype(float)
        rng = h - l
        price_val = pd.Series(np.where(rng > 0, (2.0 * c - h - l) / rng.replace(0, np.nan), 0.0), index=df.index)

        recorded = pd.Series(np.nan, index=df.index)
        flat_col = "debug_info.components.%s.last_history_value" % COMP
        if flat_col in df.columns:
            recorded = pd.to_numeric(df[flat_col], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse(v)
                x = np.nan
                if isinstance(d, dict):
                    comp = d.get(COMP)
                    if isinstance(comp, dict):
                        try:
                            x = float(comp.get("last_history_value"))
                        except (TypeError, ValueError):
                            x = np.nan
                vals.append(x)
            recorded = pd.Series(vals, index=df.index, dtype=float)
        # The recorded raw value where present; the price version where the component was not recorded.
        return recorded.where(recorded.notna(), price_val)

    # ---------- build one table of all bars ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float)
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "timestamp": d["timestamp"],
                "forecast": pd.to_numeric(d["forecast"], errors="coerce"),
                "raw": raw_close_loc(d),
                "ret1": close.shift(-1) / close - 1.0,
                "trend": d["regime_trend"].astype(str),
                "agit": d["regime_agitation"].astype(str),
            })
            rows.append(out)
    if not rows:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None, "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "The record holds no bars.", "reading": "none",
        }
    all_df = pd.concat(rows, ignore_index=True)

    # ---------- situation check ----------
    active = all_df[all_df["forecast"].notna() & (all_df["forecast"] != 0)]
    n_active = len(active)
    if n_active > 0:
        ok = (active["raw"] > 0) & (active["forecast"] < 0)
        agreement = float(ok.mean())
    else:
        agreement = None
    passed = agreement is not None and agreement >= 0.9

    reading = ("Situation = raw close location above mid-range (> 0) with a short forecast; cases = choppy-agitated "
               "bars with forecast <= the 20th percentile of all such bars' forecasts below -2, pooled over all coins "
               "and windows; comparison group = forecasts from -2 to 0 inclusive (low closes give 0); coin mean = mean "
               "next-bar return over all its bars in all windows; t = mean / day-clustered standard error (deviations "
               "summed per day, G/(G-1) correction); the plan's 'fewer than 30 cases or days' is reported as not observable.")

    main_name = "mean next-day excess return of the largest shorts (choppy-agitated bars)"
    threshold = "t <= -2 confirms (with supporting difference < 0); t >= +2 rejects; min 30 cases on 30 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars whose close is above "
                           "the middle of the day's range, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- excess returns ----------
    coin_mean = all_df.groupby("coin")["ret1"].mean()
    all_df["excess"] = all_df["ret1"] - all_df["coin"].map(coin_mean)
    all_df["day"] = all_df["timestamp"].dt.floor("D")

    reg = all_df[(all_df["trend"] == "choppy") & (all_df["agit"] == "agitated")]
    reg = reg[reg["forecast"].notna()]

    below = reg[reg["forecast"] < -2]
    if len(below) > 0:
        q = float(below["forecast"].quantile(0.2))
        cases = below[below["forecast"] <= q]
    else:
        cases = below
    cases = cases[cases["excess"].notna()]

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["excess"] - mean_ex
        D = dev.groupby(cases["day"]).sum()
        G = len(D)
        var = (G / (G - 1.0)) * float((D ** 2).sum()) / (n_cases ** 2)
        if var > 0:
            t_val = float(mean_ex / np.sqrt(var))

    comp = reg[(reg["forecast"] >= -2) & (reg["forecast"] <= 0) & reg["excess"].notna()]
    if n_cases and len(comp):
        diff = float(mean_ex - comp["excess"].mean())
        sup_pass = bool(diff < 0)
    else:
        diff = None
        sup_pass = None

    counts = {"cases": n_cases, "distinct days": n_days, "comparison bars (forecast -2 to 0)": int(len(comp))}
    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": {"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None,
        "threshold": threshold,
    }
    support = {"name": "largest shorts' mean excess minus forecast -2..0 bars' mean excess (must be < 0)",
               "value": diff, "passed": sup_pass}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = ("The minimum of 30 cases on 30 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days))
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed (zero dispersion), so neither confirm nor reject rule is met."
    elif t_val <= -2:
        if sup_pass is True:
            status = "confirmed"
            decided = "The largest shorts' mean next-day excess return has t <= -2 from >= 30 cases on >= 30 days, and the supporting difference is below 0."
        else:
            status = "inconclusive"
            decided = "The t is <= -2 but the supporting difference is at 0 or above (or missing), which the plan calls inconclusive."
    elif t_val >= 2:
        status = "rejected"
        decided = "The largest shorts' mean next-day excess return has t >= +2 from >= 30 cases on >= 30 days: the coin rises after top-of-range closes."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and +2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
