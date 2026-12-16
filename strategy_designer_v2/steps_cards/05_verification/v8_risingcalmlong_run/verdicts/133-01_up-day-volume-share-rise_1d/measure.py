import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.up_vol_share.last_history_value"
    PERIOD = 20

    # ---------- 1. Situation check: raw up-day volume share (centred) > 0, long side ----------
    def recompute_raw(df):
        # Up-day volume share over the last 20 bars minus 0.5, from the window's own prices only.
        close = df["close"].astype(float).values
        vol = df["volume"].astype(float).values
        n = len(df)
        out = np.full(n, np.nan)
        up = np.zeros(n, dtype=bool)
        up[1:] = close[1:] > close[:-1]
        for i in range(PERIOD, n):
            v = vol[i - PERIOD + 1:i + 1]
            u = up[i - PERIOD + 1:i + 1]
            tot = v.sum()
            if tot > 0:
                out[i] = v[u].sum() / tot - 0.5
        return out

    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(df), np.nan)
            if np.isnan(raw).any():
                rec = recompute_raw(df)
                raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & np.isfinite(raw) & (raw > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of 5-bar excess return on forecast (rising calm, non-overlapping grid)"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2"
    reading = ("Up days are closes above the previous close when the raw share must be recomputed; "
               "a grid bar counts toward the minimums only if its 5-bar forward return lies inside its window; "
               "the coin's mean 5-bar return is taken over all grid bars of all its windows; the slope's t is the ordinary OLS t.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are long bars where the up-day volume "
                           "share exceeds half, as the Fidelity's situation requires."
                           if n_active > 0 else "The record has no bar with a nonzero forecast."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    coin_rets = {}
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                all_rets.append(r)
                if trend[i] == "rising" and agit[i] == "calm" and np.isfinite(fc[i]):
                    rows.append((coin, r, fc[i]))
        coin_rets[coin] = all_rets

    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_rets.items()}
    x = np.array([f for c, r, f in rows], dtype=float)
    y = np.array([r - coin_mean[c] for c, r, f in rows], dtype=float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]

    n_regime = int(len(x))
    n_pos = int((x > 0).sum())
    counts = {"grid bars in the regime": n_regime,
              "grid bars in the regime with forecast above 0": n_pos}

    slope, t = None, None
    if n_regime >= 3 and np.var(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold}

    if n_regime < 100:
        status = "not observable"
        decided = f"Fewer than 100 grid bars in the rising calm regime ({n_regime})."
    elif n_pos < 30:
        status = "not observable"
        decided = f"Fewer than 30 regime grid bars have a forecast above 0 ({n_pos})."
    elif slope is None or t is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, neither a confirm nor a reject."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
