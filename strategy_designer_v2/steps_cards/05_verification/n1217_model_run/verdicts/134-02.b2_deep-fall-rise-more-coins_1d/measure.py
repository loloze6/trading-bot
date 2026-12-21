import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.scaled_fall.last_history_value"
    MIN_DAYS = 200
    T_CONF = 2.0

    # ---------------- 1. Situation check ----------------
    # Situation: the last day's fall (raw scaled fall > 0). Expected side: long (forecast > 0).
    n_active = 0
    n_agree = 0
    case_frames = []
    for coin, wins in bars.items():
        # Coin's mean daily return over all windows together, never across windows
        all_rets = []
        for w, df in wins.items():
            d = df.sort_values("timestamp")
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            if len(c) > 1:
                all_rets.append(c[1:] / c[:-1] - 1.0)
        if all_rets:
            r_all = np.concatenate(all_rets)
            r_all = r_all[np.isfinite(r_all)]
            coin_mean = float(np.mean(r_all)) if len(r_all) else np.nan
        else:
            coin_mean = np.nan

        for w, df in wins.items():
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            price_fall = (close / close.shift(1) - 1.0) < 0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                situation = np.where(raw.notna(), raw > 0, price_fall)
            else:
                situation = price_fall.to_numpy()
            situation = pd.Series(situation, index=d.index).astype(bool)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            # Cases for the criterion (horizon 1 bar: every bar is on the grid)
            nxt = close.shift(-1) / close - 1.0
            ts = pd.to_datetime(d["timestamp"], utc=True)
            cf = pd.DataFrame({
                "coin": coin,
                "window": w,
                "ts": ts,
                "day": ts.dt.floor("D"),
                "f": fc,
                "excess": nxt - coin_mean,
            })
            cf = cf[(cf["f"] > 0) & cf["excess"].notna() & np.isfinite(cf["excess"])]
            if len(cf):
                case_frames.append(cf)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Situation bars are those with a raw scaled fall > 0 (price fall where the raw value is missing) and the "
               "expected side is long; the coin's mean daily return is over all its windows' one-bar returns; the t "
               "clusters weighted deviations by UTC day with a G/(G-1) correction; the thirds are split by forecast "
               "rank over all pooled cases (ties broken by coin then time) and compared on unweighted mean excess; the "
               "200-day minimum counts distinct UTC days with a usable forecast > 0 case.")

    main_name = "forecast-weighted mean excess next-day return (forecast > 0)"
    thr = "confirm: > 0 with t >= 2 and top-minus-bottom third > 0; reject: < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars after a day's fall, "
                           "as the plan's situation and outcome require."),
            "reading": reading,
        }

    # ---------------- 2. Criterion ----------------
    if case_frames:
        cases = pd.concat(case_frames, ignore_index=True)
    else:
        cases = pd.DataFrame(columns=["coin", "window", "ts", "day", "f", "excess"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct days with forecast > 0": n_days, "bars with forecast > 0": n_cases}

    if n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_days} distinct days with forecast > 0, fewer than the plan's minimum of 200.",
            "reading": reading,
        }

    f = cases["f"].to_numpy(dtype=float)
    x = cases["excess"].to_numpy(dtype=float)
    W = f.sum()
    wmean = float(np.sum(f * x) / W)
    dev = f * (x - wmean)
    S = pd.Series(dev).groupby(cases["day"].to_numpy()).sum().to_numpy()
    G = len(S)
    var = (G / (G - 1.0)) * np.sum(S ** 2) / (W ** 2) if G > 1 else np.nan
    se = float(np.sqrt(var)) if np.isfinite(var) else np.nan
    t = float(wmean / se) if (se is not None and np.isfinite(se) and se > 0) else None

    # Supporting check: top third minus bottom third of forecasts
    srt = cases.sort_values(["f", "coin", "ts"], kind="mergesort").reset_index(drop=True)
    k = n_cases // 3
    if k >= 1:
        bottom = srt.iloc[:k]["excess"].mean()
        top = srt.iloc[n_cases - k:]["excess"].mean()
        diff = float(top - bottom)
        sup_pass = bool(diff > 0)
    else:
        diff, sup_pass = None, None

    if t is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif wmean > 0 and t >= T_CONF and sup_pass:
        status = "confirmed"
        decided = ("The weighted mean excess next-day return is positive with t >= 2 and the top-third minus "
                   "bottom-third difference is above 0.")
    elif wmean < 0 and t <= -T_CONF:
        status = "rejected"
        decided = "The weighted mean excess next-day return is negative with t <= -2."
    elif t >= T_CONF:
        status = "inconclusive"
        decided = "t >= 2 but the top-third minus bottom-third difference is at or below 0."
    else:
        status = "inconclusive"
        decided = "The t of the weighted mean excess next-day return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": wmean,
                         "statistic": {"name": "day-clustered t of the weighted mean", "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "mean excess, top third minus bottom third of forecasts",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
