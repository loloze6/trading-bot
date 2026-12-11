import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.scaled_rise.last_history_value"

    # ---------- collect per coin / window ----------
    act_total = 0
    act_agree = 0
    coin_rets = {}
    rows = []  # per bar with forecast < 0
    for coin, wins in bars.items():
        rets_all = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            prev_ret = close / close.shift(1) - 1.0
            next_ret = close.shift(-1) / close - 1.0
            rets_all.append(next_ret.dropna().values)

            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # raw scaled rise > 0 iff the bar's one-day return > 0 (std > 0); recompute sign from prices where missing
            rise = np.where(raw.notna(), raw > 0, prev_ret > 0)
            rise = pd.Series(rise, index=d.index).astype(bool)

            active = fc.notna() & (fc != 0)
            act_total += int(active.sum())
            act_agree += int((active & rise & (fc < 0)).sum())

            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            in_reg = (d["regime_trend"].astype(str) == "falling") & \
                     (d["regime_agitation"].astype(str) == "agitated")
            sel = fc.notna() & (fc < 0)
            for i in np.where(sel.values)[0]:
                rows.append({
                    "coin": coin,
                    "day": ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None,
                    "fc": float(fc.iloc[i]),
                    "r": float(next_ret.iloc[i]) if pd.notna(next_ret.iloc[i]) else np.nan,
                    "in_reg": bool(in_reg.iloc[i]),
                })
        coin_rets[coin] = np.concatenate(rets_all) if rets_all else np.array([])

    reading = ("Cases are the bars with forecast below 0 that lie in the falling agitated regime by the record's "
               "regime_trend/regime_agitation columns, with a next close in the same window; the coin's mean daily "
               "return is the mean of all its in-window close-to-close returns over every window; the weighted mean's t "
               "sums the weighted deviations per UTC day (clustered standard error with a K/(K-1) factor); the median "
               "split of |forecast| leaves out bars equal to the median and uses unweighted means; the minimum of 50 "
               "counts these cases.")

    main_name = "|forecast|-weighted mean next-day short-direction excess return"
    thr = "confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2"

    if act_total == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"rise bars in the regime": 0},
            "decided_by": "No bar has a non-zero forecast, so neither the situation nor the criterion can be observed.",
            "reading": reading,
        }

    agreement = act_agree / act_total
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(act_total)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are rise bars (scaled rise > 0) "
                           "held short, as the plan's situation and outcome require."),
            "reading": reading,
        }

    df = pd.DataFrame(rows, columns=["coin", "day", "fc", "r", "in_reg"])
    all_short = int(len(df))
    df = df[df["in_reg"] & df["r"].notna() & df["day"].notna()].copy()
    mu = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_rets.items()}
    df["mu"] = df["coin"].map(mu)
    df = df[df["mu"].notna()]
    df["x"] = -(df["r"] - df["mu"])
    df["w"] = df["fc"].abs()
    n = int(len(df))
    n_days = int(df["day"].nunique()) if n else 0

    counts = {"rise bars in the regime": n, "days": n_days, "bars with forecast below 0 (any regime)": all_short}

    m = None
    t = None
    if n > 0 and df["w"].sum() > 0:
        W = df["w"].sum()
        m = float((df["w"] * df["x"]).sum() / W)
        df["dev"] = df["w"] * (df["x"] - m)
        D = df.groupby("day")["dev"].sum().values
        K = len(D)
        if K > 1:
            se = np.sqrt(np.sum(D ** 2) * K / (K - 1)) / W
            t = float(m / se) if se > 0 else None

    # supporting check
    sup_val = None
    sup_pass = None
    if n > 0:
        med = df["w"].median()
        hi = df.loc[df["w"] > med, "x"]
        lo = df.loc[df["w"] < med, "x"]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {"name": main_name, "value": m,
            "statistic": ({"name": "t of the weighted mean, cases of one day summed", "value": t}
                          if t is not None else None),
            "threshold": thr}
    sup = {"name": "mean excess of |forecast| above median minus below median", "value": sup_val, "passed": sup_pass}
    sit = {"agreement": float(agreement), "passed": True}

    if n < 50:
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": f"The minimum of 50 rise bars in the regime across all coins and windows is not reached ({n}).",
                "reading": reading}

    if m is None or t is None:
        status = "inconclusive"
        dec = "The weighted mean or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        dec = "The weighted mean is above 0 with t >= 2 and the supporting check passes."
    elif m < 0 and t <= -2:
        status = "rejected"
        dec = "The weighted mean is below 0 with t <= -2."
    elif m > 0 and t >= 2:
        status = "inconclusive"
        dec = "The t confirms but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        dec = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": dec, "reading": reading}
