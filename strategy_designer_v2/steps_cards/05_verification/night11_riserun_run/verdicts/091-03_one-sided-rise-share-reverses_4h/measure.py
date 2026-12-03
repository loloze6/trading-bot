import numpy as np
import pandas as pd


def measure(bars):
    H = 18
    LHV = "debug_info.components.upshare.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce")
            regime = df["regime"].astype(str).values
            falling = regime == "unknown"  # not vetoed to 'chop' by the falling-profile veto
            price_rise = (close > close.shift(6)).values
            price_known = close.shift(6).notna().values
            if LHV in df.columns:
                lhv = pd.to_numeric(df[LHV], errors="coerce").values
                lhv_known = ~np.isnan(lhv)
                rise = np.where(lhv_known, np.nan_to_num(lhv) > 0,
                                np.where(price_known, price_rise, False))
            else:
                rise = np.where(price_known, price_rise, False)
            situation = falling & rise.astype(bool)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    main_name = "mean short-direction 18-bar excess return over coin mean (forecast < 0 grid cases)"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and corr > 0; reject: t <= -2; fewer than 100 cases: not observable"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars inside the falling profile "
                          "(regime not vetoed to chop) after a 6-bar net rise, as the plan's Fidelity requires.",
            "reading": "The falling profile is read from the recorded regime ('unknown' = not vetoed to chop), the rise "
                       "from the raw upshare value > 0 (prices where it is missing).",
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    day = ts.iloc[i]
                    day = day.strftime("%Y-%m-%d") if pd.notna(day) else f"{w}_{i}"
                    coin_cases.append((r, abs(f), day))
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for r, af, day in coin_cases:
            case_rows.append({"x": -(r - mu), "absf": af, "day": day})

    cases = pd.DataFrame(case_rows, columns=["x", "absf", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_x = None
    t_val = None
    corr = None
    if n_cases > 0:
        mean_x = float(cases["x"].mean())
        dev = cases["x"] - mean_x
        day_sums = dev.groupby(cases["day"]).sum().values
        G = len(day_sums)
        if G > 1:
            var = (day_sums ** 2).sum() / (n_cases ** 2) * G / (G - 1)
            se = np.sqrt(var)
            t_val = float(mean_x / se) if se > 0 else None
        if n_cases > 2 and cases["absf"].std() > 0 and cases["x"].std() > 0:
            corr = float(np.corrcoef(cases["absf"].values, cases["x"].values)[0, 1])

    corr_pass = None if corr is None else bool(corr > 0)

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} cases, below the plan's minimum of 100 cases."
    elif t_val is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_x > 0 and t_val >= 2 and corr_pass:
        status = "confirmed"
        decided = "Mean short-direction excess return above 0 with t >= 2 and a positive |forecast| correlation (confirm rule)."
    elif t_val <= -2:
        status = "rejected"
        decided = "Mean short-direction excess return has t <= -2: the price rises more than its drift (reject rule)."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the correlation between |forecast| and the excess return is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "t between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": mean_x,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed together", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "correlation of |forecast| with short-direction excess return",
            "value": corr,
            "passed": corr_pass,
        },
        "counts": {"cases": n_cases, "days": n_days},
        "decided_by": decided,
        "reading": "Cases are grid bars 0, 18, 36, ... of each window with forecast < 0 and a full 18-bar forward return "
                   "in the window, the coin's mean is the mean of its non-overlapping 18-bar grid returns over all its "
                   "windows, days are UTC dates of the case bar (clustered t with G/(G-1) correction), and the falling "
                   "profile is read from the recorded regime ('unknown' = not vetoed to chop).",
    }
