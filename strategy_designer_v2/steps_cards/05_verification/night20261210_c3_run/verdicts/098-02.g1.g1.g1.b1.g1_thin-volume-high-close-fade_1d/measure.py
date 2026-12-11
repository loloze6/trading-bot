import json
import ast
import numpy as np
import pandas as pd


def _parse_cell(x):
    if isinstance(x, dict):
        return x
    if isinstance(x, str):
        s = x.strip()
        if not s:
            return None
        try:
            return json.loads(s)
        except Exception:
            try:
                return ast.literal_eval(s)
            except Exception:
                return None
    return None


def _component_raw(df, cid):
    col = "debug_info.components.%s.last_history_value" % cid
    if col in df.columns:
        return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        vals = df["debug_info.components"].tolist()
        for i, cell in enumerate(vals):
            d = _parse_cell(cell)
            if isinstance(d, dict):
                c = d.get(cid)
                if isinstance(c, dict):
                    v = c.get("last_history_value")
                    try:
                        out[i] = float(v)
                    except Exception:
                        pass
    return out


def _bets_short(fc):
    """Bars where the short forecast rises in size by >= 2 points from its lowest size since the last bet."""
    n = len(fc)
    bet = np.zeros(n, dtype=bool)
    ref = 0.0
    prev_short = False
    for i in range(n):
        f = fc[i]
        if not np.isfinite(f) or f >= 0:
            ref = 0.0
            prev_short = False
            continue
        m = -f
        if not prev_short:
            ref = 0.0
        if m - ref >= 2.0 - 1e-12:
            bet[i] = True
            ref = m
        else:
            ref = min(ref, m)
        prev_short = True
    return bet


def measure(bars):
    H = 2
    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            hi = df["high"].to_numpy(dtype=float)
            lo = df["low"].to_numpy(dtype=float)
            cl = df["close"].to_numpy(dtype=float)
            vol = df["volume"].to_numpy(dtype=float)
            rng = hi - lo
            with np.errstate(divide="ignore", invalid="ignore"):
                loc = np.where(rng > 0, (cl - lo) / rng, np.nan)
            # volume below the mean of the 20 prior bars: recorded raw (centred) value, else recomputed in-window
            raw = _component_raw(df, "thin")
            prior_mean = pd.Series(vol).shift(1).rolling(20, min_periods=20).mean().to_numpy()
            with np.errstate(divide="ignore", invalid="ignore"):
                vr_re = vol / prior_mean
            thin = np.where(np.isfinite(raw), raw < 0,
                            np.where(np.isfinite(vr_re), vr_re < 1.0, False))
            high_close = np.where(np.isfinite(loc), loc > 0.5, False)
            active = np.isfinite(fc) & (fc != 0)
            sit = high_close & thin & (fc < 0)
            n_active += int(active.sum())
            n_agree += int((active & sit).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    mm_name = "mean signed excess 2-bar fall after short bets (minus coin's mean 2-bar return)"
    mm_thr = "confirm: mean > 0 with day-clustered t >= 2 and check passes; reject: mean < 0 with t <= -2"
    sc_name = "mean signed excess fall, lighter-volume half (|forecast| above median) minus heavier half"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": mm_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": ("fewer than 90% of non-zero forecast bars are short bars with close location above 0.5 "
                           "and volume below its prior 20-bar mean" if n_active > 0
                           else "the forecast is never non-zero, so no bar matches the plan's short situation"),
            "reading": "none",
        }

    # ---------- criterion ----------
    rows = []
    for coin in sorted(bars.keys()):
        grid_rets = []
        coin_cases = []
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w].reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            cl = df["close"].to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for p in range(0, n - H, H):
                if np.isfinite(cl[p]) and np.isfinite(cl[p + H]) and cl[p] > 0:
                    grid_rets.append(cl[p + H] / cl[p] - 1.0)
            bet = _bets_short(fc)
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(cl[t]) and np.isfinite(cl[t + H]) and cl[t] > 0):
                    continue
                r = cl[t + H] / cl[t] - 1.0
                coin_cases.append((r, abs(fc[t]), ts.iloc[t].strftime("%Y-%m-%d")))
        if not coin_cases or not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for r, af, day in coin_cases:
            rows.append({"x": -(r - drift), "absf": af, "day": day, "coin": coin})

    n_cases = len(rows)
    cases = pd.DataFrame(rows) if n_cases else pd.DataFrame(columns=["x", "absf", "day", "coin"])
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct case days": n_days, "cases": n_cases}

    mean = float(cases["x"].mean()) if n_cases else None
    tstat = None
    if n_cases and n_days >= 2:
        dev = cases["x"] - mean
        S = dev.groupby(cases["day"]).sum().to_numpy()
        G = len(S)
        var = (S ** 2).sum() / (n_cases ** 2) * (G / (G - 1.0))
        if var > 0:
            tstat = float(mean / np.sqrt(var))

    sc_val, sc_pass = None, None
    if n_cases >= 2:
        med = float(cases["absf"].median())
        light = cases.loc[cases["absf"] > med, "x"]
        heavy = cases.loc[cases["absf"] <= med, "x"]
        counts["lighter-half cases"] = int(len(light))
        counts["heavier-half cases"] = int(len(heavy))
        if len(light) > 0 and len(heavy) > 0:
            sc_val = float(light.mean() - heavy.mean())
            sc_pass = bool(sc_val > 0)
        else:
            sc_pass = False

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 distinct case days across all coins and windows (%d)." % n_days
    elif mean is not None and tstat is not None and mean > 0 and tstat >= 2 and sc_pass:
        status = "confirmed"
        decided = "Main mean above 0 with t >= 2 and the lighter-volume half falls more than the heavier half."
    elif mean is not None and tstat is not None and mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "Main mean below 0 with t <= -2: the coin rises more than its usual drift after thin-volume strong closes."
    else:
        status = "inconclusive"
        if tstat is not None and tstat >= 2 and mean > 0:
            decided = "t >= 2 but the lighter-volume half does not fall more than the heavier half."
        else:
            decided = "t between -2 and 2 (or undefined): neither confirm nor reject rule met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {"name": mm_name, "value": mean,
                         "statistic": ({"name": "t of the mean, cases of one day taken together", "value": tstat}
                                       if tstat is not None else None),
                         "threshold": mm_thr},
        "supporting_check": {"name": sc_name, "value": sc_val, "passed": sc_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("A grid cell with several bets is read at its first bet bar (return from that bar's close, dropped "
                    "if t+2 leaves the window), the coin's mean 2-bar return is over non-overlapping grid returns of all "
                    "its windows, and the lighter half is cases with |forecast| strictly above the median, the heavier "
                    "half the rest."),
    }
