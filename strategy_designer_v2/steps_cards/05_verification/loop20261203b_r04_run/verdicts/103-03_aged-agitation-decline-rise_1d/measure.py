import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "agit_age"

    def _comp_raw(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    try:
                        out[i] = float(c.get("last_history_value"))
                    except Exception:
                        pass
        return out

    n_active = 0
    n_agree = 0
    cases = []
    book_rows = []
    for coin, wins in bars.items():
        # the coin's mean 5-bar return, over all its windows (non-overlapping grid)
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            alloc = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            day = ts.dt.floor("D").to_numpy()
            reg = ((df["regime_trend"].astype(str) == "falling") &
                   (df["regime_agitation"].astype(str) == "agitated")).to_numpy()
            raw = _comp_raw(df)
            n = len(df)
            for i in range(0, n - H, H):
                r = close[i + H] / close[i] - 1
                if np.isfinite(r):
                    grid_rets.append(r)
            # situation check: falling agitated, age > 0, expected side long
            active = np.isfinite(fc) & (fc != 0)
            sit = reg & np.isfinite(raw) & (raw > 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((active & sit).sum())
            # regime periods (contiguous runs inside a window)
            pid = np.full(n, -1)
            k = -1
            for i in range(n):
                if reg[i]:
                    if i == 0 or not reg[i - 1]:
                        k += 1
                    pid[i] = k
            prepared.append((w, close, fc, day, reg, pid, n))
            # book on regime days, before costs
            for i in range(n - 1):
                if reg[i]:
                    r1 = close[i + 1] / close[i] - 1
                    if np.isfinite(r1) and np.isfinite(alloc[i]):
                        book_rows.append((day[i], alloc[i] * r1, r1))
        mu = float(np.mean(grid_rets)) if grid_rets else np.nan
        for (w, close, fc, day, reg, pid, n) in prepared:
            for i in range(0, n - H, H):
                if reg[i] and np.isfinite(fc[i]) and fc[i] > 0:
                    r = close[i + H] / close[i] - 1
                    if np.isfinite(r) and np.isfinite(mu):
                        cases.append((fc[i], r - mu, day[i], "%s|%s|%d" % (coin, w, pid[i])))

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed_sit = bool(n_active > 0 and agreement >= 0.9)
    reading = ("Situation = bars with regime_trend 'falling' and regime_agitation 'agitated' and a raw agit_age above 0, "
               "side long; the slope is pooled OLS of the excess 5-bar return on the forecast with its t from a "
               "day-clustered standard error (scores summed per day, G/(G-1) correction); the coin's mean 5-bar return "
               "uses all bars of its non-overlapping grids; a falling agitated period is a contiguous run of regime bars "
               "within one coin's window; the supporting check uses position x next-close return on regime days.")
    mm_name = "slope of excess 5-bar return on forecast"
    mm_thr = "confirm: slope > 0 with t >= 2 (and supporting check passes); reject: slope < 0 with t <= -2"

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": mm_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars of the falling agitated regime with a positive swing-above-median age.",
            "reading": reading,
        }

    # supporting check
    sc_val = None
    sc_pass = None
    if book_rows:
        b = pd.DataFrame(book_rows, columns=["day", "book", "hold"]).groupby("day")[["book", "hold"]].mean()
        if len(b) > 1:
            sb = b["book"].std(ddof=1)
            sh = b["hold"].std(ddof=1)
            if sb > 0 and sh > 0:
                shb = b["book"].mean() / sb * np.sqrt(365)
                shh = b["hold"].mean() / sh * np.sqrt(365)
                sc_val = float(shb - shh)
                sc_pass = bool(sc_val > 0)
            else:
                sc_pass = False
    if sc_pass is None:
        sc_pass = False

    n_cases = len(cases)
    n_periods = len(set(c[3] for c in cases))
    counts = {"non-overlapping cases": int(n_cases), "separate falling agitated periods": int(n_periods)}

    slope = None
    tval = None
    if n_cases >= 3:
        x = np.array([c[0] for c in cases], dtype=float)
        y = np.array([c[1] for c in cases], dtype=float)
        days = np.array([c[2] for c in cases])
        xm = x - x.mean()
        sxx = float(np.sum(xm ** 2))
        if sxx > 0:
            slope = float(np.sum(xm * (y - y.mean())) / sxx)
            a = y.mean() - slope * x.mean()
            e = y - a - slope * x
            sc = pd.Series(xm * e).groupby(days).sum().to_numpy()
            G = len(sc)
            if G > 1:
                var = float(np.sum(sc ** 2)) / sxx ** 2 * G / (G - 1)
                if var > 0:
                    tval = float(slope / np.sqrt(var))

    main = {"name": mm_name, "value": slope,
            "statistic": ({"name": "day-clustered OLS slope t", "value": tval} if tval is not None else None),
            "threshold": mm_thr}
    sup = {"name": "regime-day Sharpe of book minus holding, before costs", "value": sc_val, "passed": sc_pass}
    sit = {"agreement": float(agreement), "passed": True}

    if n_cases < 30 or n_periods < 10:
        status = "not observable"
        decided = ("Fewer than 30 non-overlapping cases." if n_cases < 30
                   else "Cases fall in fewer than 10 separate falling agitated periods.")
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        if sc_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: older agitated stretches are followed by smaller excess rises."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
