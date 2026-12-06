import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    LHV = "debug_info.components.close_loc.last_history_value"

    def close_loc(df):
        # raw value from the record where present, recomputed from prices elsewhere
        hi = df["high"].astype(float)
        lo = df["low"].astype(float)
        cl = df["close"].astype(float)
        rng = hi - lo
        calc = (cl - lo) / rng.where(rng > 0)
        if LHV in df.columns:
            raw = pd.to_numeric(df[LHV], errors="coerce")
            return raw.where(raw.notna(), calc)
        return calc

    # ---------- 1. situation check ----------
    # Fidelity: situation = close location on any day (the regime is checked elsewhere), side = short (a fall)
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            cl = close_loc(df).values
            active = fc != 0
            situation = np.isfinite(cl)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the config never takes the short the plan's situation expects."
                           if n_active == 0 else
                           "Fewer than 90% of the active bars are short bars with a defined close location, "
                           "so the config does not trade the plan's situation on the plan's side."),
            "reading": "The situation is any day with a defined close location, side short; the regime is left out of this check.",
        }

    # ---------- 2. main measure ----------
    # normal drift: coin's mean non-overlapping 2-bar return over all its windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            for i in range(0, len(c) - H, H):
                if c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases_x, cases_e = [], []
    for coin, wins in bars.items():
        for w, df in wins.items():
            c = df["close"].astype(float).values
            cl = close_loc(df).values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            for i in range(0, len(c) - H, H):
                if tr[i] != "rising" or ag[i] != "calm":
                    continue
                if not (np.isfinite(cl[i]) and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                if not np.isfinite(drift[coin]):
                    continue
                cases_x.append(float(cl[i]))
                cases_e.append(c[i + H] / c[i] - 1.0 - drift[coin])

    x = np.array(cases_x)
    e = np.array(cases_e)
    n_all = int(len(x))
    if n_all > 0:
        q_lo = np.quantile(x, 1.0 / 3.0)
        q_hi = np.quantile(x, 2.0 / 3.0)
        upper = e[x >= q_hi]
        lower = e[x <= q_lo]
    else:
        upper = np.array([])
        lower = np.array([])
    n_up, n_lo = int(len(upper)), int(len(lower))

    diff = None
    tval = None
    if n_up >= 2 and n_lo >= 2:
        diff = float(np.mean(upper) - np.mean(lower))
        t = stats.ttest_ind(upper, lower, equal_var=False).statistic
        tval = float(t) if np.isfinite(t) else None

    # ---------- supporting check: timing gain on the regime's days ----------
    mean_daily = {}
    for coin, wins in bars.items():
        r = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            if len(c) > 1:
                rr = c[1:] / c[:-1] - 1.0
                r.extend(rr[np.isfinite(rr)].tolist())
        mean_daily[coin] = float(np.mean(r)) if r else np.nan

    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            c = df["close"].astype(float).values
            pos = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            day = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").values
            for i in range(len(c) - 1):
                if tr[i] != "rising" or ag[i] != "calm":
                    continue
                if not (np.isfinite(pos[i]) and np.isfinite(c[i]) and np.isfinite(c[i + 1]) and c[i] > 0):
                    continue
                gain = pos[i] * (c[i + 1] / c[i] - 1.0)
                mkt = pos[i] * mean_daily[coin]
                if np.isfinite(mkt):
                    rows.append((day[i], gain - mkt))
    if rows:
        tdf = pd.DataFrame(rows, columns=["day", "timing"])
        timing = float(tdf.groupby("day")["timing"].mean().mean())
        support_pass = bool(timing > 0)
    else:
        timing = None
        support_pass = None

    # ---------- decision ----------
    counts = {"upper third grid cases": n_up, "lower third grid cases": n_lo,
              "in-regime grid cases": n_all}
    if n_up < 30 or n_lo < 30 or n_all < 90:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_up} upper-third and {n_lo} lower-third cases "
                   f"(30 each needed), {n_all} in-regime grid cases (90 needed).")
    elif diff is None or tval is None:
        status = "inconclusive"
        decided = "Welch t could not be computed, so neither the confirm nor the reject rule is met."
    elif diff < 0 and tval <= -2:
        if support_pass:
            status = "confirmed"
            decided = "Upper minus lower third is negative with Welch t <= -2 and the timing gain is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming t (<= -2) whose supporting check (timing gain above 0) fails is inconclusive."
    elif diff > 0 and tval >= 2:
        status = "rejected"
        decided = "Upper minus lower third is positive with Welch t >= +2: high closes are followed by stronger returns."
    else:
        status = "inconclusive"
        decided = "Welch t lies between -2 and +2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": "upper-third minus lower-third mean 2-bar excess return (by close location)",
            "value": diff,
            "statistic": ({"name": "Welch t", "value": tval} if tval is not None else None),
            "threshold": "confirm: negative with Welch t <= -2 (and supporting check passes); reject: positive with Welch t >= +2",
        },
        "supporting_check": {
            "name": "book timing gain on rising-calm days (mean daily gain before costs minus market part)",
            "value": timing,
            "passed": support_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Thirds are pooled over all coins' in-regime grid cases (upper: close_loc >= its 2/3 quantile, "
                    "lower: <= its 1/3 quantile, ties kept), drift is each coin's mean non-overlapping 2-bar return "
                    "over all its windows, the regime-day timing uses each bar's held position times the next "
                    "close-to-close return minus the position times the coin's mean daily return, and the plan's "
                    "'fewer cases -> inconclusive' is reported as 'not observable' per the workflow."),
    }
