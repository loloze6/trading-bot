import json
import numpy as np
import pandas as pd


COMP_ID = "down_vol_shift"
HORIZON = 2
MIN_CASES = 30
T_THRESH = 2.0


def _get_comp_value(df, comp_id, key):
    """Return a float Series of debug_info.components.<comp_id>.<key>, NaN where missing."""
    flat = f"debug_info.components.{comp_id}.{key}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    out = pd.Series(np.nan, index=df.index, dtype=float)
    if "debug_info.components" not in df.columns:
        return out
    vals = []
    for v in df["debug_info.components"].values:
        x = np.nan
        try:
            d = v
            if isinstance(d, str):
                d = json.loads(d)
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, str):
                    c = json.loads(c)
                if isinstance(c, dict) and key in c and c[key] is not None:
                    x = float(c[key])
                elif f"{comp_id}.{key}" in d and d[f"{comp_id}.{key}"] is not None:
                    x = float(d[f"{comp_id}.{key}"])
        except Exception:
            x = np.nan
        vals.append(x)
    return pd.Series(vals, index=df.index, dtype=float)


def _recompute_shift(df, period=5, prior=20):
    """Fallback: down-close share of volume over the last `period` bars minus that share
    over the `prior` bars before them, from the window's own prices."""
    close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
    vol = pd.to_numeric(df["volume"], errors="coerce").reset_index(drop=True)
    down = (close < close.shift(1)).astype(float)
    down[close.shift(1).isna()] = np.nan
    dv = down * vol
    rec_dv = dv.rolling(period, min_periods=period).sum()
    rec_v = vol.rolling(period, min_periods=period).sum()
    pri_dv = dv.shift(period).rolling(prior, min_periods=prior).sum()
    pri_v = vol.shift(period).rolling(prior, min_periods=prior).sum()
    rec = rec_dv / rec_v.replace(0, np.nan)
    pri = pri_dv / pri_v.replace(0, np.nan)
    s = rec - pri
    s.index = df.index
    return s


def _clustered_t(gains, days):
    g = np.asarray(gains, dtype=float)
    n = len(g)
    if n < 2:
        return None, 0
    m = g.mean()
    dev = pd.Series(g - m).groupby(pd.Series(days)).sum()
    k = len(dev)
    if k < 2:
        return None, k
    ss = float((dev.values ** 2).sum()) * k / (k - 1)
    if ss <= 0:
        return None, k
    se = np.sqrt(ss) / n
    return float(m / se), k


def measure(bars):
    reading = ("The situation is the component's raw value (down-day volume share of the last 5 bars minus "
               "that of the 20 before) above 0 with a short forecast, recomputed from the window's prices only "
               "where the raw value is not recorded; the main measure is the plain mean of "
               "(-forecast/10) x -(2-bar return - coin's mean 2-bar grid return over all its windows) on grid bars "
               "with regime_trend 'rising', regime_agitation 'calm' and forecast < 0, its t taken with the "
               "deviations summed per UTC day of the bar's timestamp; fewer than 30 cases is 'not observable'.")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _get_comp_value(df, COMP_ID, "last_history_value")
            if raw.isna().any():
                rec = _recompute_shift(df)
                raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean position-weighted 2-bar excess gain of the short (grid bars, rising calm, forecast < 0)"
    thr = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 30 independent cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in the situation on the short side": n_agree},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars with the 5-day "
                           "down-day volume share above that of the 20 days before"
                           + (" (no active bars at all)." if n_active == 0 else ".")),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin drift: mean of non-overlapping 2-bar grid returns over all windows of the coin
    grid_rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) <= HORIZON:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            rt = d["regime_trend"].astype(str).str.lower().values if "regime_trend" in d.columns else None
            ra = d["regime_agitation"].astype(str).str.lower().values if "regime_agitation" in d.columns else None
            for i in range(0, len(d) - HORIZON, HORIZON):
                c0, c1 = close[i], close[i + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                in_reg = (rt is not None and ra is not None and rt[i] == "rising" and ra[i] == "calm")
                day = ts.iloc[i].strftime("%Y-%m-%d") if pd.notna(ts.iloc[i]) else f"{w}_{i}"
                grid_rows.append((coin, r, fc[i], in_reg, day))

    if grid_rows:
        g = pd.DataFrame(grid_rows, columns=["coin", "r", "fc", "in_reg", "day"])
        drift = g.groupby("coin")["r"].mean()
        g["drift"] = g["coin"].map(drift)
        sel = g[g["in_reg"] & g["fc"].notna() & (g["fc"] < 0)].copy()
    else:
        sel = pd.DataFrame(columns=["coin", "r", "fc", "in_reg", "day", "drift"])

    if len(sel) > 0:
        size = -sel["fc"].astype(float) / 10.0
        sel["gain"] = size * (-(sel["r"].astype(float) - sel["drift"].astype(float)))
        gains = sel["gain"].values
        days = sel["day"].values
        mean_gain = float(np.mean(gains))
        tval, n_days = _clustered_t(gains, days)
    else:
        mean_gain, tval, n_days = None, None, 0

    n_cases = int(len(sel))
    counts = {"independent cases (grid bars in the regime with a short forecast)": n_cases,
              "days the cases fall on": int(n_days)}
    stat = {"name": "t of the mean, cases of one day summed", "value": tval} if tval is not None else None
    main = {"name": main_name, "value": mean_gain, "statistic": stat, "threshold": thr}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} independent cases, fewer than the plan's minimum of 30."
    elif tval is None:
        status = "inconclusive"
        decided = "The t could not be computed (no dispersion across days), so neither the confirm nor the reject rule is met."
    elif mean_gain > 0 and tval >= T_THRESH:
        status = "confirmed"
        decided = "The mean position-weighted excess gain of the short is above 0 with t >= 2 over at least 30 independent cases."
    elif mean_gain < 0 and tval <= -T_THRESH:
        status = "rejected"
        decided = "The mean position-weighted excess gain is below 0 with t <= -2 over at least 30 independent cases."
    else:
        status = "inconclusive"
        decided = "With at least 30 cases, -2 < t < 2 (or the sign and t disagree), so neither the confirm nor the reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
