import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "upvol"
    STD_WIN, STD_MINP = 60, 20
    BASE_PERIOD, PERIOD = 30, 5

    def _comp_values(df, key):
        col = f"debug_info.components.{COMP}.{key}"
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
                if isinstance(c, dict) and c.get(key) is not None:
                    try:
                        out[i] = float(c.get(key))
                    except Exception:
                        pass
        return out

    def _raw_from_prices(df):
        close = pd.to_numeric(df["close"], errors="coerce")
        vol = pd.to_numeric(df["volume"], errors="coerce")
        up = (close > close.shift(1)).astype(float)
        up[close.shift(1).isna()] = np.nan
        upvol = (vol * up).rolling(PERIOD, min_periods=PERIOD).sum()
        base = vol.rolling(BASE_PERIOD, min_periods=BASE_PERIOD).mean()
        r = upvol / base
        r[base == 0] = np.nan
        return r.to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            rec = _comp_values(df, "last_history_value")
            raw = np.where(np.isnan(rec), _raw_from_prices(df), rec)
            a = pd.Series(np.abs(raw))
            denom = a.shift(1).rolling(STD_WIN, min_periods=STD_MINP).mean().to_numpy()
            with np.errstate(divide="ignore", invalid="ignore"):
                s = np.where((denom > 0) & ~np.isnan(denom), raw * 10.0 / denom, np.nan)
            s = np.clip(s, -20, 20)
            situation = np.where(np.isnan(s), False, s > 10.0)
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    main_name = "t of slope of excess 5-bar return on forecast (in-regime grid)"
    thr = "t >= 2 confirms (with positive supporting difference); t <= -2 rejects"
    sup_name = "mean excess 5-bar return, forecast>0 minus forecast=0 (in-regime grid)"
    reading = ("Situation = standardised raw upvol (raw x10 / mean |raw| of past 60 in-window values, min 20) above 10, "
               "raw from last_history_value or recomputed from prices where missing; in regime = regime_trend 'rising' "
               "and regime_agitation 'calm'; the coin's mean 5-bar return is taken over all its windows' grid bars; "
               "a supporting check with an empty group counts as failed.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the up-day volume is above "
                           "its usual level with a long forecast: the config's forecast does not follow the plan's situation"
                           + ("" if n_active > 0 else " (no active bars)") + "."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    coin_rets = {}
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            n = len(df)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            for t in range(0, n, H):
                if t + H >= n:
                    break
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                r = close[t + H] / close[t] - 1.0
                coin_rets.setdefault(coin, []).append(r)
                rows.append((coin, r, fc[t], tr[t] == "rising" and ag[t] == "calm"))

    coin_mean = {c: float(np.mean(v)) for c, v in coin_rets.items()}
    sample = [(r - coin_mean[c], f) for c, r, f, inreg in rows if inreg and np.isfinite(f)]
    ex = np.array([x[0] for x in sample], dtype=float)
    f = np.array([x[1] for x in sample], dtype=float)
    n_total = int(len(ex))
    n_pos = int((f > 0).sum()) if n_total else 0
    n_zero = int((f == 0).sum()) if n_total else 0

    slope = None
    tval = None
    if n_total >= 3 and np.nanstd(f) > 0:
        res = stats.linregress(f, ex)
        slope = float(res.slope)
        tval = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    diff = None
    if n_pos > 0 and n_zero > 0:
        diff = float(ex[f > 0].mean() - ex[f == 0].mean())
    sup_pass = bool(diff is not None and diff > 0)

    counts = {"grid cases with forecast > 0": n_pos, "in-regime grid cases": n_total,
              "in-regime grid cases with forecast 0": n_zero}

    if n_pos < 30 or n_total < 100:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_pos} grid cases with forecast > 0 (need 30) and "
                   f"{n_total} in-regime grid cases (need 100).")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (forecast constant on the sample), so it is not 2 or more nor -2 or less."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting difference is positive."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: heavier up-day volume is followed by a weaker 5-day return."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting difference is not positive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": tval,
                         "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
