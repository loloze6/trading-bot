import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.scaled_fall_3d.last_history_value"

    # ---------- 1. Situation check: active bars must be bars after a 3-day fall, on the short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # fallback where the raw value is not recorded: the 3-day return from prices (sign only matters)
            ret3 = close / close.shift(H) - 1.0
            raw_sign_val = raw.where(raw.notna(), ret3)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw_sign_val < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean short-direction excess 3-bar return (vs coin's mean 3-bar return) of in-regime forecast<0 cases"
    threshold_txt = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars after a negative "
                           "3-day scaled return, as the Fidelity's situation (a 3-day fall, short) requires."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    case_rows = []  # (day, excess, abs_forecast)
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            tr = d["regime_trend"].astype(str).values
            ag = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if (np.isfinite(fc[i]) and fc[i] < 0 and tr[i] == "falling" and ag[i] == "calm"):
                    coin_cases.append((ts.iloc[i].normalize(), r, abs(float(fc[i]))))
        if len(coin_rets) == 0:
            continue
        drift = float(np.mean(coin_rets))
        for day, r, af in coin_cases:
            case_rows.append((day, -(r - drift), af))

    n_cases = len(case_rows)
    days = sorted(set(c[0] for c in case_rows))
    n_days = len(days)
    counts = {"independent case-days in the regime": int(n_days), "cases": int(n_cases)}

    mean_ex = None
    t_val = None
    slope = None
    if n_cases > 0:
        x = np.array([c[1] for c in case_rows], dtype=float)
        mean_ex = float(np.mean(x))
        dev = pd.Series(x - mean_ex, index=[c[0] for c in case_rows])
        S = dev.groupby(level=0).sum().values
        D = len(S)
        if D > 1:
            var_mean = (D / (D - 1.0)) * np.sum(S ** 2) / (n_cases ** 2)
            if var_mean > 0:
                t_val = float(mean_ex / np.sqrt(var_mean))
        a = np.array([c[2] for c in case_rows], dtype=float)
        if n_cases >= 2 and np.var(a) > 0:
            slope = float(np.polyfit(a, x, 1)[0])

    slope_pass = None if slope is None else bool(slope > 0)

    if n_days < 30:
        status = "not observable"
        decided = f"Fewer than 30 independent case-days in the regime ({n_days}), the plan's minimum."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean excess could not be computed, so neither confirm nor reject is met."
    elif mean_ex > 0 and t_val >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "Mean excess is positive with t >= 2 and the supporting slope is above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the slope on abs(forecast) is at or below 0 (inconclusive rule)."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean excess is negative with t <= -2: a rebound beyond the coin's usual drift (reject rule)."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed together", "value": t_val},
            "threshold": threshold_txt,
        },
        "supporting_check": {"name": "OLS slope of short-direction excess on abs(forecast)",
                             "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are grid bars (positions 0,3,6,... of each window, with a full 3-bar forward return inside it) "
                    "with forecast < 0 and regime_trend 'falling' and regime_agitation 'calm'; the coin's mean 3-bar return "
                    "is over all its grid bars in all windows; the t uses deviations summed per UTC calendar day with a "
                    "D/(D-1) correction; independent case-days are distinct UTC days holding at least one case."),
    }
