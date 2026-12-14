import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.gap_to_high.last_history_value"

    # ---------- 1. situation check: does the forecast do what the Fidelity says? ----------
    # Situation: the close's swing-scaled gap below its 30-day closing high, d <= 0, is smaller than
    # twice its usual size (the standardised gap d_s = d*10/mean|d| above -20), so the short is non-zero.
    # Side: short (the outcome is a fall).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(df), np.nan)
            for t in range(len(df)):
                f = fc[t]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                d = raw[t]
                if not np.isfinite(d) or d > 1e-12:
                    continue
                past = raw[max(0, t - 60):t]
                past = past[np.isfinite(past)]
                if len(past) >= 20:
                    m = np.mean(np.abs(past))
                    if m > 0:
                        ds = max(-20.0, min(20.0, d * 10.0 / m))
                        in_sit = ds > -20.0 + 1e-9
                    else:
                        in_sit = False
                else:
                    # the scale cannot be rebuilt from the recorded history: a gap below the high counts
                    in_sit = True
                if in_sit and f < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "Welch t of excess 3-day return, nearest-to-high forecast tercile minus farthest"
    threshold = "confirm t <= -2 with mean gain > 0; reject t >= +2; else inconclusive; at least 30 grid cases per tercile (90 in all)"
    reading = ("Situation rebuilt from the raw gap standardised over its last 60 recorded values (bar t left out, "
               "at least 20, else any gap <= 0 counts); terciles are the pooled cases sorted by forecast (stable sort) "
               "split into thirds of floor(n/3), the coin's mean 3-day return is taken on the 0,3,6,... grid of all "
               "its windows, and too few cases are reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the close sits "
                           "within twice its usual swing-scaled gap of its 30-day closing high, so the config does "
                           "not express the plan's situation and side."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin mean 3-day return over all windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for t in range(0, len(c) - H, H):
                if np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0:
                    rets.append(c[t + H] / c[t] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    cases_f = []
    cases_x = []
    for coin, wins in bars.items():
        mu = coin_mean.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            for t in range(0, len(df) - H, H):
                if tr[t] != "falling" or ag[t] != "agitated":
                    continue
                f = fc[t]
                if not np.isfinite(f) or f >= 0:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                cases_f.append(f)
                cases_x.append(c[t + H] / c[t] - 1.0 - mu)

    cases_f = np.array(cases_f, dtype=float)
    cases_x = np.array(cases_x, dtype=float)
    n = len(cases_f)
    k = n // 3
    order = np.argsort(cases_f, kind="mergesort")
    near_x = cases_x[order[:k]] if k > 0 else np.array([])
    far_x = cases_x[order[n - k:]] if k > 0 else np.array([])

    counts = {
        "grid cases in all": int(n),
        "grid cases in nearest tercile": int(len(near_x)),
        "grid cases in farthest tercile": int(len(far_x)),
    }

    gain = float(np.mean(cases_f / 10.0 * cases_x)) if n > 0 else None

    if len(near_x) < 30 or len(far_x) < 30 or n < 90:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name,
                             "value": (float(np.mean(near_x) - np.mean(far_x))
                                       if len(near_x) > 0 and len(far_x) > 0 else None),
                             "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "mean gain (forecast/10) x excess 3-day return > 0",
                                 "value": gain, "passed": (gain > 0) if gain is not None else None},
            "counts": counts,
            "decided_by": "Fewer than 30 grid cases in a tercile (90 in all), the plan's minimum count, were reached.",
            "reading": reading,
        }

    diff = float(np.mean(near_x) - np.mean(far_x))
    tstat = float(stats.ttest_ind(near_x, far_x, equal_var=False).statistic)
    gain_ok = gain is not None and gain > 0

    if tstat <= -2 and gain_ok:
        status = "confirmed"
        decided = "The main t is <= -2 (the nearest tercile falls more) and the mean gain is above 0."
    elif tstat >= 2:
        status = "rejected"
        decided = "The main t is >= +2: closes near the high are followed by smaller falls or larger rises."
    elif tstat <= -2:
        status = "inconclusive"
        decided = "The main t is <= -2 but the mean gain is <= 0."
    else:
        status = "inconclusive"
        decided = "The main t is between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": diff,
                         "statistic": {"name": "Welch t", "value": tstat},
                         "threshold": threshold},
        "supporting_check": {"name": "mean gain (forecast/10) x excess 3-day return > 0",
                             "value": gain, "passed": bool(gain_ok)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
