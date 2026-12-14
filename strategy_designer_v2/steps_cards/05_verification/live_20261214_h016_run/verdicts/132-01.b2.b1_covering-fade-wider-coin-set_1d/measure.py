import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    SHARP = 2.0
    MIN_CASES = 30
    MIN_DAYS = 20

    # ---------- 1. situation check ----------
    n_active = 0
    n_known = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            vol = pd.to_numeric(d["volume"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            r = close.pct_change()
            sd_incl = r.rolling(20, min_periods=20).std()
            sd_prev = r.shift(1).rolling(20, min_periods=20).std()
            z_incl = r / sd_incl
            z_prev = r / sd_prev
            known = z_incl.notna() | z_prev.notna()
            sharp = (z_incl >= SHARP - 1e-9) | (z_prev >= SHARP - 1e-9)
            active = fc != 0
            n_active += int(active.sum())
            ak = active & known
            n_known += int(ak.sum())
            n_agree += int((ak & sharp & (fc < 0)).sum())
            vratio = vol / vol.rolling(20, min_periods=20).mean()
            d["_close"] = close
            d["_fc"] = fc
            d["_vratio"] = vratio
            prepared[coin][w] = d

    if n_known > 0:
        agreement = n_agree / n_known
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    reading = ("The sharp rally is recomputed from closes inside each window as the 1-day return over the std of the "
               "last 20 daily returns, a bar counting as the situation if either the std including or excluding that "
               "day gives >= 2, and active bars too early in a window to compute it are left out of the agreement; "
               "cases are short bets (forecast rising in size by >= 2 points from its low since the last bet or flat), "
               "the first per 5-bar grid cell of each window, with no extra regime filter; the volume ratio's 20-volume "
               "mean includes the case's own bar; the clustered t uses the day-summed deviations with a G/(G-1) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean short-direction excess 5-bar move", "value": None,
                             "statistic": None, "threshold": "above 0 with t >= 2 (reject t <= -2)"},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars checkable": int(n_known)},
            "decided_by": (f"Only {agreement:.1%} of the active bars are short bets on a day whose 1-day return is at "
                           f"least 2 times its 20-day std, against the 90% the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin drift: mean of non-overlapping 5-bar returns over all windows
    drift = {}
    for coin, wins in prepared.items():
        rets = []
        for w, d in wins.items():
            c = d["_close"].values
            idx = np.arange(0, len(c) - H, H)
            for i in idx:
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []
    for coin, wins in prepared.items():
        for w, d in wins.items():
            c = d["_close"].values
            m = np.maximum(-d["_fc"].values, 0.0)
            level = 0.0
            taken = set()
            for t in range(len(m)):
                if m[t] <= 0:
                    level = 0.0
                    continue
                level = min(level, m[t])
                if m[t] - level >= BAND - 1e-12:
                    level = m[t]
                    cell = t // H
                    if cell in taken:
                        continue
                    taken.add(cell)
                    if t + H >= len(c):
                        continue
                    if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                        continue
                    if not np.isfinite(drift[coin]):
                        continue
                    ret = c[t + H] / c[t] - 1.0
                    cases.append({
                        "coin": coin,
                        "day": d["timestamp"].iloc[t].floor("D"),
                        "x": -(ret - drift[coin]),
                        "vr": float(d["_vratio"].iloc[t]) if pd.notna(d["_vratio"].iloc[t]) else np.nan,
                    })

    cdf = pd.DataFrame(cases, columns=["coin", "day", "x", "vr"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    mean_x = float(cdf["x"].mean()) if n_cases else None
    t_main = None
    if n_cases >= 2:
        dev = cdf["x"] - mean_x
        g = dev.groupby(cdf["day"]).sum()
        G = len(g)
        if G >= 2:
            var = (g ** 2).sum() / n_cases ** 2 * G / (G - 1)
            se = np.sqrt(var)
            t_main = float(mean_x / se) if se > 0 else None

    diff = None
    t_welch = None
    sub = cdf.dropna(subset=["vr"])
    if len(sub) >= 2:
        med = sub["vr"].median()
        heavy = sub.loc[sub["vr"] > med, "x"]
        light = sub.loc[sub["vr"] <= med, "x"]
        if len(heavy) >= 1 and len(light) >= 1:
            diff = float(heavy.mean() - light.mean())
        if len(heavy) >= 2 and len(light) >= 2:
            tt = stats.ttest_ind(heavy, light, equal_var=False)
            if np.isfinite(tt.statistic):
                t_welch = float(tt.statistic)
    sup_pass = (diff > 0) if diff is not None else None

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases on 20 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_main is not None and t_main <= -2:
        status = "rejected"
        decided = "The mean short-direction excess move has t <= -2: rallies keep rising."
    elif t_welch is not None and t_welch <= -2:
        status = "rejected"
        decided = "The heavy-minus-light difference has Welch t <= -2: heavy rallies fade less than light ones."
    elif (mean_x is not None and mean_x > 0 and t_main is not None and t_main >= 2
          and diff is not None and diff > 0):
        status = "confirmed"
        decided = "The mean short-direction excess 5-day move is above 0 with t >= 2 and heavy minus light is above 0."
    else:
        status = "inconclusive"
        if t_main is not None and t_main >= 2 and mean_x > 0:
            decided = "The main measure is positive with t >= 2 but heavy minus light is at or below 0 with Welch t > -2."
        else:
            decided = "The mean move has |t| < 2 and no reject rule is met: every other result is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": "mean short-direction excess 5-bar move (minus coin's normal 5-day drift)",
            "value": mean_x,
            "statistic": None if t_main is None else {"name": "t, same-day cases taken together", "value": t_main},
            "threshold": "confirm: above 0 with t >= 2; reject: t <= -2",
        },
        "supporting_check": {
            "name": "heavy minus light volume-ratio excess move (Welch t %s)" % (
                "n/a" if t_welch is None else f"{t_welch:.3f}"),
            "value": diff,
            "passed": None if sup_pass is None else bool(sup_pass),
        },
        "counts": {"cases": n_cases, "distinct days": n_days},
        "decided_by": decided,
        "reading": reading,
    }
