import re
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_DAYS = 30

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. Situation check ----------
    # Plan's situation: own 3-day return > 0 AND share of other coins up over 3 days > 0.5; side: short.
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0

    # ---------- 2. Cases ----------
    case_rows = []  # (coin, day, signal_ret, size)
    drift_by_coin = {}

    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = num(df["close"]).to_numpy(dtype=float)
            fc = num(df["forecast"]).fillna(0.0).to_numpy(dtype=float)
            n = len(df)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            days = ts.dt.normalize()

            # own 3-day return, inside the window only
            own3 = np.full(n, np.nan)
            if n > 3:
                own3[3:] = close[3:] / close[:-3] - 1.0

            # share of other coins up over 3 days (up / counted)
            other_cols = [c for c in df.columns if re.fullmatch(r"other_close_\d+", str(c))]
            if other_cols:
                oc = np.column_stack([num(df[c]).to_numpy(dtype=float) for c in other_cols])
                r3 = np.full_like(oc, np.nan)
                if n > 3:
                    r3[3:] = oc[3:] / oc[:-3] - 1.0
                valid = np.isfinite(r3)
                counted = valid.sum(axis=1)
                up = (np.where(valid, r3, 0.0) > 0).sum(axis=1)
                with np.errstate(invalid="ignore", divide="ignore"):
                    share = np.where(counted > 0, up / np.maximum(counted, 1), np.nan)
            else:
                share = np.full(n, np.nan)

            for t in range(n):
                if fc[t] != 0:
                    if not (np.isfinite(own3[t]) and np.isfinite(share[t])):
                        n_active_uncomputable += 1
                        continue
                    n_active += 1
                    if own3[t] > 0 and share[t] > 0.5 and fc[t] < 0:
                        n_agree += 1

            # drift grid: positions 0, H, 2H, ...
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)

            # short bets: a rise of the short forecast of at least the band from its lowest level since last bet
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for t in range(n):
                if fc[t] < 0:
                    s = -fc[t]
                    if s - ref >= BAND:
                        bet[t] = True
                        ref = s
                    else:
                        ref = min(ref, s)
                else:
                    ref = 0.0

            # once per grid cell: the first bet in each cell
            seen = set()
            for t in range(n):
                if not bet[t]:
                    continue
                cell = t // H
                if cell in seen:
                    continue
                seen.add(cell)
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                if pd.isna(days.iloc[t]):
                    continue
                coin_cases.append((days.iloc[t], close[t + H] / close[t] - 1.0, abs(fc[t])))

        drift = float(np.mean(grid_rets)) if grid_rets else np.nan
        drift_by_coin[coin] = drift
        for d, r, sz in coin_cases:
            if np.isfinite(drift):
                case_rows.append((coin, d, -(r - drift), sz))

    reading = ("Situation computed from closes inside each window (own close vs 3 bars earlier; other coins' share up = "
               "up / coins with both closes), active bars whose 3-day values cannot be computed in-window left out of "
               "the agreement; cases are short bets (forecast rise of >= 2 points on the short side) taken first per "
               "5-bar grid cell with a full in-window 5-bar return, drift = coin's mean 5-bar return on the window "
               "grids, t clusters cases by UTC day, check excludes cases at the median size, and the plan's "
               "'fewer than 30 distinct days' rule is applied as the minimum count (not observable).")

    main_name = "mean short-direction 5-day unusual move (return minus drift)"
    threshold = "confirm: mean > 0 with t >= 2 and check > 0; reject: mean < 0 with t <= -2"

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct days carrying cases": 0, "cases": 0},
            "decided_by": "The forecast is never active, so no case of the idea exists.",
            "reading": reading,
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of active bars are short bars where the coin rose over 3 days and more "
                           "than half of the other coins rose over 3 days."),
            "reading": reading,
        }

    sit = {"agreement": float(agreement), "passed": True}

    if case_rows:
        cdf = pd.DataFrame(case_rows, columns=["coin", "day", "u", "size"])
    else:
        cdf = pd.DataFrame(columns=["coin", "day", "u", "size"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"distinct days carrying cases": n_days, "cases": n_cases}

    mean_u = float(cdf["u"].mean()) if n_cases else None
    t_stat = None
    if n_cases > 0 and n_days > 1:
        dev = cdf["u"].to_numpy(dtype=float) - mean_u
        per_day = pd.Series(dev).groupby(cdf["day"].values).sum().to_numpy()
        var = (n_days / (n_days - 1)) * np.sum(per_day ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        t_stat = float(mean_u / se) if se > 0 else None

    check_val = None
    check_pass = None
    if n_cases > 0:
        med = cdf["size"].median()
        above = cdf.loc[cdf["size"] > med, "u"]
        below = cdf.loc[cdf["size"] < med, "u"]
        if len(above) > 0 and len(below) > 0:
            check_val = float(above.mean() - below.mean())
            check_pass = bool(check_val > 0)
        else:
            check_pass = False

    main = {"name": main_name, "value": mean_u,
            "statistic": ({"name": "t of the mean, cases clustered by day", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": threshold}
    supp = {"name": "mean unusual move above-median size minus below-median size",
            "value": check_val, "passed": check_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than {MIN_DAYS} distinct days carry cases ({n_days}), the plan's minimum."
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_stat >= 2:
        if check_pass:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 and the size check is above 0."
        else:
            status = "inconclusive"
            decided = "The mean unusual move is positive with t >= 2 but the size check is not above 0."
    elif mean_u < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2: the rise continues beyond drift."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
