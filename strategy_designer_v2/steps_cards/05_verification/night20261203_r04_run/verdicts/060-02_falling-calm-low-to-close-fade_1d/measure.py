import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    PUSH_COL = "debug_info.components.push_fade.last_history_value"
    PUSH_MIN = 1.0
    MIN_DAYS = 30

    def recompute_push(df):
        # Fallback only: close-to-low distance as a share of the close, over the std of the last 30 daily returns
        # (current bar included, exclude_current 0), inside the window.
        c = df["close"].astype(float)
        dist = (c - df["low"].astype(float)) / c
        vol = c.pct_change().rolling(30, min_periods=30).std()
        return dist / vol

    active_total = 0
    active_agree = 0
    coin_means = {}
    case_rows = []

    for coin, wins in bars.items():
        # coin's mean daily return over all windows together (returns inside windows only)
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).values
            if len(c) > 1:
                r = c[1:] / c[:-1] - 1.0
                all_rets.append(r[np.isfinite(r)])
        coin_means[coin] = float(np.mean(np.concatenate(all_rets))) if all_rets and sum(len(a) for a in all_rets) > 0 else np.nan

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if PUSH_COL in df.columns:
                push = pd.to_numeric(df[PUSH_COL], errors="coerce")
            else:
                push = pd.Series(np.nan, index=df.index)
            rec = recompute_push(df)
            push = push.where(push.notna(), rec).values
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values

            situation = (trend == "falling") & (agit == "calm") & np.isfinite(push) & (push >= PUSH_MIN)
            active = fc != 0
            active_total += int(active.sum())
            active_agree += int((active & situation & (fc < 0)).sum())

            c = df["close"].astype(float).values
            nxt = np.full(len(c), np.nan)
            if len(c) > 1:
                nxt[:-1] = c[1:] / c[:-1] - 1.0
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            for i in np.where(fc < 0)[0]:
                if np.isfinite(nxt[i]) and np.isfinite(coin_means[coin]):
                    case_rows.append({
                        "day": ts.iloc[i],
                        "y": -(nxt[i] - coin_means[coin]),
                        "absf": abs(fc[i]),
                    })

    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean next-day excess return of the short cases, signed for the short side"
    threshold = "confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2"
    sup_name = "OLS slope of signed next-day excess return on abs(forecast)"
    reading = ("Situation = regime_trend 'falling' and regime_agitation 'calm' and recorded push (recomputed from prices "
               "where not recorded) >= 1.0 with forecast < 0; the t is the day-clustered t (deviations from the mean "
               "summed per UTC day, with a G/(G-1) correction); the plan's 'fewer than 30 case days' is reported as "
               "not observable as the workflow requires; cases on a window's last bar have no next-day return and are left out.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct case days": None, "active bars": int(active_total)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars in the falling, calm "
                           "regime with a close-to-low push of at least 1.0 usual move, as the Fidelity's situation requires."
                           if active_total > 0 else "The record has no bar with a non-zero forecast to check against the situation."),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["day", "y", "absf"])
    n = len(cases)
    n_days = int(cases["day"].nunique()) if n else 0
    counts = {"distinct case days": n_days, "cases": int(n)}

    mean = float(cases["y"].mean()) if n else None
    t = None
    if n > 0 and n_days > 1:
        dev = cases["y"] - mean
        S = dev.groupby(cases["day"]).sum().values
        G = len(S)
        var = (G / (G - 1)) * float(np.sum(S ** 2)) / (n ** 2)
        t = float(mean / np.sqrt(var)) if var > 0 else None

    slope = None
    if n >= 3 and cases["absf"].nunique() > 1:
        slope = float(stats.linregress(cases["absf"].values, cases["y"].values).slope)
    sup_pass = (slope > 0) if slope is not None else None

    main = {"name": main_name, "value": mean,
            "statistic": {"name": "day-clustered t of the mean", "value": t} if t is not None else None,
            "threshold": threshold}
    sup = {"name": sup_name, "value": slope, "passed": sup_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case days, fewer than the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean signed excess return is above 0 with t >= 2 and the supporting slope is positive."
    elif mean < 0 and t <= -2:
        status = "rejected"
        decided = "The mean signed excess return is below 0 with t <= -2: the next day rises more than usual after such pushes."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting slope is at or below 0 (or not computable), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
