import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    LHV = "debug_info.components.light_volume.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation: close below its close 3 bars ago, and 3-day volume lighter than the 20-day mean
    # (log ratio < 0). Expected side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            fall3 = close / close.shift(3) - 1.0
            if LHV in d.columns:
                lv = pd.to_numeric(d[LHV], errors="coerce")
            else:
                lv = pd.Series(np.nan, index=d.index)
            active = fc.notna() & (fc != 0)
            # bars whose 3-bar look-back falls before the window's first row cannot be checked
            checkable = active & fall3.notna()
            n_active += int(checkable.sum())
            agree = checkable & (fall3 < 0) & (lv < 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "t of the slope of 5-bar excess return on forecast, mean_reversion cases, clustered by day"
    threshold = "confirm if t >= 2 (with light-case mean excess > 0); reject if t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("Fewer than 90% of active bars are long bars on a 3-day fall (close below close 3 bars ago) "
                           "with 3-day volume below its 20-day average, as the Fidelity's situation requires."
                           if n_active > 0 else "No active bar could be checked against the plan's situation."),
            "reading": "Active bars whose 3-bar look-back falls before the window's first row are left out of the check.",
        }

    # ---------- 2. Criterion ----------
    # Coin's mean 5-bar return over all windows (non-overlapping grid, every grid bar).
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(close)
            for i in range(0, n - H, H):
                r = close[i + H] / close[i] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        if not np.isfinite(coin_mean.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy()
            reg = d["regime"].astype(str).to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            for i in range(0, n - H, H):
                if reg[i] != "mean_reversion":
                    continue
                r = close[i + H] / close[i] - 1.0
                if not (np.isfinite(r) and np.isfinite(fc[i])) or pd.isna(ts.iloc[i]):
                    continue
                rows.append((ts.iloc[i].floor("D"), float(fc[i]), r - coin_mean[coin]))

    cases = pd.DataFrame(rows, columns=["day", "f", "y"])
    n_all = int(len(cases))
    light = cases[cases["f"] > 0] if n_all else cases
    n_light = int(len(light))

    # supporting check
    light_mean = float(light["y"].mean()) if n_light > 0 else None
    sup_pass = (light_mean > 0) if light_mean is not None else None

    # slope and day-clustered t
    slope, t = None, None
    if n_all >= 3 and cases["f"].std(ddof=0) > 0:
        X = np.column_stack([np.ones(n_all), cases["f"].to_numpy()])
        y = cases["y"].to_numpy()
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        codes = pd.factorize(cases["day"])[0]
        G = int(codes.max() + 1)
        meat = np.zeros((2, 2))
        for g in range(G):
            m = codes == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
        if G > 1 and n_all > 2:
            adj = (G / (G - 1.0)) * ((n_all - 1.0) / (n_all - 2.0))
            V = adj * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            t = float(slope / se) if np.isfinite(se) and se > 0 else None
    n_days = int(cases["day"].nunique()) if n_all else 0

    counts = {
        "cases in all": n_all,
        "cases with forecast > 0": n_light,
        "days of cases": n_days,
    }

    if n_light < 30 or n_all < 60:
        status = "not observable"
        miss = []
        if n_light < 30:
            miss.append(f"fewer than 30 cases with forecast > 0 ({n_light})")
        if n_all < 60:
            miss.append(f"fewer than 60 cases in all ({n_all})")
        decided = "Minimum count not reached: " + " and ".join(miss) + "."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or a single day), so it meets neither the confirm nor the reject rule."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the light-volume cases' mean excess return is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "A positive slope (t >= 2) with a light-case mean excess return at or below 0 is inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, standard errors clustered by day", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 5-bar return of cases with forecast > 0 is above 0",
            "value": light_mean,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are grid bars (positions 0, 5, 10, ... of each window) whose recorded `regime` is "
                    "'mean_reversion' and that have a 5-bar forward return inside the window; the coin's mean is "
                    "over its non-overlapping 5-bar grid returns of all windows; 'the slope's t, by day' is read as "
                    "the OLS slope's t with standard errors clustered by calendar day (CR1)."),
    }
