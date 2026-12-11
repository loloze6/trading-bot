import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_DAYS = 30
    EPS = 1e-9

    def _parse(entry):
        if isinstance(entry, dict):
            return entry
        if isinstance(entry, str):
            try:
                v = json.loads(entry)
                return v if isinstance(v, dict) else None
            except Exception:
                return None
        return None

    def get_comp(df, cid, key):
        col = f"debug_info.components.{cid}.{key}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        out = pd.Series(np.nan, index=range(len(df)), dtype=float)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, e in enumerate(vals):
                d = _parse(e)
                if not d:
                    continue
                c = d.get(cid)
                if isinstance(c, dict) and key in c:
                    try:
                        out.iloc[i] = float(c[key])
                    except Exception:
                        pass
        return out

    def recompute_stretch(close):
        sma = close.rolling(20, min_periods=20).mean()
        sd = close.pct_change().rolling(20, min_periods=20).std()
        return (close / sma - 1.0) / sd.replace(0, np.nan)

    def recompute_volratio(volume):
        base = volume.shift(1).rolling(30, min_periods=30).mean()
        return volume / base.replace(0, np.nan)

    n_active = 0
    n_agree = 0
    cases = []          # (day, excess placeholder later, forecast, coin, ret)
    coin_rets = {}      # coin -> list of non-overlapping 3-bar returns

    for coin in sorted(bars.keys()):
        coin_rets.setdefault(coin, [])
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            volume = pd.to_numeric(df["volume"], errors="coerce").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).reset_index(drop=True)
            n = len(df)

            # --- situation check ---
            st = get_comp(df, "stretch", "last_history_value")
            vr = get_comp(df, "volume", "last_history_value")
            st = st.where(st.notna(), recompute_stretch(close))
            vr = vr.where(vr.notna(), recompute_volratio(volume))
            active = fc != 0
            situ = (st >= 2.0 - EPS) & (vr >= 1.0 - EPS) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

            # --- coin's non-overlapping 3-bar returns (drift) ---
            fwd = close.shift(-H) / close - 1.0
            for p in range(0, n - H, H):
                r = fwd.iloc[p]
                if np.isfinite(r):
                    coin_rets[coin].append(float(r))

            # --- signals: long bets (rise >= band from lowest level since last bet) ---
            ref = 0.0
            sig = np.zeros(n, dtype=bool)
            for i in range(n):
                f = float(fc.iloc[i])
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND - EPS:
                    sig[i] = True
                    ref = f
                else:
                    ref = min(ref, f)

            # once per 3-bar grid cell
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if sig[i]]
                if not idx:
                    continue
                i = idx[0]
                if i + H >= n:
                    continue
                r = fwd.iloc[i]
                if not np.isfinite(r):
                    continue
                day = df["timestamp"].iloc[i].strftime("%Y-%m-%d")
                cases.append((day, coin, float(r), float(fc.iloc[i])))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)
    sit = {"agreement": agreement, "passed": bool(passed)}

    main_name = "mean excess 3-bar return of signals over the coin's mean 3-bar return"
    thr = "confirm t >= 2 with positive forecast slope; reject t <= -2; else inconclusive; < 30 signal days not observable"
    reading = ("Cases are long bets (forecast rise >= 2 from its lowest positive level since the last bet, reset at flat), "
               "the first per 3-bar grid cell of each window with a full 3-bar return inside it; the coin's mean 3-bar "
               "return is on the non-overlapping grid of all its windows; the t is the day-clustered t "
               "(deviations summed per UTC day, G/(G-1) correction); the 30-case minimum is counted as distinct signal days; "
               "missing raw components are recomputed as (close/SMA20-1)/std of 20 daily returns and volume/mean of prior 30.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": len(cases), "signal days": len(set(c[0] for c in cases))},
            "decided_by": (f"Only {agreement:.3f} of active bars have stretch >= 2, volume ratio >= 1 and a long forecast, "
                           "below the 90 % the plan's situation requires."),
            "reading": reading,
        }

    drift = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_rets.items()}
    rows = [(d, r - drift[c], f) for (d, c, r, f) in cases if np.isfinite(drift.get(c, np.nan))]
    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)
    counts = {"cases": n_cases, "signal days": n_days}

    mean_ex = float(np.mean([r[1] for r in rows])) if n_cases else None
    t = None
    if n_cases >= 2 and n_days >= 2:
        x = np.array([r[1] for r in rows])
        m = x.mean()
        dev = pd.Series(x - m).groupby([r[0] for r in rows]).sum().values
        G = len(dev)
        var = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
        if var > 0:
            t = float(m / np.sqrt(var))

    slope = None
    if n_cases >= 2:
        fx = np.array([r[2] for r in rows])
        y = np.array([r[1] for r in rows])
        if np.ptp(fx) > 0:
            slope = float(stats.linregress(fx, y).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    main = {"name": main_name, "value": mean_ex,
            "statistic": ({"name": "day-clustered t of the mean", "value": t} if t is not None else None),
            "threshold": thr}
    supp = {"name": "slope of excess return on signal-bar forecast", "value": slope, "passed": slope_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} signal days, fewer than the plan's minimum of 30 cases (signal days)."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither confirm nor reject is met."
    elif t >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean excess return has t >= 2 and the forecast slope is positive (confirm rule)."
    elif t <= -2:
        status = "rejected"
        decided = "The mean excess return has t <= -2 (reject rule)."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the forecast slope is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
