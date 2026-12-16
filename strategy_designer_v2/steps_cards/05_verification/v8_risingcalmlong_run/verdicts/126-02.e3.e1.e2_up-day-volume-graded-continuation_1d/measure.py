import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_COUNT = 30
    RAW = "debug_info.components.vol_excess.last_history_value"

    def fnum(x):
        if x is None:
            return None
        try:
            x = float(x)
        except Exception:
            return None
        return None if not np.isfinite(x) else x

    # ---------- 1. Situation check: up day with volume above its 30-day mean, long ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float)
            chg = close / close.shift(1) - 1.0
            f = df["forecast"].astype(float)
            raw = df[RAW].astype(float) if RAW in df.columns else pd.Series(np.nan, index=df.index)
            active = f.notna() & (f != 0)
            # first bar of a window has no previous close: its up-day status is unknown, left out
            usable = active & chg.notna()
            sit = (chg > 0) & (raw > 0) & (f > 0)
            n_active += int(usable.sum())
            n_agree += int((usable & sit).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on an up day "
                           "with volume above its 30-day mean (raw vol_excess > 0), as the Fidelity's situation requires."
                           if n_active > 0 else "No active bar: the config never takes the plan's position."),
            "reading": "none",
        }

    # ---------- 2. Normal 5-bar drift per coin (non-overlapping grid, all windows together) ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = df.sort_values("timestamp")["close"].astype(float).values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. Cases (bets) and control (zero-forecast up days), once per 5-bar grid cell ----------
    case_x, case_day, ctrl_x = [], [], []
    for coin, wins in bars.items():
        d = drift[coin]
        if not np.isfinite(d):
            continue
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            n = len(df)
            close = df["close"].astype(float).values
            f = df["forecast"].astype(float).fillna(0.0).values
            chg = np.r_[np.nan, close[1:] / close[:-1] - 1.0]
            rc = ((df["regime_trend"].astype(str) == "rising") &
                  (df["regime_agitation"].astype(str) == "calm")).values
            up = np.where(np.isfinite(chg), chg > 0, False)
            # bets: rise of the long forecast of at least the band from its lowest level since last bet
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            for t in range(n):
                if f[t] <= 0:
                    low = 0.0
                    continue
                if f[t] - low >= BAND:
                    bet[t] = True
                    low = f[t]
                else:
                    low = min(low, f[t])
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for k in range(0, n, H):
                cell = range(k, min(k + H, n))
                # case: first bet in the cell that is an up day in the rising calm regime
                for t in cell:
                    if bet[t] and up[t] and rc[t]:
                        if t + H < n and np.isfinite(close[t + H]) and close[t] > 0:
                            case_x.append(close[t + H] / close[t] - 1.0 - d)
                            case_day.append(ts.iloc[t].floor("D"))
                        break
                # control: first up day in rising calm with forecast 0 in the cell
                for t in cell:
                    if up[t] and rc[t] and f[t] == 0:
                        if t + H < n and np.isfinite(close[t + H]) and close[t] > 0:
                            ctrl_x.append(close[t + H] / close[t] - 1.0 - d)
                        break

    case_x = np.array(case_x, dtype=float)
    ctrl_x = np.array(ctrl_x, dtype=float)
    n_case, n_ctrl = len(case_x), len(ctrl_x)

    diff = welch_t = None
    if n_case >= 2 and n_ctrl >= 2:
        diff = float(case_x.mean() - ctrl_x.mean())
        welch_t = fnum(stats.ttest_ind(case_x, ctrl_x, equal_var=False).statistic)

    sup_val = sup_t = None
    n_days = 0
    if n_case >= 1:
        sup_val = float(case_x.mean())
        s = pd.Series(case_x, index=pd.DatetimeIndex(case_day)).groupby(level=0).sum()
        n_days = len(s)
        if n_days >= 2:
            sd = s.std(ddof=1)
            if sd > 0:
                sup_t = float(s.mean() / (sd / np.sqrt(n_days)))

    reading = ("Cases are long bets (forecast rise of at least 2 points from its lowest level since the last bet) "
               "on up days in the rising calm regime read from the record's columns, the control is up days in that "
               "regime with forecast 0, each group taking the first qualifying bar of each 5-bar grid cell per window; "
               "the drift is each coin's mean non-overlapping 5-bar return over all its windows; the supporting t is the "
               "t of the per-day sums of the cases' excess returns; fewer than 30 cases in a group is 'not observable'; "
               "the confirm rule is tested before the reject rule.")

    sup_pass = None if sup_t is None else bool(sup_val > 0 and sup_t >= 2)
    base = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "5-bar excess return over drift, bets minus zero-forecast up days",
            "value": diff,
            "statistic": {"name": "Welch t", "value": welch_t} if welch_t is not None else None,
            "threshold": "confirm: difference > 0 with Welch t >= 2; reject: difference < 0 with Welch t <= -2",
        },
        "supporting_check": {"name": "cases' mean 5-bar return minus coin drift (t, cases of one day summed)",
                             "value": sup_val, "passed": sup_pass},
        "counts": {"cases": n_case, "zero-forecast up days": n_ctrl, "case days": n_days},
        "reading": reading,
    }

    if n_case < MIN_COUNT or n_ctrl < MIN_COUNT:
        base["status"] = "not observable"
        base["decided_by"] = (f"Fewer than 30 cases in a group on the non-overlapping 5-bar grid "
                              f"(cases {n_case}, zero-forecast up days {n_ctrl}).")
        return base

    main_conf = diff is not None and welch_t is not None and diff > 0 and welch_t >= 2
    main_rej = diff is not None and welch_t is not None and diff < 0 and welch_t <= -2
    sup_rej = sup_t is not None and sup_val < 0 and sup_t <= -2

    if main_conf and sup_pass:
        status = "confirmed"
        why = "The difference is positive with Welch t >= 2 and the cases' excess over drift is positive with t >= 2."
    elif main_rej or sup_rej:
        status = "rejected"
        why = ("Heavy-volume up days do worse than light-volume up days with Welch t <= -2."
               if main_rej else "The cases' excess return over drift is negative with t <= -2.")
    elif main_conf:
        status = "inconclusive"
        why = "The main measure meets the confirm rule but the supporting check does not reach t >= 2."
    else:
        status = "inconclusive"
        why = "The main measure's |Welch t| is below 2 and no reject rule is met."
    base["status"] = status
    base["decided_by"] = why
    return base
