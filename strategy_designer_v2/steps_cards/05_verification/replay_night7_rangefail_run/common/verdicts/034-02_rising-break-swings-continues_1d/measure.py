import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    COMP = "brk_dist"
    RAW_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_cell(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v) if v is not None else np.nan
        except Exception:
            return np.nan

    def _raw_series(df):
        if RAW_COL in df.columns:
            return pd.to_numeric(df[RAW_COL], errors="coerce")
        if "debug_info.components" in df.columns:
            return df["debug_info.components"].apply(_raw_from_cell).astype(float)
        return pd.Series(np.nan, index=df.index)

    def _bets(fc):
        # A bet: a rise of the forecast on its side of at least the band,
        # from its lowest level on that side since the last bet (from 0 after flat / side change).
        out = np.zeros(len(fc), dtype=bool)
        side = 0
        low = 0.0
        for i, f in enumerate(fc):
            s = 1 if f > 0 else (-1 if f < 0 else 0)
            if s == 0:
                side, low = 0, 0.0
                continue
            if s != side:
                side, low = s, 0.0
            mag = abs(f)
            if mag - low >= BAND:
                out[i] = True
                low = mag
            else:
                low = min(low, mag)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_series(df)
            prior_high = close.shift(1).rolling(20, min_periods=20).max()
            price_sit = close > prior_high
            price_known = prior_high.notna() & close.notna()
            sit = pd.Series(False, index=df.index)
            has_raw = raw.notna()
            sit[has_raw] = raw[has_raw] > 0
            use_price = (~has_raw) & price_known
            sit[use_price] = price_sit[use_price]
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "forecast-weighted mean excess 5-bar return of the cases"
    threshold = "confirm: mean > 0 with t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("fewer than 90% of the bars with a non-zero forecast are long bars with the close above "
                           "the highest close of the prior 20 bars (or no active bar at all)"),
            "reading": "situation read from the recorded raw brk_dist value (> 0), recomputed from closes where it is not recorded",
        }

    # ---------- 2. criterion ----------
    # coin mean 5-bar return over all windows (non-overlapping grid per window)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            for t in range(0, len(c) - H, H):
                if np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0:
                    rets.append(c[t + H] / c[t] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, forecast, excess)
    for coin, wins in bars.items():
        if not np.isfinite(coin_mean.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            bets = _bets(fc)
            n = len(df)
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bets[i]]
                if not idx:
                    continue
                i = idx[0]
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                cases.append((ts.iloc[i].normalize(), float(fc[i]), r - coin_mean[coin]))

    n_cases = len(cases)
    n_days = len(set(d for d, _, _ in cases))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    reading = ("cases are the forecast's bets (rise of at least 2 points on its side from its lowest level since the last "
               "bet), the first bet in each non-overlapping 5-bar cell of each window, with no extra regime filter; "
               "weights are the forecast at the bet bar and the day-clustered t sums the weighted deviations per day.")

    if n_cases < 30 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "the plan's minimum of 30 cases on at least 30 distinct days is not reached",
            "reading": reading,
        }

    days = np.array([d for d, _, _ in cases])
    wts = np.array([f for _, f, _ in cases], dtype=float)
    xs = np.array([x for _, _, x in cases], dtype=float)
    sw = wts.sum()
    m = float((wts * xs).sum() / sw)
    e = wts * (xs - m)
    g = pd.Series(e).groupby(pd.Series(days)).sum().to_numpy()
    D = len(g)
    var = (g ** 2).sum() / (sw ** 2) * (D / (D - 1.0)) if D > 1 else np.nan
    se = np.sqrt(var) if np.isfinite(var) else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else float("nan")

    rho = stats.spearmanr(wts, xs).correlation if n_cases > 2 else np.nan
    rho = float(rho) if rho is not None and np.isfinite(rho) else None
    sup_pass = (rho is not None and rho > 0)

    if np.isfinite(t) and m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "the forecast-weighted mean excess 5-bar return is above 0 with t >= 2 and the Spearman correlation is above 0"
    elif np.isfinite(t) and m > 0 and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the Spearman correlation between forecast and excess return is at or below 0"
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "the forecast-weighted mean excess 5-bar return is below 0 with t <= -2"
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2"

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of the weighted mean, cases of one day taken together",
                                       "value": t if np.isfinite(t) else None},
                         "threshold": threshold},
        "supporting_check": {"name": "Spearman correlation forecast vs excess 5-bar return",
                             "value": rho, "passed": bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
