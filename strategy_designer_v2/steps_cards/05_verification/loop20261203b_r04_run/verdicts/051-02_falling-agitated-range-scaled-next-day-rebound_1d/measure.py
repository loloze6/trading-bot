import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "scaled_fall"
    FLAT_COL = "debug_info.components." + COMP + ".last_history_value"

    def _raw_values(df):
        n = len(df)
        if FLAT_COL in df.columns:
            return pd.to_numeric(df[FLAT_COL], errors="coerce").to_numpy(dtype=float)
        out = np.full(n, np.nan)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].tolist()
            for i, v in enumerate(col):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and "last_history_value" in c:
                        try:
                            out[i] = float(c["last_history_value"])
                        except Exception:
                            pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = []
    coin_mean = {}
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _raw_values(df)
            prev = np.concatenate([[np.nan], close[:-1]])
            price_down = close < prev  # NaN on first bar -> False
            situation = np.where(np.isfinite(raw), raw > 0, price_down)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            nxt = np.concatenate([close[1:], [np.nan]])
            ret = nxt / close - 1.0
            all_rets.append(ret[np.isfinite(ret)])
            ts = pd.to_datetime(df["timestamp"], utc=True)
            frames.append(pd.DataFrame({
                "coin": coin, "window": w, "day": ts.dt.floor("D").to_numpy(),
                "forecast": fc, "ret": ret,
            }))
        coin_mean[coin] = float(np.mean(np.concatenate(all_rets))) if all_rets and sum(len(a) for a in all_rets) else np.nan

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "forecast-weighted mean next-day excess return (over coin's mean daily return)"
    thr = "confirm: > 0 with t >= 2 and supporting check passed; reject: < 0 with t <= -2"
    reading = ("Situation = raw scaled_fall > 0 (prices when unrecorded) with forecast > 0; the t clusters "
               "forecast-weighted deviations summed per UTC day (Sum_d(Sum w(r-m))^2/(Sum w)^2 with D/(D-1)); "
               "top half = cases with forecast above the cases' median, bottom half = the rest, unweighted means; "
               "the plan's 'fewer than 30 distinct days' minimum is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with non-zero forecast are down-day bars (raw scaled fall > 0) "
                           "with a long forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    data = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(
        columns=["coin", "window", "day", "forecast", "ret"])
    data["mu"] = data["coin"].map(coin_mean)
    data["ex"] = data["ret"] - data["mu"]
    cases = data[(data["forecast"] > 0) & np.isfinite(data["ex"])].copy()
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct days with cases": n_days, "cases": n_cases}

    if n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_days} distinct days with cases, fewer than the plan's minimum of 30.",
            "reading": reading,
        }

    w = cases["forecast"].to_numpy(dtype=float)
    x = cases["ex"].to_numpy(dtype=float)
    sw = w.sum()
    m = float((w * x).sum() / sw)
    cases["dev"] = w * (x - m)
    per_day = cases.groupby("day")["dev"].sum().to_numpy(dtype=float)
    D = len(per_day)
    var = (per_day ** 2).sum() / sw ** 2 * (D / (D - 1))
    se = float(np.sqrt(var))
    t_main = float(m / se) if se > 0 else 0.0

    med = float(np.median(cases["forecast"]))
    top = cases.loc[cases["forecast"] > med, "ex"].to_numpy(dtype=float)
    bot = cases.loc[cases["forecast"] <= med, "ex"].to_numpy(dtype=float)
    if len(top) >= 2 and len(bot) >= 2:
        t_sup = float(stats.ttest_ind(top, bot, equal_var=False).statistic)
        diff = float(top.mean() - bot.mean())
        sup_pass = bool(diff > 0 and np.isfinite(t_sup) and t_sup >= 1)
    else:
        t_sup, diff, sup_pass = None, None, False
    counts["top half cases"] = int(len(top))
    counts["bottom half cases"] = int(len(bot))

    if m > 0 and t_main >= 2 and sup_pass:
        status = "confirmed"
        decided = "Weighted mean excess return > 0 with t >= 2 and the top-half minus bottom-half check passed (Welch t >= 1)."
    elif m < 0 and t_main <= -2:
        status = "rejected"
        decided = "Weighted mean excess return < 0 with t <= -2."
    elif t_main >= 2:
        status = "inconclusive"
        decided = "Main t >= 2 but the supporting check failed, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "Main t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of weighted mean, cases of one day summed", "value": t_main},
                         "threshold": thr},
        "supporting_check": {"name": "top-half minus bottom-half mean excess return, Welch t >= 1",
                             "value": t_sup, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
