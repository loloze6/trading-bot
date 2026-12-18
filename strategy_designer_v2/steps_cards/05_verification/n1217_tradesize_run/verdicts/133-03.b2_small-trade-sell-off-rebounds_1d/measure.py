import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.crowd_fall.last_history_value"
    H = 2
    BAND = 2.0
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            if "forecast" not in d.columns or "close" not in d.columns:
                continue
            f = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            vol = pd.to_numeric(d["volume"], errors="coerce") if "volume" in d.columns else pd.Series(np.nan, index=d.index)
            cnt = pd.to_numeric(d["trade_count"], errors="coerce") if "trade_count" in d.columns else pd.Series(np.nan, index=d.index)
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)

            prev_close = close.shift(1)
            fall_known = prev_close.notna() & close.notna()
            fall = close < prev_close

            cnt_norm = cnt.shift(1).rolling(30, min_periods=30).mean()
            cnt_known = cnt_norm.notna() & cnt.notna()
            cnt_gate = cnt > cnt_norm

            size = vol / cnt.replace(0, np.nan)
            size_norm_a = size.shift(1).rolling(30, min_periods=30).mean()
            size_norm_b = (vol.shift(1).rolling(30, min_periods=30).sum()
                           / cnt.shift(1).rolling(30, min_periods=30).sum().replace(0, np.nan))
            size_known = size.notna() & (size_norm_a.notna() | size_norm_b.notna())
            size_gate = (size < size_norm_a) | (size < size_norm_b)

            raw_known = raw.notna()
            raw_ok = raw > 0

            for i in range(len(d)):
                fi = f.iloc[i]
                if pd.isna(fi) or fi == 0:
                    continue
                n_active += 1
                if fi <= 0:
                    continue  # expected side is long
                ok = True
                if raw_known.iloc[i]:
                    ok = ok and bool(raw_ok.iloc[i])
                    if fall_known.iloc[i]:
                        ok = ok and bool(fall.iloc[i])
                    if cnt_known.iloc[i]:
                        ok = ok and bool(cnt_gate.iloc[i])
                    if size_known.iloc[i]:
                        ok = ok and bool(size_gate.iloc[i])
                else:
                    ok = (bool(fall_known.iloc[i]) and bool(fall.iloc[i])
                          and bool(cnt_known.iloc[i]) and bool(cnt_gate.iloc[i])
                          and bool(size_known.iloc[i]) and bool(size_gate.iloc[i]))
                if ok:
                    n_agree += 1

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    reading = ("Situation: raw component > 0 on a falling close, trade count above its prior 30-bar mean and average "
               "trade size (volume/trade_count) below either its prior 30-bar mean or prior 30-bar volume/count ratio, "
               "each gate checked only where computable inside the window, long side = forecast > 0; "
               "a case is the first bet (forecast rise of >= 2 points from its lowest positive level since the last bet, "
               "from 0 after flat) in each cell of the window's 2-bar grid, its return taken from that bet bar's close "
               "over 2 bars within the window; drift = coin's mean 2-bar return on the grid over all windows; "
               "day-clustered t uses deviations summed per UTC date with a G/(G-1) correction; median split puts "
               "forecast > median in the upper half and <= median in the lower half; the plan's minimum counts give "
               "'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "mean unusual 2-bar move (long)", "value": None, "statistic": None,
                             "threshold": "day-clustered t >= 2 (confirm) or <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of the plan's situation "
                           "(a falling day with trade count above and trade size below their 30-day norms)."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # drift per coin
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (unusual, forecast, day)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            f = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).to_numpy()
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                fi = f[i]
                if fi <= 0:
                    ref = 0.0
                    continue
                if fi - ref >= BAND:
                    bet[i] = True
                    ref = fi
                else:
                    ref = min(ref, fi)
            for start in range(0, n, H):
                for i in range(start, min(start + H, n)):
                    if bet[i]:
                        if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0 \
                                and not pd.isna(ts.iloc[i]):
                            r = c[i + H] / c[i] - 1.0
                            cases.append((r - drift[coin], float(f[i]), ts.iloc[i].strftime("%Y-%m-%d")))
                        break

    n_cases = len(cases)
    days = sorted(set(x[2] for x in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_u = None
    t_cl = None
    if n_cases > 0:
        u = np.array([x[0] for x in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby([x[2] for x in cases]).sum().to_numpy()
        G = len(dev)
        if G > 1:
            var = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_cl = float(mean_u / se) if se > 0 else None

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        fc = np.array([x[1] for x in cases])
        u = np.array([x[0] for x in cases])
        med = np.median(fc)
        up = u[fc > med]
        lo = u[fc <= med]
        if len(up) >= 2 and len(lo) >= 2:
            tw = stats.ttest_ind(up, lo, equal_var=False).statistic
            if np.isfinite(tw):
                sup_val = float(tw)
                sup_pass = bool(tw > 0)
            else:
                sup_pass = False
        else:
            sup_pass = False

    main = {"name": "mean unusual 2-bar move (long)",
            "value": mean_u,
            "statistic": {"name": "day-clustered t", "value": t_cl} if t_cl is not None else None,
            "threshold": "positive with day-clustered t >= 2 to confirm; negative with t <= -2 to reject"}
    sup = {"name": "Welch t, upper minus lower half by median forecast", "value": sup_val, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum count not reached: {n_cases} cases (need 100) on {n_days} distinct days (need 60).")
    elif t_cl is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither confirm nor reject is met."
    elif mean_u > 0 and t_cl >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean unusual move positive with day-clustered t >= 2 and the upper-half Welch t > 0."
        else:
            status = "inconclusive"
            decided = "Main measure meets the confirm rule but the supporting check fails, which the plan calls inconclusive."
    elif mean_u < 0 and t_cl <= -2:
        status = "rejected"
        decided = "Mean unusual move negative with day-clustered t <= -2."
    else:
        status = "inconclusive"
        decided = "Day-clustered t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
