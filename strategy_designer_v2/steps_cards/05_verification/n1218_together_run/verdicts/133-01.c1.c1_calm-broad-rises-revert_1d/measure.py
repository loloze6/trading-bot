import re
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_DAYS = 30

    reading = (
        "Situation recomputed from prices inside each window (coin 3-bar close return > 0 and, among the other coins with a "
        "valid 3-bar return on that bar, a share strictly rising > 0.5), bars whose situation cannot be computed (first 3 bars "
        "of a window) left out of the check; a case is a short-side bet (|forecast| rising >= 2 points from its lowest level "
        "on the short side since the last bet, reset at flat or a side change), the first such bet in each 5-bar grid cell "
        "(positions 0,5,10,... of each window), its return taken from the signal bar's close over 5 bars inside the window; "
        "normal drift is the coin's mean 5-bar return on the same grid over all its windows; the t clusters cases by UTC "
        "calendar day of the signal bar (deviations summed per day, G/(G-1) correction); the supporting check compares "
        "cases with |forecast| strictly above vs strictly below the median of the cases' |forecast| (not computable, so not "
        "passed, if either side is empty); the plan's 30-day minimum is applied as 'not observable'."
    )

    def to_num(s):
        return pd.to_numeric(s, errors="coerce").astype(float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = to_num(df["close"])
            fc = to_num(df["forecast"]).fillna(0.0)
            coin_ret3 = close / close.shift(3) - 1.0
            other_cols = [c for c in df.columns if re.fullmatch(r"other_close_\d+", str(c))]
            if other_cols:
                oc = df[other_cols].apply(pd.to_numeric, errors="coerce").astype(float)
                oret = oc / oc.shift(3) - 1.0
                valid = oret.notna().sum(axis=1)
                up = (oret > 0).sum(axis=1)
                share = pd.Series(np.where(valid > 0, up / valid.replace(0, np.nan), np.nan), index=df.index)
            else:
                share = pd.Series(np.nan, index=df.index)
            computable = coin_ret3.notna() & share.notna()
            situ = (coin_ret3 > 0) & (share > 0.5)
            active = (fc != 0) & computable
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual 5-bar move after short bets (short direction)"
    thr = "mean > 0 with day-clustered t >= 2 (confirm), t <= -2 (reject), with at least 30 distinct case days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the coin's 3-day "
                           "return is above 0 and more than half of the other coins rose over 3 days"
                           if n_active > 0 else "No bar has a non-zero forecast, so the plan's short situation is never traded"),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, ret, absf)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = to_num(df["close"]).values
            fc = to_num(df["forecast"]).fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            # bets on the short side
            ref = 0.0
            prev_side = 0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                side = -1 if f < 0 else (1 if f > 0 else 0)
                if side != prev_side:
                    ref = 0.0
                if side == -1:
                    mag = -f
                    if mag - ref >= BAND:
                        bet[i] = True
                        ref = mag
                    else:
                        ref = min(ref, mag)
                else:
                    ref = 0.0
                prev_side = side
            seen_cells = set()
            for i in np.where(bet)[0]:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                if pd.isna(ts.iloc[i]):
                    continue
                coin_cases.append((coin, ts.iloc[i].strftime("%Y-%m-%d"),
                                   close[i + H] / close[i] - 1.0, abs(fc[i])))
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan
        cases.extend(coin_cases)

    rows = []
    for coin, day, r, af in cases:
        d = drift.get(coin, np.nan)
        if np.isfinite(d):
            rows.append((day, -(r - d), af))
    cdf = pd.DataFrame(rows, columns=["day", "u", "absf"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"distinct case days": n_days, "cases": n_cases}

    mean_u = float(cdf["u"].mean()) if n_cases else None
    t = None
    if n_cases > 0 and n_days > 1:
        dev = cdf["u"] - mean_u
        S = dev.groupby(cdf["day"]).sum().values
        G = len(S)
        var = (G / (G - 1)) * np.sum(S ** 2) / (n_cases ** 2)
        if var > 0:
            t = float(mean_u / np.sqrt(var))

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = cdf["absf"].median()
        top = cdf.loc[cdf["absf"] > med, "u"]
        bot = cdf.loc[cdf["absf"] < med, "u"]
        if len(top) > 0 and len(bot) > 0:
            sup_val = float(top.mean() - bot.mean())
            sup_pass = bool(sup_val >= 0)
        else:
            sup_pass = False

    main = {"name": main_name, "value": mean_u,
            "statistic": {"name": "t of the mean, same-day cases summed", "value": t} if t is not None else None,
            "threshold": thr}
    sup = {"name": "top-half |forecast| mean unusual move minus bottom-half", "value": sup_val, "passed": sup_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case days, fewer than the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean unusual move above 0 with t >= 2 and top-half minus bottom-half mean >= 0."
    elif t <= -2:
        status = "rejected"
        decided = "The mean unusual move has t <= -2: after broad calm rallies the coin keeps rising beyond its drift."
    elif mean_u > 0 and t >= 2:
        status = "inconclusive"
        decided = "The main measure meets the confirm rule but the supporting check fails, which the plan calls inconclusive."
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
