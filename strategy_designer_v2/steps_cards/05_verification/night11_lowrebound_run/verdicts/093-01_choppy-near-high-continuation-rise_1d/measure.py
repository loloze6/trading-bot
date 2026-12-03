import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.dist_high.last_history_value"
    POST = "debug_info.components.dist_high.post_pipeline_value"
    OFF_POST = "debug_info.components.offset.post_pipeline_value"

    def col(df, name):
        if name in df.columns:
            return pd.to_numeric(df[name], errors="coerce")
        return pd.Series(np.nan, index=df.index)

    # ---------- per-coin drifts (over all windows together) ----------
    drift5 = {}
    drift1 = {}
    for coin, wins in bars.items():
        r5_all, r1_all = [], []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            n = len(c)
            for i in range(0, n, H):
                if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    r5_all.append(c[i + H] / c[i] - 1.0)
            if n > 1:
                r1 = c[1:] / c[:-1] - 1.0
                r1_all.extend([x for x in r1 if np.isfinite(x)])
        drift5[coin] = float(np.mean(r5_all)) if r5_all else np.nan
        drift1[coin] = float(np.mean(r1_all)) if r1_all else np.nan

    # ---------- situation check + data collection ----------
    n_active = 0
    n_agree = 0
    cases = []      # (day, forecast, excess)
    gains = []      # supporting check gains

    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = col(df, "forecast")
            raw_rec = col(df, RAW)
            post = col(df, POST)
            off_post = col(df, OFF_POST)
            pos = col(df, "postRebalance_current_allocation")
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            day = ts.dt.floor("D")
            in_prof = raw_rec.notna()

            # rebuild the raw distance (recorded where present, else from prices)
            hi = close.rolling(30, min_periods=1).max()
            raw_re = (close / hi - 1.0) * 100.0
            raw = raw_rec.where(raw_rec.notna(), raw_re)
            denom = raw.abs().shift(1).rolling(60, min_periods=20).mean()
            x = (raw * 10.0 / denom).clip(-20, 20)
            x = x.where(denom > 0, 0.0)
            rebuilt_ok = denom.notna()
            exp_val = (x + 10.0) / 2.0
            # where the rebuild lacks history (window start), use the recorded transformed values
            fallback = (post + off_post) / 2.0
            exp_val = exp_val.where(rebuilt_ok, fallback)
            exp_sign = np.sign(exp_val)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & in_prof & (np.sign(fc) == exp_sign)
            n_agree += int(agree.sum())

            c = close.values
            n = len(c)
            # grid cases
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not in_prof.iloc[i] or not np.isfinite(fc.iloc[i]):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                if not np.isfinite(drift5[coin]):
                    continue
                ex = c[i + H] / c[i] - 1.0 - drift5[coin]
                cases.append((day.iloc[i], float(fc.iloc[i]), ex))
            # supporting check
            for i in range(n - 1):
                if not in_prof.iloc[i]:
                    continue
                p = pos.iloc[i]
                if not (np.isfinite(p) and np.isfinite(c[i]) and np.isfinite(c[i + 1]) and c[i] > 0):
                    continue
                if not np.isfinite(drift1[coin]):
                    continue
                gains.append(p * (c[i + 1] / c[i] - 1.0) - p * drift1[coin])

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = agreement >= 0.90
    reading = ("The profile is taken as the bars where dist_high is recorded (the 'unknown' regime that carries the "
               "strategy), the expected side as the sign of the rebuilt (standardised distance + 10) / 2, the drift as "
               "the coin's mean 5-bar grid return over all its windows, and the slope's t as a day-clustered OLS t.")

    threshold = "confirm: slope > 0 with t >= 2 and supporting check > 0; reject: slope < 0 with t <= -2"
    main_name = "slope of 5-day excess return on forecast, pooled"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are choppy-profile bars on the side "
                           "the plan expects (long nearer the 30-day high than usual, short deeper)."),
            "reading": reading,
        }

    # ---------- main measure ----------
    n_cases = len(cases)
    days = [cs[0] for cs in cases]
    n_days = int(pd.Series(days).nunique()) if n_cases else 0

    slope = None
    tval = None
    if n_cases >= 3:
        f = np.array([cs[1] for cs in cases], dtype=float)
        y = np.array([cs[2] for cs in cases], dtype=float)
        X = np.column_stack([np.ones_like(f), f])
        XtX = X.T @ X
        try:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            g = pd.Series(days).astype(str).values
            meat = np.zeros((2, 2))
            dfc = pd.DataFrame({"g": g, "s0": X[:, 0] * e, "s1": X[:, 1] * e})
            sums = dfc.groupby("g")[["s0", "s1"]].sum().values
            for s in sums:
                meat += np.outer(s, s)
            G = sums.shape[0]
            N, K = X.shape
            corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if G > 1 and N > K else 1.0
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(slope / se) if np.isfinite(se) and se > 0 else None
        except np.linalg.LinAlgError:
            slope, tval = None, None

    sup_val = float(np.mean(gains)) if gains else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    counts = {"grid cases in the profile": int(n_cases), "distinct days": int(n_days)}

    if n_cases < 200 or n_days < 100:
        status = "not observable"
        decided = ("Minimum count not reached: fewer than 200 grid cases in the profile or fewer than 100 distinct "
                   "days (%d cases, %d days)." % (n_cases, n_days))
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Confirm: the slope is positive with t >= 2 and the supporting check is positive."
        else:
            status = "inconclusive"
            decided = "Inconclusive: a positive slope with t >= 2 whose supporting check is not positive."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, clustered by day", "value": tval} if tval is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean position gain in profile minus position x coin mean daily return",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
