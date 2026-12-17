import numpy as np
import pandas as pd


def measure(bars):
    H = 48
    BAND = 2.0
    SHARE_MIN = 0.5
    EPS = 1e-9
    RISE_COL = "debug_info.components.rise.last_history_value"
    BURST_COL = "debug_info.components.burst.last_history_value"

    def top2_share(vol, period=24, k=2):
        v = np.asarray(vol, dtype=float)
        out = np.full(len(v), np.nan)
        if len(v) < period:
            return out
        w = np.lib.stride_tricks.sliding_window_view(v, period)
        tot = w.sum(axis=1)
        top = np.sort(w, axis=1)[:, -k:].sum(axis=1)
        with np.errstate(divide="ignore", invalid="ignore"):
            sh = np.where(tot > 0, top / tot, np.nan)
        out[period - 1:] = sh
        return out

    # ---------- situation check + per-coin data ----------
    n_active = 0
    n_agree = 0
    case_rows = []  # (coin, timestamp, abs_forecast, ret48)
    coin_drift = {}

    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for wname in sorted(wins.keys(), key=lambda s: int("".join(ch for ch in s if ch.isdigit()) or 0)):
            df = wins[wname]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).to_numpy()
            vol = df["volume"].astype(float).to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)

            # raw component values: recorded where present, else recomputed from prices
            share_re = top2_share(vol)
            rise_re = np.full(n, np.nan)
            if n > 24:
                rise_re[24:] = (close[24:] / close[:-24] - 1.0) * 100.0
            share = share_re.copy()
            rise = rise_re.copy()
            if BURST_COL in df.columns:
                rec = pd.to_numeric(df[BURST_COL], errors="coerce").to_numpy()
                m = ~np.isnan(rec)
                share[m] = rec[m]
            if RISE_COL in df.columns:
                rec = pd.to_numeric(df[RISE_COL], errors="coerce").to_numpy()
                m = ~np.isnan(rec)
                rise[m] = rec[m]

            situation = (share >= SHARE_MIN - EPS) & (rise > 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

            # forward 48-bar returns inside the window
            fwd = np.full(n, np.nan)
            if n > H:
                fwd[: n - H] = close[H:] / close[: n - H] - 1.0
            # normal drift grid: positions 0, H, 2H, ...
            for p in range(0, n, H):
                if not np.isnan(fwd[p]):
                    grid_rets.append(fwd[p])

            # short bets: rise of short strength by >= band from lowest level since last bet
            ref = 0.0
            used_cells = set()
            for i in range(n):
                f = fc[i]
                if f >= 0:
                    ref = 0.0
                    continue
                s = -f
                if s - ref >= BAND - EPS:
                    ref = s
                    cell = i // H
                    if cell not in used_cells:
                        used_cells.add(cell)
                        if not np.isnan(fwd[i]):
                            coin_cases.append((coin, ts.iloc[i], abs(f), fwd[i]))
                else:
                    ref = min(ref, s)
        drift = float(np.mean(grid_rets)) if len(grid_rets) else np.nan
        coin_drift[coin] = drift
        for c in coin_cases:
            if not np.isnan(drift):
                case_rows.append(c)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9
    main_name = "mean unusual 48-bar move of short cases, in the short direction"
    threshold = "positive with t >= 2 (confirm), negative with t <= -2 (reject)"
    reading_base = (
        "Cases are short bets (forecast strength rising >= 2 points from its lowest level since the last bet, reset at flat/long), "
        "first one per 48-bar grid cell of each window, dropped when the 48-bar return leaves the window; drift is the mean of each coin's "
        "non-overlapping 48-bar grid returns over all windows; t uses day-clustered errors (deviations summed per UTC day of the signal, "
        "G/(G-1) correction); halves are the top and bottom n//2 cases by |forecast| (middle case dropped if n odd); the plan's "
        "'fewer than 100 cases or 50 days' rule is reported as not observable."
    )

    if agreement is None:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "The strategy never took a position (no non-zero forecast), so no case exists.",
            "reading": reading_base,
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (
                f"Only {agreement:.1%} of active bars are short bars with top-2 volume share >= 0.5 and a positive 24-bar return, "
                "below the 90 % required."
            ),
            "reading": reading_base,
        }

    # ---------- criterion ----------
    if case_rows:
        cdf = pd.DataFrame(case_rows, columns=["coin", "ts", "absf", "ret"])
        cdf["drift"] = cdf["coin"].map(coin_drift)
        cdf["unusual"] = -(cdf["ret"] - cdf["drift"])
        cdf["day"] = cdf["ts"].dt.floor("D")
    else:
        cdf = pd.DataFrame(columns=["coin", "ts", "absf", "ret", "drift", "unusual", "day"])

    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    mean_u = float(cdf["unusual"].mean()) if n_cases else None
    t = None
    if n_cases >= 2 and n_days >= 2:
        dev = cdf["unusual"] - mean_u
        S = dev.groupby(cdf["day"]).sum().to_numpy()
        G = len(S)
        var = (G / (G - 1)) * float(np.sum(S ** 2)) / (n_cases ** 2)
        se = np.sqrt(var)
        t = float(mean_u / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        s = cdf.sort_values(["absf", "ts", "coin"], kind="mergesort").reset_index(drop=True)
        h = n_cases // 2
        small = s.iloc[:h]["unusual"]
        large = s.iloc[n_cases - h:]["unusual"]
        sup_val = float(large.mean() - small.mean())
        sup_pass = bool(sup_val >= 0)

    counts = {"cases": n_cases, "distinct days": n_days}
    main = {
        "name": main_name,
        "value": mean_u,
        "statistic": {"name": "t, cases of one day as one piece of evidence", "value": t} if t is not None else None,
        "threshold": threshold,
    }
    support = {
        "name": "larger-|forecast| half mean unusual move minus smaller half's (passes if >= 0)",
        "value": sup_val,
        "passed": sup_pass,
    }

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = f"Minimum counts not reached: {n_cases} cases (need 100) on {n_days} distinct days (need 50)."
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed (zero standard error), so neither rule is met."
    elif mean_u > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 and the larger-|forecast| half moves at least as much as the smaller half."
    elif mean_u < 0 and t <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative (price rose versus drift) with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails (larger half below smaller half), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
