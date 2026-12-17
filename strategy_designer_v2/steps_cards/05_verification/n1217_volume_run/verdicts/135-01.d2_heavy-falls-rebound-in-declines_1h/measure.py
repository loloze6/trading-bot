import numpy as np
import pandas as pd


def measure(bars):
    H = 48
    RAW = "debug_info.components.heavy_fall.last_history_value"

    def _ts(df):
        return pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

    # ---------- 1. Situation check: a 24-bar fall, bought long ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            # fallback: the 24-bar return from prices, inside the window
            ret24 = close / close.shift(24) - 1.0
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # the component's sign is the 24-bar return's sign (volume ratio > 0)
            fall = np.where(raw.notna(), raw < 0, ret24 < 0)
            fall = pd.Series(fall, index=df.index).astype(bool)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & fall & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "slope of next 48-bar excess return on forecast (grid, regime, forecast>0)"
    main_thr = "slope t >= 2 with supporting check passing and >= 100 cases confirms; slope t <= -2 rejects"
    sup_name = "forecast-weighted mean of next 48-bar excess return"
    reading = ("Situation bars are those where the component's raw value (else the 24-bar close return) is below 0, "
               "with a positive forecast as the long side; the regime is regime_trend == 'falling' and "
               "regime_agitation == 'agitated' on the grid bar; holding is the coin's mean next-48-bar return over "
               "all its windows' grid bars; both t's use day-clustered errors (per-UTC-day sums of the cases' "
               "deviations, with a G/(G-1) correction); fewer than 100 cases is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a nonzero forecast are long bars after a 24-bar fall, "
                           "below the 90 % the plan's situation (a 24-hour fall, bought long) requires."),
            "reading": reading,
        }

    # ---------- 2. Grid cases ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = _ts(df)
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if tr[p] == "falling" and ag[p] == "agitated" and np.isfinite(fc[p]) and fc[p] > 0:
                    t = ts.iloc[p]
                    day = t.strftime("%Y-%m-%d") if pd.notna(t) else f"{coin}-{w}-{p}"
                    coin_rows.append((coin, day, float(fc[p]), r))
        if not coin_grid_rets:
            continue
        hold = float(np.mean(coin_grid_rets))
        for coin_, day, f, r in coin_rows:
            rows.append((coin_, day, f, r - hold))

    n_cases = len(rows)
    counts = {"grid cases with a positive forecast inside the regime": int(n_cases)}

    if n_cases > 0:
        cd = pd.DataFrame(rows, columns=["coin", "day", "f", "e"])
        n_days = int(cd["day"].nunique())
    else:
        cd = None
        n_days = 0
    counts["days the cases fall on"] = n_days

    slope = t_slope = wmean = t_w = None
    if n_cases >= 3 and n_days >= 2:
        x = cd["f"].values
        y = cd["e"].values
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        G = n_days
        if sxx > 0:
            slope = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - slope * x.mean()
            u = y - a - slope * x
            S = pd.Series(xc * u).groupby(cd["day"].values).sum().values
            var = float(np.sum(S ** 2)) / sxx ** 2 * G / (G - 1)
            t_slope = float(slope / np.sqrt(var)) if var > 0 else None
        sw = float(np.sum(x))
        if sw > 0:
            wmean = float(np.sum(x * y) / sw)
            D = pd.Series(x * (y - wmean)).groupby(cd["day"].values).sum().values
            var_w = float(np.sum(D ** 2)) / sw ** 2 * G / (G - 1)
            t_w = float(wmean / np.sqrt(var_w)) if var_w > 0 else None

    sup_passed = None
    if wmean is not None and t_w is not None:
        sup_passed = bool(wmean > 0 and t_w >= 2)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t, day-clustered", "value": t_slope} if t_slope is not None else None),
            "threshold": main_thr}
    sup = {"name": sup_name, "value": wmean, "passed": sup_passed}
    if t_w is not None:
        sup["t"] = t_w

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} grid cases with a positive forecast inside the regime, under the plan's minimum of 100."
    elif (t_slope is not None and t_slope <= -2) or (t_w is not None and t_w <= -2):
        status = "rejected"
        decided = "Reject rule: the slope t or the weighted mean excess return t is -2 or less (the falls keep falling)."
    elif t_slope is not None and t_slope >= 2 and sup_passed:
        status = "confirmed"
        decided = ("Confirm rule: slope t >= 2 and the weighted mean excess return is above 0 with t >= 2, "
                   "over at least 100 cases.")
    else:
        status = "inconclusive"
        decided = ("Inconclusive rule: the slope and weighted-mean t's meet neither the confirm nor the reject rule "
                   "(between -2 and 2, or one passing without the other).")

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
