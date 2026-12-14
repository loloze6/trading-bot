import json
import numpy as np
import pandas as pd


def measure(bars):
    def _comp_value(row_val, comp_id, key):
        if row_val is None:
            return np.nan
        if isinstance(row_val, float) and np.isnan(row_val):
            return np.nan
        d = row_val
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(comp_id)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get(key)
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_high_close(df):
        flat = "debug_info.components.high_close.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy()
        if "debug_info.components" in df.columns:
            return np.array([_comp_value(v, "high_close", "last_history_value")
                             for v in df["debug_info.components"].tolist()], dtype=float)
        return np.full(len(df), np.nan)

    # ---------- pass 1: coin drifts ----------
    coin_mu = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            r = c[1:] / c[:-1] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mu[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---------- pass 2: situation check and cases ----------
    n_active = 0
    n_agree = 0
    cases = []  # (day, gain, |forecast|)
    for coin, wins in bars.items():
        mu = coin_mu.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            h = pd.to_numeric(df["high"], errors="coerce").to_numpy(dtype=float)
            l = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").to_numpy()

            # wide: today's relative range above its 30-day mean (computed inside the window)
            rr = pd.Series((h - l) / c)
            m30 = rr.rolling(30, min_periods=30).mean().to_numpy()
            wide_px = np.where(np.isfinite(m30), rr.to_numpy() > m30, np.nan)
            regime_col = df["regime"].astype(str).to_numpy() if "regime" in df.columns else np.array([""] * len(df))
            wide_det = (regime_col == "mean_reversion")
            wide = np.where(np.isfinite(wide_px), wide_px == 1.0, wide_det)

            # high close: raw component value > 0, else from prices
            raw = _raw_high_close(df)
            px_hc = (c - (h + l) / 2.0) > 0
            high_close = np.where(np.isfinite(raw), raw > 0, px_hc)

            situation = wide & high_close
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (f < 0)).sum())

            # cases: forecast <= -2, 1-bar return inside the window
            for i in range(len(df) - 1):
                if np.isfinite(f[i]) and f[i] <= -2:
                    if not (np.isfinite(c[i]) and np.isfinite(c[i + 1]) and c[i] != 0 and np.isfinite(mu)):
                        continue
                    r = c[i + 1] / c[i] - 1.0
                    gain = -(r - mu)
                    cases.append((days[i], gain, abs(f[i])))

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading_base = ("Wide is the day's relative range (high-low)/close above its 30-bar mean including the day, computed "
                    "inside each window (the detector's 'mean_reversion' regime is used on the first 29 bars where it "
                    "cannot be computed), the high close is the high_close raw value > 0 (prices when missing); cases are "
                    "bars with forecast <= -2 with a next close in the same window, the supporting split puts |forecast| "
                    "above the median in the upper half and the rest in the lower, and fewer than 100 case days is "
                    "'not observable'.")

    mm_name = "mean short 1-bar gain against the coin's drift on forecast <= -2"
    thr = "confirm: mean > 0 with by-day t >= 2 and check passes; reject: mean < 0 with by-day t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on the short side": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are wide days closing above mid-range "
                           "with a short forecast, so the config does not do what the plan's Fidelity says."),
            "reading": reading_base,
        }

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "gain", "absf"])
        mean_gain = float(cdf["gain"].mean())
        daily = cdf.groupby("day")["gain"].sum()
        n_days = int(len(daily))
        if n_days > 1 and daily.std(ddof=1) > 0:
            t = float(daily.mean() / (daily.std(ddof=1) / np.sqrt(n_days)))
        else:
            t = None
        med = float(cdf["absf"].median())
        up = cdf.loc[cdf["absf"] > med, "gain"]
        lo = cdf.loc[cdf["absf"] <= med, "gain"]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())
            sc_pass = bool(diff > 0)
        else:
            diff = None
            sc_pass = False
    else:
        mean_gain, t, n_days, diff, sc_pass = None, None, 0, None, None

    counts = {"case days": int(n_days), "cases": int(n_cases)}
    main = {"name": mm_name, "value": mean_gain,
            "statistic": ({"name": "by-day t of the mean", "value": t} if t is not None else None),
            "threshold": thr}
    sup = {"name": "mean short gain, upper minus lower half of |forecast|", "value": diff, "passed": sc_pass}

    if n_days < 100:
        status = "not observable"
        decided = f"Only {n_days} case days across coins and windows, below the plan's minimum of 100."
    elif mean_gain is not None and t is not None and mean_gain > 0 and t >= 2 and sc_pass:
        status = "confirmed"
        decided = "The mean short gain against drift is above 0 with a by-day t >= 2 and the supporting check passes."
    elif mean_gain is not None and t is not None and mean_gain < 0 and t <= -2:
        status = "rejected"
        decided = "The mean short gain against drift is below 0 with a by-day t <= -2."
    elif mean_gain is not None and t is not None and mean_gain > 0 and t >= 2:
        status = "inconclusive"
        decided = "The by-day t confirms but the supporting check fails, which the plan rules inconclusive."
    else:
        status = "inconclusive"
        decided = "The by-day t lies between -2 and 2, which the plan rules inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
