import numpy as np
import pandas as pd


def measure(bars):
    # ---------- gather per-window data ----------
    rows = []
    coin_rets = {}
    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True).copy()
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            regime = d["regime"].astype(str) if "regime" in d.columns else pd.Series([""] * len(d))
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            next_ret = close.shift(-1) / close - 1.0          # inside the window only
            prev_ret = close / close.shift(1) - 1.0
            evo60 = (close / close.shift(60) - 1.0) * 100.0   # PriceEvolutionComponent period 60, in percent
            rets_all.append(next_ret.dropna().values)

            # up day: close above prior close (from prices); first bar of window: regime fallback
            up = prev_ret > 0
            up = up.where(prev_ret.notna(), regime == "mean_reversion")
            # falling profile: 60-bar evolution below -10 (veto gte -10 -> chop); fallback to regime when not computable
            falling = evo60 < -10
            falling = falling.where(evo60.notna(), regime == "mean_reversion")
            situation = up.astype(bool) & falling.astype(bool)

            rows.append(pd.DataFrame({
                "coin": coin, "window": w, "day": ts.dt.floor("D"),
                "forecast": fc, "next_ret": next_ret, "situation": situation.values,
            }))
        coin_rets[coin] = np.concatenate(rets_all) if rets_all else np.array([])

    reading_base = ("The falling profile is recomputed as the 60-bar close-to-close change below -10 % and the up day as close above "
                    "the prior close inside each window, falling back on the recorded regime (mean_reversion) on bars where the "
                    "prices of the window cannot give them; the coin's mean daily return is the mean of all its 1-bar returns over "
                    "all its windows; the day-clustered t sums the deviations of the cases per UTC day (with a D/(D-1) correction); "
                    "the top half of |forecast| is the upper floor(n/2) cases by |forecast|, ties kept in record order.")

    empty = {
        "status": "not observable",
        "situation_check": {"agreement": None, "passed": False},
        "main_measure": {"name": "mean signed excess next-day return", "value": None,
                         "statistic": None, "threshold": "above 0 with day-clustered t >= 2 to confirm; below 0 with t <= -2 to reject"},
        "supporting_check": None,
        "counts": {"cases": 0, "distinct days": 0},
        "decided_by": "No bars in the record.",
        "reading": reading_base,
    }
    if not rows:
        return empty
    all_df = pd.concat(rows, ignore_index=True)

    # ---------- situation check ----------
    active = all_df[all_df["forecast"].notna() & (all_df["forecast"] != 0)]
    n_active = int(len(active))
    if n_active == 0:
        empty["situation_check"] = {"agreement": None, "passed": False}
        empty["decided_by"] = "No bar has a nonzero forecast: fewer than 100 cases and 50 distinct days."
        return empty
    agree = float(((active["situation"]) & (active["forecast"] < 0)).mean())
    passed = agree >= 0.90
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agree, "passed": False},
            "main_measure": {"name": "mean signed excess next-day return", "value": None, "statistic": None,
                             "threshold": "above 0 with day-clustered t >= 2 to confirm; below 0 with t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": (f"Only {agree:.1%} of the active bars are short bars on an up day in a falling market "
                           "(close above prior close, 60-bar change below -10 %), under the 90 % required."),
            "reading": reading_base,
        }

    # ---------- main measure ----------
    cases = active[active["next_ret"].notna()].copy()
    cases["coin_mean"] = cases["coin"].map(lambda c: float(np.mean(coin_rets[c])) if len(coin_rets[c]) else np.nan)
    cases = cases[cases["coin_mean"].notna()]
    cases["val"] = -(cases["next_ret"] - cases["coin_mean"])
    n = int(len(cases))
    n_days = int(cases["day"].nunique())

    mean_val = float(cases["val"].mean()) if n else None
    t = None
    if n > 0 and n_days > 1:
        dev = cases["val"] - mean_val
        s_d = dev.groupby(cases["day"]).sum()
        var = float((s_d ** 2).sum()) * n_days / (n_days - 1) / (n ** 2)
        se = np.sqrt(var)
        t = float(mean_val / se) if se > 0 else None

    # ---------- supporting check ----------
    sup_val = None
    sup_pass = None
    if n >= 2:
        absf = cases["forecast"].abs().values
        order = np.argsort(-absf, kind="mergesort")
        k = n // 2
        top = cases["val"].values[order[:k]]
        bot = cases["val"].values[order[k:]]
        if len(top) and len(bot):
            sup_val = float(top.mean() - bot.mean())
            sup_pass = bool(sup_val > 0)

    counts = {"cases": n, "distinct days": n_days}
    main = {"name": "mean signed excess next-day return (short)",
            "value": mean_val,
            "statistic": {"name": "t, cases of one day summed", "value": t} if t is not None else None,
            "threshold": "above 0 with t >= 2 (and supporting check) to confirm; below 0 with t <= -2 to reject"}
    sup = {"name": "mean signed excess return, top half of |forecast| minus bottom half",
           "value": sup_val, "passed": sup_pass}

    # ---------- decision ----------
    if n < 100 or n_days < 50:
        status = "not observable"
        decided = f"Minimum counts not reached: {n} cases (need 100) and {n_days} distinct days (need 50)."
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed (zero spread), so neither the confirm nor the reject rule is met."
    elif mean_val > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean signed excess return is above 0 with a t of 2 or more and the supporting check passes."
    elif mean_val < 0 and t <= -2:
        status = "rejected"
        decided = "The mean signed excess return is below 0 with a t of -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "A t of 2 or more with the supporting check failing is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agree, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
