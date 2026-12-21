import numpy as np
import pandas as pd


def _to_utc(ts):
    s = pd.Series(ts)
    if pd.api.types.is_numeric_dtype(s):
        v = s.astype(float)
        med = np.nanmedian(v.values) if len(v) else 0.0
        if med > 1e17:
            unit = "ns"
        elif med > 1e14:
            unit = "us"
        elif med > 1e11:
            unit = "ms"
        else:
            unit = "s"
        return pd.to_datetime(v, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def measure(bars):
    H = 3
    BAND = 2.0
    LHV = "debug_info.components.heavy_volume.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_undetermined = 0

    # ---------- 2. cases ----------
    case_rows = []  # (coin, timestamp, forecast, ret)
    coin_drift = {}

    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            high = pd.to_numeric(df["high"], errors="coerce").astype(float)
            vol = pd.to_numeric(df["volume"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float).values
            n = len(df)

            # situation: close above the highest high of the 6 prior bars,
            # and volume above the mean volume of the 30 prior bars
            prior_high = high.shift(1).rolling(6, min_periods=6).max().values
            prior_vol = vol.shift(1).rolling(30, min_periods=30).mean().values
            brk = close > prior_high
            brk_known = ~np.isnan(prior_high) & ~np.isnan(close)
            vr_recomp = vol.values / prior_vol - 1.0
            if LHV in df.columns:
                lhv = pd.to_numeric(df[LHV], errors="coerce").astype(float).values
            else:
                lhv = np.full(n, np.nan)
            vr_val = np.where(~np.isnan(lhv), lhv, vr_recomp)
            vr_known = ~np.isnan(vr_val)
            heavy = vr_val > 0.0
            known = brk_known & vr_known
            situation = brk & heavy & known

            active = fc != 0
            n_active += int(active.sum())
            n_active_undetermined += int((active & ~known).sum())
            n_agree += int((active & known & situation & (fc > 0)).sum())

            # non-overlapping 3-bar returns for the coin's normal drift
            for i in range(0, n - H, H):
                if close[i] > 0 and not np.isnan(close[i]) and not np.isnan(close[i + H]):
                    grid_rets.append(close[i + H] / close[i] - 1.0)

            # bets: rise of the forecast on the long side of at least 2 points
            # from its lowest level on that side since the last bet
            ts = _to_utc(df["timestamp"]).values
            low = 0.0
            prev_pos = False
            seen_cells = set()
            for i in range(n):
                f = fc[i]
                if f > 0:
                    if not prev_pos:
                        low = 0.0
                    if f - low >= BAND:
                        cell = i // H
                        if cell not in seen_cells:
                            seen_cells.add(cell)
                            if i + H < n and close[i] > 0 and not np.isnan(close[i]) \
                                    and not np.isnan(close[i + H]):
                                coin_cases.append((ts[i], f, close[i + H] / close[i] - 1.0))
                        low = f
                    else:
                        low = min(low, f)
                    prev_pos = True
                else:
                    low = 0.0
                    prev_pos = False
        drift = float(np.mean(grid_rets)) if grid_rets else np.nan
        coin_drift[coin] = drift
        for (t, f, r) in coin_cases:
            if not np.isnan(drift):
                case_rows.append((coin, t, f, r - drift))

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    reading = ("Situation computed per window as close > max of the 6 prior highs and volume > mean of the 30 prior "
               "volumes (recorded heavy_volume raw value > 0 used where present), long side, active bars without "
               "enough history counted as not agreeing; a case is the first bet (rise of >= 2 forecast points from "
               "its lowest long level since the last bet) in each 3-bar grid cell from each window's first row, "
               "with a full 3-bar return inside the window; the coin's mean 3-bar return is taken on the same "
               "non-overlapping grid over all its windows; t clusters deviations by UTC day of the signal bar; "
               "halves are split by forecast rank (lower floor(n/2) cases vs the rest, ties by time order).")

    main_threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean excess 3-bar return per case", "value": None,
                             "statistic": None, "threshold": main_threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active),
                       "active bars without enough history": int(n_active_undetermined)},
            "decided_by": ("Only {:.1%} of the bars with a non-zero forecast are long on a bar closing above the "
                           "prior 6-bar high with volume above its prior 30-bar mean, below the 90 % the plan's "
                           "situation requires.").format(agreement),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["coin", "ts", "forecast", "excess"])
    n_cases = int(len(cases))

    mean_ex = None
    t_stat = None
    n_days = 0
    if n_cases > 0:
        x = cases["excess"].values.astype(float)
        mean_ex = float(np.mean(x))
        days = pd.to_datetime(cases["ts"], utc=True).dt.floor("D")
        dev = pd.Series(x - mean_ex).groupby(days.values).sum()
        n_days = int(len(dev))
        if n_days > 1:
            var = (n_days / (n_days - 1.0)) * float(np.sum(dev.values ** 2)) / (n_cases ** 2)
            se = np.sqrt(var)
            t_stat = float(mean_ex / se) if se > 0 else None

    # halves by forecast
    n_lower = n_cases // 2
    n_upper = n_cases - n_lower
    diff = None
    if n_cases >= 2:
        order = np.argsort(cases["forecast"].values, kind="mergesort")
        srt = cases.iloc[order]
        lower = srt.iloc[:n_lower]["excess"].values
        upper = srt.iloc[n_lower:]["excess"].values
        if len(lower) > 0 and len(upper) > 0:
            diff = float(np.mean(upper) - np.mean(lower))
    support_passed = (diff is not None and diff > 0)

    counts = {"cases": n_cases, "upper half cases": int(n_upper), "lower half cases": int(n_lower),
              "days": int(n_days)}

    main = {"name": "mean excess 3-bar return per case", "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": main_threshold}
    support = {"name": "upper-half minus lower-half mean excess return (median forecast split)",
               "value": diff, "passed": bool(support_passed) if diff is not None else None}

    if n_cases < 100 or n_upper < 30 or n_lower < 30:
        if n_cases < 100:
            why = "Fewer than 100 cases ({}), the plan's minimum.".format(n_cases)
        else:
            why = "Fewer than 30 cases in a half (upper {}, lower {}), the plan's minimum.".format(n_upper, n_lower)
        status = "not observable"
        decided = why
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither confirm nor reject is met."
    elif mean_ex > 0 and t_stat >= 2 and support_passed:
        status = "confirmed"
        decided = ("The mean excess 3-bar return is positive with t >= 2 and the heavier half's mean excess "
                   "return is above the lighter half's.")
    elif mean_ex < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean excess 3-bar return is negative with t <= -2."
    elif t_stat >= 2 and not support_passed:
        status = "inconclusive"
        decided = "t >= 2 but the heavier half does not beat the lighter half."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess 3-bar return is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
