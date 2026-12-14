import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.high_close_wide_day.last_history_value"
    POS = "postRebalance_current_allocation"

    # ---------- collect per coin / window ----------
    frames = []
    for coin, wins in bars.items():
        for win, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            d["coin"] = coin
            d["window"] = win
            d["ts"] = pd.to_datetime(d["timestamp"], utc=True)
            d["day"] = d["ts"].dt.floor("D")
            close = d["close"].astype(float)
            # next-bar return inside the window only
            d["ret1"] = close.shift(-1) / close - 1.0
            # raw product from the record; recompute from prices where not recorded
            rng = (d["high"].astype(float) - d["low"].astype(float))
            mean_rng = rng.rolling(20, min_periods=1).mean()
            recomputed = (close - d["low"].astype(float)) / mean_rng.replace(0, np.nan)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                d["product"] = raw.where(raw.notna(), recomputed)
            else:
                d["product"] = recomputed
            frames.append(d)

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None, "supporting_check": None,
            "counts": {"distinct days with a short position in the regime": 0},
            "decided_by": "The record holds no bars.",
            "reading": "none",
        }

    allb = pd.concat(frames, ignore_index=True)

    # ---------- situation check ----------
    fc = pd.to_numeric(allb["forecast"], errors="coerce").fillna(0.0)
    active = fc != 0
    n_active = int(active.sum())
    situation = allb["product"] > 0  # close above the day's low: the product is positive
    agree = active & situation & (fc < 0)
    agreement = float(agree.sum() / n_active) if n_active > 0 else None
    passed_sit = bool(agreement is not None and agreement >= 0.9)

    reading = ("The plan's situation is read as every bar where the raw product (close - low) / 20-day mean "
               "range is above 0 (the plan sizes the short continuously by the product, with no cut-off), on the short side; "
               "the main measure's mean is the mean over all (coin, bar) cases with its t from the deviations summed per day; "
               "thirds are cut by rank over all pooled measured bars; and the plan's 'fewer than 100 distinct days' is applied "
               "as a minimum count giving 'not observable'.")

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None, "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars where the close sits "
                           "above the day's low (positive product), as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- coin mean daily return over all windows ----------
    coin_mu = allb.groupby("coin")["ret1"].mean()
    allb["mu"] = allb["coin"].map(coin_mu)

    pos = pd.to_numeric(allb[POS], errors="coerce")
    in_regime = (allb["regime_trend"] == "falling") & (allb["regime_agitation"] == "agitated")
    sel = in_regime & (pos < 0) & allb["ret1"].notna() & allb["mu"].notna()
    m = allb.loc[sel].copy()
    m["pos"] = pos[sel].astype(float)
    m["excess_gain"] = m["pos"] * m["ret1"] - m["pos"] * m["mu"]

    n_cases = int(len(m))
    n_days = int(m["day"].nunique()) if n_cases else 0
    counts = {"distinct days with a short position in the regime": n_days, "cases": n_cases}

    # main measure: mean over cases, t with each day's deviations summed
    mean_ex, t_ex = None, None
    if n_cases > 0:
        mean_ex = float(m["excess_gain"].mean())
        dev = m["excess_gain"] - mean_ex
        S = dev.groupby(m["day"]).sum().values
        D = len(S)
        if D > 1:
            var = (D / (D - 1)) * float(np.sum(S ** 2)) / (n_cases ** 2)
            se = np.sqrt(var)
            t_ex = float(mean_ex / se) if se > 0 else None

    # supporting check: thirds of the raw product
    sup_val, sup_t, sup_pass = None, None, None
    mm = m[m["product"].notna()].copy()
    if len(mm) >= 3:
        mm["xret"] = mm["ret1"] - mm["mu"]
        r = mm["product"].rank(method="first")
        mm["third"] = pd.qcut(r, 3, labels=[0, 1, 2])
        top = mm.loc[mm["third"] == 2, "xret"].values
        bot = mm.loc[mm["third"] == 0, "xret"].values
        counts["top third bars"] = int(len(top))
        counts["bottom third bars"] = int(len(bot))
        if len(top) >= 2 and len(bot) >= 2:
            sup_val = float(np.mean(top) - np.mean(bot))
            tt = stats.ttest_ind(top, bot, equal_var=False)
            sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(sup_t is not None and sup_t <= -1)

    main = {
        "name": "mean next-bar excess gain of the short position over the coin's drift",
        "value": mean_ex,
        "statistic": {"name": "t of the mean, cases of one day summed", "value": t_ex} if t_ex is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 and the check passing; reject: mean < 0 with t <= -2",
    }
    supporting = {
        "name": "top-minus-bottom third of the product, next-day return minus coin mean (Welch t <= -1)",
        "value": sup_t,
        "passed": sup_pass,
    }

    if n_days < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main, "supporting_check": supporting, "counts": counts,
            "decided_by": f"Only {n_days} distinct days with a short position in the regime, fewer than the plan's 100.",
            "reading": reading,
        }

    if mean_ex is not None and t_ex is not None and mean_ex > 0 and t_ex >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean excess gain is above 0 with t >= 2 and the supporting check passes (Welch t <= -1)."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule (mean > 0, t >= 2) but the supporting check fails."
    elif mean_ex is not None and t_ex is not None and mean_ex < 0 and t_ex <= -2:
        status = "rejected"
        decided = "The mean excess gain is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess gain lies between -2 and 2 (or could not be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
