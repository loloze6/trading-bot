import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    LC_RAW = "debug_info.components.low_close.last_history_value"

    def prep(df):
        df = df.sort_values("timestamp").reset_index(drop=True).copy()
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        return df

    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = prep(df)
            close = df["close"].astype(float)
            high = df["high"].astype(float)
            low = df["low"].astype(float)
            f = df["forecast"].astype(float).fillna(0.0)
            regime = df["regime"].astype(str) if "regime" in df.columns else pd.Series([""] * len(df))

            ret1 = close / close.shift(1) - 1.0
            rng = high - low
            loc_px = (high - close) / rng.where(rng != 0)
            if LC_RAW in df.columns:
                loc = df[LC_RAW].astype(float).where(df[LC_RAW].notna(), loc_px)
            else:
                loc = loc_px
            trend60 = 100.0 * (close / close.shift(60) - 1.0)

            down = ret1 < 0
            lowhalf = loc >= 0.5
            falling = trend60 < -10
            # where price history inside the window is too short, use the detector's recorded decision
            down = down.where(ret1.notna(), regime == "mean_reversion")
            lowhalf = lowhalf.where(loc.notna(), regime == "mean_reversion")
            falling = falling.where(trend60.notna(), regime != "chop")

            situ = down & lowhalf & falling
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (f < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean 3-bar short-direction unusual move (return minus coin's normal 3-day drift)"
    thr = "mean > 0 with t >= 2 confirms (with supporting check); t <= -2 rejects"
    reading = ("Cases are the strategy's short bets (forecast rising on the short side by at least 2 points from its "
               "lowest level since the last bet), the first bet in each non-overlapping 3-bar grid cell of a window, "
               "measured from that bet's close; the t clusters cases by calendar day; the falling profile is recomputed "
               "as the 60-bar close change in percent below -10 (and down day / location from prices), falling back to "
               "the recorded regime where the window's own history is too short; the plan's 30 case-day minimum, "
               "if missed, gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "independent case-days": 0},
            "decided_by": ("Fewer than 90% of the active (non-zero forecast) bars are short bets on down days closing "
                           "in the lower half of the range in a falling market, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------------- normal 3-day drift per coin ----------------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = prep(df)
            c = df["close"].astype(float).values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------------- cases ----------------
    cases = []  # (day, unusual_short, low_close_raw)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = prep(df)
            c = df["close"].astype(float).values
            f = df["forecast"].astype(float).fillna(0.0).values
            lc = df[LC_RAW].astype(float).values if LC_RAW in df.columns else np.full(len(df), np.nan)
            hi = df["high"].astype(float).values
            lo = df["low"].astype(float).values
            ts = df["timestamp"]
            ref = 0.0
            prev_short = False
            taken_cells = set()
            n = len(df)
            for i in range(n):
                if f[i] < 0:
                    m = -f[i]
                    if not prev_short:
                        ref = 0.0
                    bet = (m - ref) >= BAND
                    if bet:
                        ref = m
                    else:
                        ref = min(ref, m)
                    prev_short = True
                else:
                    bet = False
                    ref = 0.0
                    prev_short = False
                if not bet:
                    continue
                cell = i // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if i + H >= n or not (np.isfinite(c[i]) and np.isfinite(c[i + H])) or c[i] == 0:
                    continue
                r = c[i + H] / c[i] - 1.0
                u = -(r - drift[coin])
                raw = lc[i]
                if not np.isfinite(raw):
                    rg = hi[i] - lo[i]
                    raw = (hi[i] - c[i]) / rg if rg != 0 else np.nan
                cases.append((ts.iloc[i].strftime("%Y-%m-%d"), u, raw))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)

    mean_u = None
    t = None
    if n_cases > 0:
        u_arr = np.array([u for _, u, _ in cases], dtype=float)
        mean_u = float(u_arr.mean())
        if n_days >= 2:
            dfc = pd.DataFrame({"d": [d for d, _, _ in cases], "u": u_arr})
            g = dfc.groupby("d")["u"]
            S = g.sum().values
            nd = g.count().values
            dev = S - nd * mean_u
            var = (n_days / (n_days - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t = float(mean_u / se) if se > 0 else None

    deep = [u for _, u, raw in cases if np.isfinite(raw) and raw >= 0.75]
    shallow = [u for _, u, raw in cases if np.isfinite(raw) and raw < 0.75]
    if deep and shallow:
        diff = float(np.mean(deep) - np.mean(shallow))
        sup_pass = diff > 0
    else:
        diff = None
        sup_pass = None

    counts = {
        "independent case-days": n_days,
        "cases": n_cases,
        "deep cases": len(deep),
        "shallow cases": len(shallow),
        "active bars": n_active,
    }

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent case-days, below the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t >= 2 and sup_pass is True:
        status = "confirmed"
        decided = ("The mean short-direction unusual move is above 0 with t >= 2 and deep cases beat shallow ones "
                   "(confirm rule).")
    elif t <= -2:
        status = "rejected"
        decided = "The mean short-direction unusual move has t <= -2: the coin rebounds after these days (reject rule)."
    elif mean_u > 0 and t >= 2:
        status = "inconclusive"
        decided = "The main measure meets the confirm rule but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": {"name": "t of the mean, cases pooled by day", "value": t} if t is not None else None,
            "threshold": thr,
        },
        "supporting_check": {
            "name": "deep (low_close >= 0.75) minus shallow mean unusual move",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
