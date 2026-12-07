import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    BAND = 2.0
    THR = 2.0
    TOL = 1e-6

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def get_comp(df, cid, field):
        col = f"debug_info.components.{cid}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        out = pd.Series(np.nan, index=range(len(df)), dtype=float)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, v in enumerate(vals):
                d = _parse(v)
                if not d:
                    continue
                x = None
                c = d.get(cid)
                if isinstance(c, dict):
                    x = c.get(field)
                elif f"{cid}.{field}" in d:
                    x = d.get(f"{cid}.{field}")
                try:
                    out.iloc[i] = float(x) if x is not None else np.nan
                except Exception:
                    pass
        return out

    def vol_scaled(close, period, vol_period=30):
        r1 = close.pct_change()
        sd = r1.rolling(vol_period, min_periods=vol_period).std()
        ret = close / close.shift(period) - 1.0
        return ret / (sd * np.sqrt(period))

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    n_active_unevaluable = 0

    # ---------- cases ----------
    case_rows = []  # coin, ret, run20, day

    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df0 in wins.items():
            df = df0.reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

            run20_rec = get_comp(df, "run20_scaled", "last_history_value")
            run20_calc = vol_scaled(close, 20)
            run20 = run20_rec.where(run20_rec.notna(), run20_calc)
            push3 = vol_scaled(close, 3)

            sit = (push3 >= THR - TOL) & (run20 >= THR - TOL)
            evaluable = push3.notna() & run20.notna()
            active = fc != 0
            for i in np.where(active.values)[0]:
                if not evaluable.iloc[i]:
                    n_active_unevaluable += 1
                    continue
                n_active += 1
                if bool(sit.iloc[i]) and fc.iloc[i] > 0:
                    n_agree += 1

            # normal drift grid
            n = len(df)
            for p in range(0, n - H, H):
                c0, c1 = close.iloc[p], close.iloc[p + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)

            # bets (long side)
            floor = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc.iloc[i]
                if f <= 0:
                    floor = 0.0
                    continue
                if f - floor >= BAND - 1e-12:
                    bet[i] = True
                    floor = f
                else:
                    floor = min(floor, f)
            seen = set()
            for i in np.where(bet)[0]:
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= n:
                    continue
                c0, c1 = close.iloc[i], close.iloc[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                coin_cases.append((c1 / c0 - 1.0, run20_rec.iloc[i], day))
        drift = float(np.mean(grid_rets)) if grid_rets else np.nan
        for r, x, d in coin_cases:
            if np.isfinite(drift):
                case_rows.append({"coin": coin, "ex": r - drift, "run20": x, "day": d})

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)
    sc = {"agreement": agreement, "passed": passed}

    reading = ("Situation recomputed as push3>=2 and run20>=2 (30-day std of daily returns incl. the bar, ddof 1, "
               "times sqrt(period)), run20 taken from the recorded run20_scaled when present, active bars whose "
               "push3 cannot be computed inside the window (first ~33 rows) left out of the agreement "
               f"({n_active_unevaluable} such bars); cases are the first long bet per 10-bar grid cell with its 10-bar "
               "return inside the window, the minimum counts (30 cases, 20 days) give 'not observable' when missed, "
               "the day-clustered t uses a G/(G-1) correction, the slope and its t are ordinary least squares on "
               "cases with a recorded run20_scaled, and no regime filter is added to the cases.")

    main_name = "mean 10-day excess return of bets over coin's normal 10-day drift"
    main_thr = "confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2, or main confirms with slope t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.3f} of active bars have the forecast long on bars where both the 3-day "
                           "and 20-day swing-scaled rises are >= 2, below the 90 % required."),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["coin", "ex", "run20", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].dropna().nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = float(cases["ex"].mean()) if n_cases else None
    t_main = None
    if n_cases >= 2:
        dev = cases["ex"] - mean_ex
        dayk = cases["day"].astype(str)
        S = dev.groupby(dayk).sum()
        G = len(S)
        if G > 1:
            var = (S ** 2).sum() / (n_cases ** 2) * G / (G - 1)
            t_main = float(mean_ex / np.sqrt(var)) if var > 0 else None

    slope = None
    slope_t = None
    sub = cases.dropna(subset=["run20", "ex"]) if n_cases else cases
    if len(sub) >= 3 and sub["run20"].nunique() > 1:
        lr = stats.linregress(sub["run20"].astype(float), sub["ex"].astype(float))
        slope = float(lr.slope)
        slope_t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    slope_pass = None if slope is None else bool(slope > 0)

    mm = {"name": main_name, "value": mean_ex,
          "statistic": {"name": "t of mean, cases of one day taken together", "value": t_main} if t_main is not None else None,
          "threshold": main_thr}
    sup = {"name": "OLS slope of 10-day excess return on raw run20_scaled", "value": slope, "passed": slope_pass}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = f"The minimum of 30 cases on 20 distinct days is not reached ({n_cases} cases on {n_days} days)."
    else:
        main_conf = mean_ex is not None and t_main is not None and mean_ex > 0 and t_main >= 2
        if mean_ex is not None and t_main is not None and mean_ex < 0 and t_main <= -2:
            status = "rejected"
            decided = "Reject: the mean 10-day excess return is negative with t <= -2 (a giveback)."
        elif main_conf and slope_t is not None and slope_t <= -2:
            status = "rejected"
            decided = "Reject: the main measure confirms but the slope on the 20-day scaled rise has t <= -2."
        elif main_conf and slope_pass:
            status = "confirmed"
            decided = "Confirm: the mean 10-day excess return is positive with t >= 2 and the supporting slope is above 0."
        else:
            status = "inconclusive"
            if main_conf:
                decided = "Inconclusive: main t >= 2 but the slope is at or below 0 (or not measurable) with its t above -2."
            else:
                decided = "Inconclusive: the main t is between -2 and 2 (neither the confirm nor the reject rule holds)."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": mm,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
