import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_CASES = 30

    def _ts(df):
        return pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

    # ---------- 1. Situation check (from prices; detector components are not recorded) ----------
    n_active = 0
    n_checkable = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float)
            r1 = close.pct_change()
            # several readings of "usual daily move": std of 20 daily returns incl./excl. the fall day, ddof 0/1
            variants = []
            for ddof in (0, 1):
                vol_incl = r1.rolling(20, min_periods=20).std(ddof=ddof)
                vol_excl = vol_incl.shift(1)
                variants.append((r1 / vol_incl).shift(2))
                variants.append((r1 / vol_excl).shift(2))
            vz = pd.concat(variants, axis=1)
            vz = vz.replace([np.inf, -np.inf], np.nan)
            fall_known = vz.notna().any(axis=1)
            fall_ok = (vz <= -2.0 + 1e-9).any(axis=1)
            since = close / close.shift(2) - 1.0
            since_known = since.notna()
            since_ok = since < 0.0
            active = fc != 0
            checkable = active & fall_known & since_known
            n_active += int(active.sum())
            n_checkable += int(checkable.sum())
            n_agree += int((checkable & fall_ok & since_ok & (fc < 0)).sum())

    if n_checkable > 0:
        agreement = n_agree / n_checkable
    else:
        agreement = None
    passed = bool(agreement is not None and agreement >= 0.9) if n_active > 0 else True
    if n_active > 0 and agreement is None:
        passed = False

    reading = ("Situation recomputed from closes within each window (fall-day return over std of 20 daily returns, "
               "any of incl./excl. the fall day and ddof 0/1, at most -2, and close below the close two bars before, "
               "short side), active bars too early in a window to recompute left out; a case is the first short bet "
               "(forecast rise of at least 2 points on the short side) in each 10-bar grid cell from each window's "
               "first row, drift is the coin's mean 10-bar return on that grid over all its windows, t is clustered "
               "by day, and fewer than 30 cases is not observable.")

    main_name = "mean excess 10-bar short return vs the coin's normal drift, before costs"
    thr = "confirm: mean > 0 with t >= 2 and rank correlation > 0; reject: t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "checkable active bars": n_checkable},
            "decided_by": ("Fewer than 90 % of the active bars are short bars after an unrecovered fall of at most "
                           "-2 usual daily moves two bars earlier, as the plan's Fidelity situation requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # normal drift per coin
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            for p in range(0, len(c) - H, H):
                a, b = c[p], c[p + H]
                if np.isfinite(a) and np.isfinite(b) and a != 0:
                    rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, excess, |forecast|)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float).values
            ts = _ts(df)
            ref = 0.0
            bets = []
            for i in range(len(f)):
                if f[i] >= 0:
                    ref = 0.0
                    continue
                m = -f[i]
                if m - ref >= BAND - 1e-12:
                    bets.append(i)
                    ref = m
                else:
                    ref = min(ref, m)
            seen = set()
            for i in bets:
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= len(c):
                    continue
                a, b = c[i], c[i + H]
                if not (np.isfinite(a) and np.isfinite(b)) or a == 0:
                    continue
                ret = b / a - 1.0
                excess = -(ret - drift[coin])
                day = ts.iloc[i]
                day = day.strftime("%Y-%m-%d") if pd.notna(day) else f"{coin}-{w}-{i}"
                cases.append((day, excess, abs(f[i])))

    n = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    D = len(days)
    counts = {"cases": n, "days": D}

    mean = None
    t = None
    rho = None
    if n > 0:
        x = np.array([e for _, e, _ in cases])
        mean = float(x.mean())
        if D >= 2:
            dev = pd.Series(x - mean).groupby([d for d, _, _ in cases]).sum().values
            var = (D / (D - 1)) * np.sum(dev ** 2) / n ** 2
            if var > 0:
                t = float(mean / np.sqrt(var))
        if n >= 3:
            s = np.array([z for _, _, z in cases])
            r = stats.spearmanr(s, x)
            rv = r.correlation if hasattr(r, "correlation") else r[0]
            rho = float(rv) if np.isfinite(rv) else None

    sup_pass = None if rho is None else bool(rho > 0)

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} cases across all coins and windows, under the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess short return could not be computed, so neither rule is met."
    elif t >= 2 and mean > 0 and sup_pass:
        status = "confirmed"
        decided = "The mean excess short return is above 0 with t >= 2 and the rank correlation is positive."
    elif t <= -2:
        status = "rejected"
        decided = "The mean excess short return has t <= -2: the coins rose more than their drift after the slides."
    elif t >= 2 and mean > 0:
        status = "inconclusive"
        decided = "A confirming t with a rank correlation of 0 or below is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": None if t is None else {"name": "t of the mean, cases clustered by day", "value": t},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "Spearman rank correlation of |forecast| at signal with excess short return",
            "value": rho,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
