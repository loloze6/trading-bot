import numpy as np
import pandas as pd


def measure(bars):
    H = 18
    BAND = 2.0
    MIN_DAYS = 30
    LHV = "debug_info.components.up_run_len.last_history_value"
    MAX_BARS = 30

    def price_up_run(close):
        # Length of the run of higher closes broken by a down close at bar t, capped at max_bars.
        n = len(close)
        run_before = np.zeros(n, dtype=int)  # rising closes ending at t-1
        cur = 0
        for i in range(1, n):
            run_before[i] = cur
            if close[i] > close[i - 1]:
                cur += 1
            else:
                cur = 0
        out = np.zeros(n, dtype=float)
        for i in range(1, n):
            if close[i] < close[i - 1]:
                out[i] = min(run_before[i], MAX_BARS)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = df["close"].astype(float).to_numpy()
            fc = df["forecast"].astype(float).fillna(0.0).to_numpy()
            prun = price_up_run(close)
            if LHV in df.columns:
                lhv = pd.to_numeric(df[LHV], errors="coerce").to_numpy()
            else:
                lhv = np.full(len(df), np.nan)
            down = np.zeros(len(df), dtype=bool)
            down[0] = True  # cannot be checked on the first bar of a window
            down[1:] = close[1:] < close[:-1]
            run = np.where(np.isnan(lhv), prun, lhv)
            situ = (run >= 4) & down
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.9

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are long bets on a down close breaking a run of "
                           "4 or more rising closes, as the plan's situation requires"
                           if n_active > 0 else "The record has no active bar, so the config never takes the plan's situation."),
            "reading": "The run length is read from up_run_len's last_history_value where recorded, else recomputed from closes; the breaking bar must close below the previous close.",
        }

    # ---------- 2. criterion ----------
    # normal drift per coin: non-overlapping 18-bar returns over all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).to_numpy()
            for p in range(0, len(c) - H, H):
                if c[p] > 0 and np.isfinite(c[p]) and np.isfinite(c[p + H]):
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    moves, runs, days = [], [], []
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).to_numpy()
            fc = df["forecast"].astype(float).fillna(0.0).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            lhv = (pd.to_numeric(df[LHV], errors="coerce").to_numpy()
                   if LHV in df.columns else np.full(len(df), np.nan))
            n = len(df)
            # bets: rise of the long forecast of at least the band from its lowest level since last bet
            low = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND:
                    bet[i] = True
                    low = f
                else:
                    low = min(low, f)
            seen_cells = set()
            for i in np.where(bet)[0]:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n or not (c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                if not np.isfinite(r):
                    continue
                moves.append(r - drift[coin])
                runs.append(lhv[i])
                days.append(ts.iloc[i].strftime("%Y-%m-%d"))

    moves = np.array(moves, dtype=float)
    runs = np.array(runs, dtype=float)
    n_cases = int(len(moves))
    n_days = int(len(set(days)))
    counts = {"distinct case-days": n_days, "cases": n_cases}

    mean = float(np.mean(moves)) if n_cases > 0 else None
    t = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(moves - mean).groupby(pd.Series(days)).sum().to_numpy()
        G = len(dev)
        var = (G / (G - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
        if var > 0:
            t = float(mean / np.sqrt(var))

    corr = None
    ok = np.isfinite(runs) & np.isfinite(moves)
    if ok.sum() > 2 and np.std(runs[ok]) > 0 and np.std(moves[ok]) > 0:
        corr = float(np.corrcoef(runs[ok], moves[ok])[0, 1])
    sup_pass = None if corr is None else bool(corr > 0)

    main = {
        "name": "mean unusual 18-bar move of long cases",
        "value": mean,
        "statistic": {"name": "t with cases pooled by day", "value": t} if t is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 and correlation > 0; reject: mean < 0 with t <= -2",
    }
    supporting = {"name": "correlation of up_run_len with unusual move", "value": corr, "passed": sup_pass}
    reading = ("Cases are the first long bet (forecast rise >= 2 from its low since the last bet) in each 18-bar grid cell "
               "of a window, cases without 18 bars left in the window are dropped, the normal drift is the coin's mean "
               "non-overlapping 18-bar return over all its windows, and the day-pooled t uses summed daily deviations "
               "with a G/(G-1) correction.")

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case-days, below the plan's minimum of {MIN_DAYS}."
    elif t is None or mean is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean unusual move above 0 with t >= 2 and a positive run-length correlation: the confirm rule."
    elif mean < 0 and t <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2: the reject rule."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the correlation is 0 or below (or not computable): the inconclusive rule."
    else:
        status = "inconclusive"
        decided = "t between -2 and 2: the inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
