import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.fade.last_history_value"

    def _sign(x):
        return np.sign(np.asarray(x, dtype=float))

    # ---------- gather per coin, per window ----------
    frames = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            d["coin"] = coin
            d["window"] = w
            ts = pd.to_datetime(d["timestamp"], utc=True)
            d["day"] = ts.dt.floor("D")
            close = d["close"].astype(float)
            d["r_today"] = close / close.shift(1) - 1.0          # inside the window only
            d["r_next"] = close.shift(-1) / close - 1.0           # inside the window only
            x = d["r_today"].shift(1)
            # rolling 60-pair lag-one Pearson correlation, ending at today's return
            d["coef_px"] = d["r_today"].rolling(60, min_periods=60).corr(x)
            d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce")
            if RAW in d.columns:
                d["raw"] = pd.to_numeric(d[RAW], errors="coerce")
            else:
                d["raw"] = np.nan
            frames.append(d)

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean of (forecast/10) x excess next-day return", "value": None,
                             "statistic": None, "threshold": "mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"distinct days with a nonzero forecast": 0},
            "decided_by": "No bars in the record: fewer than 300 distinct days carry a nonzero forecast.",
            "reading": "none",
        }

    all_bars = pd.concat(frames, ignore_index=True)

    # ---------- situation check ----------
    active = all_bars[all_bars["forecast"].notna() & (all_bars["forecast"] != 0)].copy()
    chk = active[active["r_today"].notna()].copy()
    # coefficient sign: from prices when 60 pairs exist in the window, else from the recorded raw value
    # (raw = coef x z(today's return), so sign(coef) = sign(raw) x sign(today's return))
    coef_sign = _sign(chk["coef_px"].values)
    fallback = np.isnan(chk["coef_px"].values)
    coef_sign[fallback] = _sign(chk["raw"].values[fallback]) * _sign(chk["r_today"].values[fallback])
    in_situation = coef_sign > 0
    right_side = _sign(chk["forecast"].values) == -_sign(chk["r_today"].values)
    right_side &= _sign(chk["r_today"].values) != 0
    ok = in_situation & right_side
    n_chk = len(chk)
    agreement = float(ok.mean()) if n_chk > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Situation checked on active bars with a same-window prior close: autocorrelation recomputed from the "
               "window's closes where 60 pairs exist, else its sign taken from the recorded raw value times today's "
               "return sign, and the side as minus today's return; the t clusters cases by summing their deviations "
               "per UTC day across coins; the supporting split uses cases strictly above vs strictly below the median "
               "|forecast|; the 300-day minimum counts distinct days among the measured cases.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "mean of (forecast/10) x excess next-day return", "value": None,
                             "statistic": None,
                             "threshold": "mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_chk)},
            "decided_by": ("Fewer than 90% of the nonzero-forecast bars have a positive 60-day lag-one autocorrelation "
                           "with the forecast opposite to the day's return, so the config does not do what the "
                           "Fidelity's situation and fade describe."),
            "reading": reading,
        }

    # ---------- main measure ----------
    coin_mu = all_bars.groupby("coin")["r_next"].mean()   # mean daily return over all windows of the coin
    cases = active[active["r_next"].notna()].copy()
    cases["excess"] = cases["r_next"] - cases["coin"].map(coin_mu)
    cases["v"] = cases["forecast"] / 10.0 * cases["excess"]
    N = len(cases)
    n_days = int(cases["day"].nunique()) if N else 0

    mean_v = None
    t_v = None
    if N > 0:
        mean_v = float(cases["v"].mean())
        dev = cases["v"] - mean_v
        per_day = dev.groupby(cases["day"]).sum().values
        if n_days > 1:
            se = np.sqrt(np.sum(per_day ** 2) * n_days / (n_days - 1)) / N
            t_v = float(mean_v / se) if se > 0 else None

    # ---------- supporting check ----------
    diff = None
    sup_pass = None
    if N > 0:
        absf = cases["forecast"].abs()
        med = absf.median()
        sv = _sign(cases["forecast"].values) * cases["excess"].values
        hi = sv[(absf > med).values]
        lo = sv[(absf < med).values]
        if len(hi) > 0 and len(lo) > 0:
            diff = float(np.mean(hi) - np.mean(lo))
            sup_pass = bool(diff > 0)
        else:
            sup_pass = False

    counts = {"distinct days with a nonzero forecast": n_days, "cases": int(N)}

    main = {"name": "mean of (forecast/10) x excess next-day return",
            "value": mean_v,
            "statistic": {"name": "t of the mean, cases summed per day", "value": t_v} if t_v is not None else None,
            "threshold": "mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject"}
    support = {"name": "mean sign(forecast) x excess return, |forecast| above median minus below",
               "value": diff, "passed": sup_pass}

    if n_days < 300:
        status = "not observable"
        decided = f"Only {n_days} distinct days carry a nonzero forecast, below the plan's minimum of 300."
    elif t_v is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_v > 0 and t_v >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main measure's mean is positive with t >= 2 and the supporting check's difference is above 0."
    elif mean_v < 0 and t_v <= -2:
        status = "rejected"
        decided = "The main measure's mean is negative with t <= -2: fading the move loses against holding."
    elif t_v >= 2:
        status = "inconclusive"
        decided = "The main measure's t is >= 2 but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
