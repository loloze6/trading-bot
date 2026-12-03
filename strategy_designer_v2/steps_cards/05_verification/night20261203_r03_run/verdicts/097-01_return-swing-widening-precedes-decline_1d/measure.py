import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    RAW = "debug_info.components.swing_growth.last_history_value"

    def raw_from_prices(close):
        r = close.pct_change()
        s10 = r.rolling(10, min_periods=10).std(ddof=1)
        s90 = r.rolling(90, min_periods=90).std(ddof=1)
        return s10 / s90 - 1.0

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            fallback = raw_from_prices(close)
            raw = raw.where(raw.notna(), fallback)
            active = f.notna() & (f != 0)
            situ = (raw > 0) & (f < 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars to compare with the plan's situation (10-day over 90-day return swing above 1, short)."
                           if n_active == 0 else
                           "Fewer than 90 % of the bars with a nonzero forecast are short bars where the 10-day return "
                           "standard deviation exceeds the 90-day one, as the plan's situation requires."),
            "reading": "Situation taken as the raw swing_growth value above 0 (recomputed from closes where not recorded) with a negative forecast.",
        }

    # ---------- 2. per-coin normal drift ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. cases and grid bars ----------
    case_vals = []
    case_days = []
    grid_excess = []
    grid_fc = []
    for coin, wins in bars.items():
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            n = len(df)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            inreg = ((df["regime_trend"].astype(str) == "rising") &
                     (df["regime_agitation"].astype(str) == "calm")).to_numpy()

            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                if f[i] >= 0:
                    ref = 0.0
                    continue
                m = -f[i]
                ref = min(ref, m)
                if m - ref >= BAND:
                    bet[i] = True
                    ref = m

            # one case per grid cell: the first bet in rising calm
            for start in range(0, n, H):
                for i in range(start, min(start + H, n)):
                    if bet[i] and inreg[i]:
                        if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                            r = c[i + H] / c[i] - 1.0
                            case_vals.append(-(r - d))
                            case_days.append(ts.iloc[i].strftime("%Y-%m-%d"))
                        break

            # non-overlapping grid bars in the regime
            for i in range(0, n - H, H):
                if inreg[i] and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_excess.append(c[i + H] / c[i] - 1.0 - d)
                    grid_fc.append(f[i])

    n_cases = len(case_vals)
    n_days = len(set(case_days))

    # main measure: mean and day-clustered t
    mean_u = None
    t_u = None
    if n_cases > 0:
        x = np.asarray(case_vals, dtype=float)
        mean_u = float(x.mean())
        dev = pd.Series(x - mean_u).groupby(pd.Series(case_days)).sum().to_numpy()
        D = len(dev)
        if D > 1:
            var = (D / (D - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            if var > 0:
                t_u = float(mean_u / np.sqrt(var))

    # supporting check
    ge = np.asarray(grid_excess, dtype=float)
    gf = np.asarray(grid_fc, dtype=float)
    nz = gf[gf != 0]
    sup_t = None
    sup_pass = None
    n_large = 0
    n_flat = int(np.sum(gf == 0))
    if len(nz) > 0:
        med = float(np.median(nz))
        a = ge[(gf != 0) & (gf < med)]
        b = ge[gf == 0]
        n_large = len(a)
        if len(a) >= 2 and len(b) >= 2:
            tt = stats.ttest_ind(a, b, equal_var=False).statistic
            if np.isfinite(tt):
                sup_t = float(tt)
    sup_pass = bool(sup_t is not None and sup_t <= -1.0)

    counts = {
        "distinct days with cases": n_days,
        "cases": n_cases,
        "grid bars with larger shorts": n_large,
        "grid bars at forecast 0": n_flat,
    }

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, below the plan's minimum of 30."
    elif t_u is not None and mean_u > 0 and t_u >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The unusual move in the short direction is positive with t >= 2 and the supporting check passes (Welch t <= -1)."
        else:
            status = "inconclusive"
            decided = "The unusual move meets the confirm rule (positive, t >= 2) but the supporting check fails."
    elif t_u is not None and mean_u < 0 and t_u <= -2:
        status = "rejected"
        decided = "The unusual move in the short direction is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the unusual move lies between -2 and 2 (or cannot be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "mean unusual 5-day move in the short direction per case",
            "value": mean_u,
            "statistic": {"name": "t of the mean, cases of one day taken together", "value": t_u} if t_u is not None else None,
            "threshold": "confirm: positive with t >= 2 and supporting check passed; reject: negative with t <= -2; at least 30 distinct days with cases",
        },
        "supporting_check": {
            "name": "Welch t of excess 5-day return, larger shorts minus forecast 0, rising calm grid bars",
            "value": sup_t,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first short bet (forecast magnitude rising >= 2 from its lowest since the last bet, reset at flat) "
                    "in rising calm per 5-bar grid cell of its window, its return taken from that bet's close over 5 bars inside the window, "
                    "drift being the coin's mean non-overlapping 5-bar return over all its windows; the day-clustered standard error uses "
                    "the summed per-day deviations with a D/(D-1) correction; fewer than 30 case days gives 'not observable'."),
    }
