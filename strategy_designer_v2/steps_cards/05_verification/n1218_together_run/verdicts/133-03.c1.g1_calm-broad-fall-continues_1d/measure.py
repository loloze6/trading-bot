import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "broad_fall"

    def _parse_comp(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str) and v.strip():
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _lhv(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_comp(v)
                if isinstance(d, dict) and isinstance(d.get(COMP), dict):
                    x = d[COMP].get("last_history_value")
                    try:
                        out[i] = float(x)
                    except Exception:
                        pass
        return out

    def _other_share(df):
        ks = sorted({int(c.split("_")[-1]) for c in df.columns if c.startswith("other_close_")})
        down = np.zeros(len(df))
        valid = np.zeros(len(df))
        for k in ks:
            oc = pd.to_numeric(df["other_close_%d" % k], errors="coerce")
            r = (oc / oc.shift(3) - 1.0).to_numpy(dtype=float)
            ok = np.isfinite(r)
            valid += ok
            down += ok & (r < 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            share = np.where(valid > 0, down / np.where(valid > 0, valid, 1), np.nan)
        return share

    # ---------- per-coin preparation ----------
    prepared = []  # (coin, window, df, close, fc, own3, share, lhv)
    coin_r5 = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            own3 = np.full(n, np.nan)
            if n > 3:
                own3[3:] = close[3:] / close[:-3] - 1.0
            share_px = _other_share(df)
            lhv = _lhv(df)
            share = np.where(np.isfinite(lhv), lhv + 0.5, share_px)
            prepared.append((coin, w, df, close, fc, own3, share, lhv))
            for p in range(0, n - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    allr.append(r)
        coin_r5[coin] = float(np.mean(allr)) if allr else np.nan

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, w, df, close, fc, own3, share, lhv in prepared:
        act = np.isfinite(fc) & (fc != 0)
        determinable = np.isfinite(own3) & np.isfinite(share)
        use = act & determinable
        sit = (own3 < 0) & (share > 0.5)
        n_active += int(use.sum())
        n_agree += int((use & sit & (fc < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("The coin's 3-day return is rebuilt from closes and the other coins' fall share is the recorded "
               "broad_fall last_history_value + 0.5 (else rebuilt from other_close_k as the share of available "
               "others with a 3-day return below 0), active bars whose 3-day returns cannot be computed inside the "
               "window are left out of the agreement; the excess return in the slope is unflipped (r5 minus the "
               "coin's mean 5-day grid return over all windows), the t clusters cases by UTC day with a G/(G-1) "
               "correction, and the plan's 'fewer than 30 cases over 20 days' is treated as the minimum count "
               "(not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of active bars are short bars where the coin's 3-day return is below 0 "
                           "and more than half of the other coins fell over 3 days."),
            "reading": reading,
        }

    # ---------- cases ----------
    vals, excess, shares, days = [], [], [], []
    for coin, w, df, close, fc, own3, share, lhv in prepared:
        n = len(df)
        mu = coin_r5.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
        for p in range(0, n - H, H):
            if not (np.isfinite(fc[p]) and fc[p] < 0):
                continue
            r = close[p + H] / close[p] - 1.0
            if not np.isfinite(r):
                continue
            ex = r - mu
            vals.append(-ex)
            excess.append(ex)
            s = lhv[p] if np.isfinite(lhv[p]) else (share[p] - 0.5 if np.isfinite(share[p]) else np.nan)
            shares.append(s)
            days.append(ts.iloc[p])

    N = len(vals)
    n_days = len(set(days))
    counts = {"cases": int(N), "distinct days": int(n_days)}

    mean_v = float(np.mean(vals)) if N > 0 else None
    tval = None
    if N > 1:
        v = np.asarray(vals)
        dev = pd.Series(v - v.mean()).groupby(pd.Series(days)).sum().to_numpy()
        G = len(dev)
        if G > 1:
            se = np.sqrt(G / (G - 1.0) * np.sum(dev ** 2)) / N
            if se > 0:
                tval = float(v.mean() / se)

    slope = None
    sx = np.asarray(shares, dtype=float)
    sy = np.asarray(excess, dtype=float)
    m = np.isfinite(sx) & np.isfinite(sy)
    if m.sum() >= 2 and np.var(sx[m]) > 0:
        slope = float(np.polyfit(sx[m], sy[m], 1)[0])
    slope_pass = None if slope is None else bool(slope < 0)

    main = {
        "name": "mean short-signed excess 5-day return over the coin's mean 5-day return",
        "value": mean_v,
        "statistic": {"name": "t of the mean, cases summed per day", "value": tval} if tval is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 and slope < 0; reject: mean < 0 with t <= -2",
    }
    supp = {"name": "slope of excess 5-day return on other coins' fall share", "value": slope, "passed": slope_pass}

    if N < 30 or n_days < 20:
        status = "not observable"
        decided = "Minimum count not reached: fewer than 30 cases or fewer than 20 distinct days (%d cases, %d days)." % (N, n_days)
    elif tval is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_v > 0 and tval >= 2 and slope_pass is True:
        status = "confirmed"
        decided = "Confirm: the main measure is above 0 with t >= 2 and the slope is below 0."
    elif mean_v < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject: the main measure is below 0 with t <= -2 (rebounds beyond the coin's drift)."
    elif tval >= 2:
        status = "inconclusive"
        decided = "Inconclusive: t >= 2 but the slope is at or above 0 (or could not be computed)."
    else:
        status = "inconclusive"
        decided = "Inconclusive: t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
