import numpy as np
import pandas as pd


def measure(bars):
    LAG_COL = "debug_info.components.lag.last_history_value"
    MKT_THRESHOLD = -0.05
    BAND = 2.0
    MIN_DAYS = 30
    EPS = 1e-12

    def other_close_cols(df):
        cols = [c for c in df.columns if c.startswith("other_close_")]
        return sorted(cols, key=lambda c: int(c.split("_")[-1]))

    def market_move(df):
        # Mean log one-day move of all the run's coins (the coin and the others), inside the window.
        closes = [pd.to_numeric(df["close"], errors="coerce")]
        for c in other_close_cols(df):
            closes.append(pd.to_numeric(df[c], errors="coerce"))
        rets = []
        for s in closes:
            s = s.where(s > 0)
            rets.append(np.log(s / s.shift(1)))
        mat = pd.concat(rets, axis=1)
        return mat.mean(axis=1, skipna=True)

    def coin_lag(df):
        # The coin's one-day move against the other coins' mean move (sign only matters).
        c = pd.to_numeric(df["close"], errors="coerce").where(lambda s: s > 0)
        own = np.log(c / c.shift(1))
        oth = []
        for col in other_close_cols(df):
            s = pd.to_numeric(df[col], errors="coerce").where(lambda s: s > 0)
            oth.append(np.log(s / s.shift(1)))
        if oth:
            om = pd.concat(oth, axis=1).mean(axis=1, skipna=True)
        else:
            om = pd.Series(np.nan, index=df.index)
        recomputed = own - om
        if LAG_COL in df.columns:
            rec = pd.to_numeric(df[LAG_COL], errors="coerce")
            return rec.where(rec.notna(), recomputed)
        return recomputed

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            mkt = market_move(df)
            lag = coin_lag(df)
            active = f != 0
            # active bars where the situation cannot be computed (no previous bar in the window) are left out
            known = active & mkt.notna() & lag.notna()
            situation = (mkt <= MKT_THRESHOLD + EPS) & (lag < 0)
            ok = known & situation & (f > 0)
            n_active += int(known.sum())
            n_agree += int(ok.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess next-day return of long forecast-rise cases (coin return minus coin's mean daily return)"
    threshold_txt = "confirm: mean > 0 with day-clustered t >= 2 and deeper-fall half beats shallower half; reject: mean < 0 with t <= -2"
    sup_name = "deeper-fall half mean excess minus shallower-fall half mean excess (split at median market move)"
    reading_base = (
        "Situation = market mean log move of all run coins <= -0.05 and the coin's raw lag < 0 with a long forecast, "
        "active bars without a previous bar in the window are left out of the share; cases are every bar where the "
        "forecast rises >= 2 points above its lowest long level since the last bet (reset at flat), not filtered by "
        "regime columns; the day-clustered t uses a D/(D-1) correction; the deeper half is cases with market move "
        "strictly below the median, the rest the shallower half; fewer than 30 case days is reported as not observable."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (
                "Fewer than 90 % of the active bars are crash-day bars (market move <= -0.05) where the coin lagged "
                "the others with a long forecast, as the plan's Fidelity requires."
                if n_active > 0 else "No active bars on which the situation could be checked."
            ),
            "reading": reading_base,
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        # coin's mean daily return over all windows
        all_r = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            r = (c.shift(-1) / c - 1).iloc[:-1]
            all_r.append(r.dropna())
        if not all_r:
            continue
        allr = pd.concat(all_r)
        if len(allr) == 0:
            continue
        drift = float(allr.mean())

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            mkt = market_move(df).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            low = 0.0
            for i in range(len(df)):
                fi = f[i]
                if fi <= 0:
                    low = 0.0
                    continue
                if fi - low >= BAND - EPS:
                    low = fi
                    if i + 1 < len(df) and np.isfinite(c[i]) and np.isfinite(c[i + 1]) and c[i] > 0:
                        ret = c[i + 1] / c[i] - 1.0
                        day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                        if day is not None:
                            case_rows.append({
                                "coin": coin, "window": w, "day": day,
                                "excess": ret - drift,
                                "mkt": mkt[i] if np.isfinite(mkt[i]) else np.nan,
                            })
                else:
                    low = min(low, fi)

    cases = pd.DataFrame(case_rows, columns=["coin", "window", "day", "excess", "mkt"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["excess"] - mean_ex
        S = dev.groupby(cases["day"]).sum()
        var = float((S ** 2).sum()) * n_days / (n_days - 1)
        se = np.sqrt(var) / n_cases
        if se > 0:
            t_val = float(mean_ex / se)

    # supporting check
    sup_val = None
    sup_pass = None
    sub = cases.dropna(subset=["mkt", "excess"])
    if len(sub) >= 2:
        med = float(sub["mkt"].median())
        deep = sub[sub["mkt"] < med]
        shallow = sub[sub["mkt"] >= med]
        if len(deep) > 0 and len(shallow) > 0:
            sup_val = float(deep["excess"].mean() - shallow["excess"].mean())
            sup_pass = bool(sup_val > 0)

    counts = {"distinct case days": n_days, "cases": n_cases}
    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": {"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None,
        "threshold": threshold_txt,
    }
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}
    sc = {"agreement": agreement, "passed": True}

    if n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": main,
            "supporting_check": sup,
            "counts": counts,
            "decided_by": f"Only {n_days} distinct case days, fewer than the plan's minimum of 30.",
            "reading": reading_base,
        }

    if t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed (no spread among case days), so neither rule is met."
    elif mean_ex > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean excess next-day return above 0 with t >= 2, and the deeper-fall half beats the shallower half."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the deeper-fall half does not beat the shallower half, which the plan calls inconclusive."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean excess next-day return below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
