import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.stretch_age.last_history_value"

    # ---------- 1. Situation check: falling, agitated stretch (raw age > 0), long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & raw.notna() & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 10-day excess return (return minus coin's normal 10-day drift) on forecast, pooled"
    threshold = "confirm: t >= 2 with positive forecast-weighted excess; reject: t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in the situation on the long side": n_agree},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the stretch's raw age "
                           "(BelowAverageAgitatedAgeComponent minus 19) is above 0, so the config does not hold only "
                           "the falling, agitated stretch the Fidelity names." if n_active > 0 else
                           "No bar has a non-zero forecast, so the config never takes the position the Fidelity names."),
            "reading": "Situation bars are those with a recorded raw stretch_age value above 0 (age past the offset of 19); active bars without a recorded raw value count as not agreeing.",
        }

    # ---------- 2. Criterion ----------
    # normal drift per coin: mean 10-day return over the non-overlapping grid of all its windows
    drift = {}
    samples = []  # (coin, forecast, return)
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if rt[i] == "falling" and ra[i] == "agitated" and np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((fc[i], r))
        if coin_rets:
            drift[coin] = float(np.mean(coin_rets))
            for f, r in coin_cases:
                samples.append((coin, float(f), r - drift[coin]))

    n_cases = len(samples)
    coins_with_cases = len(set(s[0] for s in samples))
    counts = {"grid cases inside the regime": n_cases, "coins with cases": coins_with_cases}
    reading = ("Grid cases are the regime bars (regime_trend falling, regime_agitation agitated) with forecast > 0 at "
               "positions 0, 10, 20, ... of each window with a full 10-bar return inside the window, and the minimum "
               "of 40 cases and 4 coins is read on that sample; the normal drift is each coin's mean 10-day return on "
               "the same grid over all its windows; the slope's t is the ordinary least-squares t of excess on forecast.")

    slope = None
    t_val = None
    wmean = None
    if n_cases >= 3:
        f = np.array([s[1] for s in samples])
        y = np.array([s[2] for s in samples])
        if np.ptp(f) > 0:
            res = stats.linregress(f, y)
            slope = float(res.slope)
            t_val = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None
        if f.sum() > 0:
            wmean = float(np.sum(f * y) / np.sum(f))
    elif n_cases > 0:
        f = np.array([s[1] for s in samples])
        y = np.array([s[2] for s in samples])
        if f.sum() > 0:
            wmean = float(np.sum(f * y) / np.sum(f))

    support_pass = None if wmean is None else bool(wmean > 0)

    main = {"name": main_name, "value": slope,
            "statistic": None if t_val is None else {"name": "OLS t of slope", "value": t_val},
            "threshold": threshold}
    supp = {"name": "forecast-weighted mean excess 10-day return > 0", "value": wmean, "passed": support_pass}

    if n_cases < 40 or coins_with_cases < 4:
        status = "not observable"
        decided = ("Minimum not reached: %d grid cases inside the regime (need 40) on %d coins (need 4)."
                   % (n_cases, coins_with_cases))
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and support_pass:
        status = "confirmed"
        decided = "Confirm rule: slope t >= 2 and the forecast-weighted excess 10-day return is positive."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: a confirming slope (t >= 2) with a non-positive forecast-weighted excess return."
    elif t_val <= -2:
        status = "rejected"
        decided = "Reject rule: slope t <= -2, rises after old stretches are smaller than after young ones."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
