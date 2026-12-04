import numpy as np
import pandas as pd
from scipy import stats


def _to_utc(ts):
    s = pd.Series(ts)
    if pd.api.types.is_numeric_dtype(s):
        v = s.astype(float)
        mx = np.nanmax(np.abs(v.values)) if len(v) else 0
        if mx > 1e17:
            unit = "ns"
        elif mx > 1e14:
            unit = "us"
        elif mx > 1e11:
            unit = "ms"
        else:
            unit = "s"
        return pd.to_datetime(v, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def measure(bars):
    H = 5
    PERIOD = 30
    POS_MIN = 0.8  # 2*pos - 1 >= 0.6  <=>  pos >= 0.8

    # ---------- 1. situation check ----------
    n_active = 0
    n_active_checkable = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            high = pd.to_numeric(d["high"], errors="coerce")
            low = pd.to_numeric(d["low"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            hh = high.rolling(PERIOD, min_periods=PERIOD).max()
            ll = low.rolling(PERIOD, min_periods=PERIOD).min()
            rng = hh - ll
            pos = (close - ll) / rng.where(rng > 0)
            active = fc != 0
            n_active += int(active.sum())
            checkable = active & pos.notna()
            n_active_checkable += int(checkable.sum())
            situ = (pos >= POS_MIN - 1e-9) & (fc > 0)
            n_agree += int((checkable & situ).sum())

    agreement = (n_agree / n_active_checkable) if n_active_checkable > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Situation recomputed from prices as the close's position in the 30-bar high-low range "
               "(current bar included) at or above 0.8 (2*pos-1 >= 0.6) with forecast > 0, on active bars "
               "where 30 bars of the window exist; cases are the window's 5-bar grid bars (positions 0,5,10,...) "
               "with forecast > 0 and a full 5-bar forward return inside the window, the baseline is the coin's "
               "mean 5-bar return on that grid over all its windows, the t is the mean over a day-clustered "
               "standard error (deviations summed per UTC day, G/(G-1) correction), and the plan's "
               "'fewer than 30 cases on at least 20 days' is read as minimum counts of 30 cases and 20 distinct days.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars checkable": n_active_checkable},
            "decided_by": ("Fewer than 90 % of the forecast's active bars are long bars whose close is in the top "
                           "fifth of its 30-day high-low range, the situation the plan's Fidelity names."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = _to_utc(d["timestamp"]).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if fc[i] > 0:
                    coin_cases.append((fc[i], r, pd.Timestamp(ts[i]).tz_localize(None).normalize()
                                       if pd.Timestamp(ts[i]).tzinfo is None
                                       else pd.Timestamp(ts[i]).tz_convert("UTC").normalize()))
        if not coin_rets:
            continue
        base = float(np.mean(coin_rets))
        for f, r, day in coin_cases:
            rows.append((coin, f, r - base, day))

    n_cases = len(rows)
    days = pd.Series([r[3] for r in rows]) if rows else pd.Series([], dtype=object)
    n_days = int(days.nunique()) if rows else 0
    counts = {"non-overlapping cases": n_cases, "distinct days": n_days}

    mean_ex = None
    t_val = None
    corr = None
    if n_cases > 0:
        ex = np.array([r[2] for r in rows], dtype=float)
        fcs = np.array([r[1] for r in rows], dtype=float)
        mean_ex = float(ex.mean())
        dev = pd.Series(ex - mean_ex).groupby(days.values).sum().values
        G = len(dev)
        if G > 1:
            se = np.sqrt(G / (G - 1) * np.sum(dev ** 2)) / n_cases
            t_val = float(mean_ex / se) if se > 0 else None
        if n_cases >= 2 and np.std(fcs) > 0 and np.std(ex) > 0:
            corr = float(stats.pearsonr(fcs, ex)[0])

    corr_pass = None if corr is None else bool(corr > 0)

    main = {
        "name": "mean 5-bar excess return over the coin's holding baseline, forecast > 0 grid bars",
        "value": mean_ex,
        "statistic": None if t_val is None else {"name": "t of the mean, cases grouped per day", "value": t_val},
        "threshold": "confirm: mean > 0 with t >= 2 (and correlation > 0); reject: mean < 0 with t <= -2",
    }
    supporting = {"name": "Pearson correlation forecast vs 5-bar excess return",
                  "value": corr, "passed": corr_pass}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided_by = (f"The plan's minimum of 30 non-overlapping cases on at least 20 distinct days is not reached "
                      f"({n_cases} cases on {n_days} days).")
    elif t_val is None:
        status = "inconclusive"
        decided_by = "The t of the mean excess return could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_val >= 2:
        if corr_pass:
            status = "confirmed"
            decided_by = "The mean excess return is positive with t >= 2 and the forecast-excess correlation is above 0."
        else:
            status = "inconclusive"
            decided_by = "A confirming t (>= 2) with a forecast-excess correlation at or below 0 is inconclusive by the plan."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided_by = "The mean excess return is negative with t <= -2: near-top coins do worse than holding over the next 5 days."
    else:
        status = "inconclusive"
        decided_by = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
