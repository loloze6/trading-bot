import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    BAND = 2.0
    FALL_TH = -2.0
    VOL_P = 20
    MIN_CASES = 30
    MIN_DAYS = 20
    EPS = 1e-9

    reading = ("The detector's unrecorded fall2 is rebuilt per window from closes as the 1-bar return two bars earlier "
               "over the standard deviation (ddof 1) of the 20 one-bar returns ending on that bar, falling back to the "
               "detector's 'trending' slot only on early window bars where it cannot be rebuilt; a case is a short-side "
               "bet (a rise of |forecast| on the short side of at least 2 points from its lowest level since the last bet, "
               "reset at flat), kept once per 20-bar grid cell of each window (the first one); the drift is the coin's "
               "mean 20-bar return on the non-overlapping grid of all its windows; t groups cases by UTC day (clustered "
               "standard error with a G/(G-1) correction); fewer than 30 cases or 20 days gives 'not observable'.")

    def prep(df):
        df = df.copy()
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
        df = df.sort_values("timestamp").reset_index(drop=True)
        df["close"] = pd.to_numeric(df["close"], errors="coerce")
        df["forecast"] = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
        return df

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- criterion data ----------
    cases = []  # dicts: coin, ts, ret, absf
    drift_samples = {}

    for coin, wins in bars.items():
        drift_samples.setdefault(coin, [])
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = prep(df)
            c = df["close"].values.astype(float)
            n = len(df)
            f = df["forecast"].values.astype(float)

            # fall2 rebuild
            r1 = pd.Series(c).pct_change()
            sd = r1.rolling(VOL_P, min_periods=VOL_P).std(ddof=1)
            vs = r1 / sd
            fall2 = vs.shift(2).values
            reg = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * n)

            for i in range(n):
                if f[i] != 0:
                    n_active += 1
                    if np.isfinite(fall2[i]):
                        sit = fall2[i] <= FALL_TH + EPS
                    else:
                        sit = reg[i] == "trending"
                    if sit and f[i] < 0:
                        n_agree += 1

            # drift grid
            for i in range(0, n, H):
                if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    drift_samples[coin].append(c[i + H] / c[i] - 1.0)

            # short-side bets
            ref = 0.0
            seen_cells = set()
            for i in range(n):
                if f[i] < 0:
                    m = -f[i]
                    if m - ref >= BAND - EPS:
                        ref = m
                        cell = i // H
                        if cell not in seen_cells:
                            seen_cells.add(cell)
                            if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                                cases.append({"coin": coin, "ts": df["timestamp"].iloc[i],
                                              "ret": c[i + H] / c[i] - 1.0, "absf": m})
                    else:
                        ref = min(ref, m)
                else:
                    ref = 0.0

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)
    sit_check = {"agreement": None if agreement is None else float(agreement), "passed": passed}

    main_name = "mean short-signed unusual 20-bar move (return minus coin drift) per case"
    thr = "confirm: mean > 0 with day-grouped t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": sit_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the coin's one-day "
                           "return two bars earlier was at most -2 usual daily moves (no active bars at all)"
                           if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are short bars where the coin's one-day "
                           "return two bars earlier was at most -2 usual daily moves."),
            "reading": reading,
        }

    drift = {k: (float(np.mean(v)) if len(v) else np.nan) for k, v in drift_samples.items()}
    rows = []
    for cs in cases:
        d = drift.get(cs["coin"], np.nan)
        if not np.isfinite(d):
            continue
        rows.append({"day": cs["ts"].floor("D") if pd.notna(cs["ts"]) else None,
                     "x": -(cs["ret"] - d), "absf": cs["absf"]})
    cdf = pd.DataFrame(rows, columns=["day", "x", "absf"]).dropna()
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    mean = float(cdf["x"].mean()) if n_cases else None
    t = None
    if n_cases >= 2 and n_days >= 2:
        dev = cdf["x"] - mean
        s = dev.groupby(cdf["day"]).sum().values
        G = len(s)
        var = (G / (G - 1.0)) * float(np.sum(s ** 2)) / (n_cases ** 2)
        if var > 0:
            t = float(mean / np.sqrt(var))

    rho = None
    if n_cases >= 3:
        r, _ = stats.spearmanr(cdf["absf"].values, cdf["x"].values)
        if np.isfinite(r):
            rho = float(r)
    sup_pass = None if rho is None else bool(rho > 0)

    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (need 30) on {n_days} distinct days (need 20).")
    elif t is not None and mean > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: mean short-signed unusual move positive with t >= 2 and Spearman correlation above 0."
    elif t is not None and mean < 0 and t <= -2:
        status = "rejected"
        decided = "Reject rule met: mean short-signed unusual move negative with t <= -2."
    else:
        status = "inconclusive"
        if t is not None and mean > 0 and t >= 2:
            decided = "Inconclusive: positive mean with t >= 2 but the supporting Spearman correlation is not above 0."
        else:
            decided = "Inconclusive: the t of the mean short-signed unusual move lies between -2 and 2 (or cannot be computed)."

    return {
        "status": status,
        "situation_check": sit_check,
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": None if t is None else {"name": "t of the mean, cases grouped by day", "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "Spearman(|forecast|, short-signed unusual move) > 0",
                             "value": rho, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
