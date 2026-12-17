import numpy as np
import pandas as pd


def measure(bars):
    H = 48
    MIN_CASES = 100

    def to_num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0

    # ---------- 2. Data for the criterion ----------
    coin_holding = {}
    case_rows = []

    for coin, wins in bars.items():
        all_grid_rets = []
        coin_cases = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = to_num(df["close"]).to_numpy(dtype=float)
            vol = to_num(df["volume"]).to_numpy(dtype=float)
            fc = to_num(df["forecast"]).to_numpy(dtype=float)
            n = len(df)

            # Situation, part 1: the 24-bar return.
            rise_calc = np.full(n, np.nan)
            if n > 24:
                rise_calc[24:] = close[24:] / close[:-24] - 1.0
            col_rise = "debug_info.components.rise.last_history_value"
            if col_rise in df.columns:
                rec = to_num(df[col_rise]).to_numpy(dtype=float)
                rise = np.where(np.isfinite(rec), rec, rise_calc)
            else:
                rise = rise_calc

            # Situation, part 2: the share of the last 24 volumes carried by the 2 largest.
            share = np.full(n, np.nan)
            if n >= 24:
                win = np.lib.stride_tricks.sliding_window_view(vol, 24)
                tot = win.sum(axis=1)
                top2 = np.partition(win, 22, axis=1)[:, 22:].sum(axis=1)
                with np.errstate(divide="ignore", invalid="ignore"):
                    sh = np.where(tot > 0, top2 / tot, np.nan)
                share[23:] = sh

            active = np.isfinite(fc) & (fc != 0)
            computable = np.isfinite(rise) & np.isfinite(share)
            in_sit = (rise > 0) & (share < 0.5)
            n_active_uncomputable += int(np.sum(active & ~computable))
            act_c = active & computable
            n_active += int(np.sum(act_c))
            n_agree += int(np.sum(act_c & in_sit & (fc > 0)))

            # The non-overlapping 48-bar grid of the window.
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, n - H, H):
                c0 = close[i]
                c1 = close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((r, float(fc[i]), ts.iloc[i].floor("D")))

        coin_holding[coin] = float(np.mean(all_grid_rets)) if all_grid_rets else np.nan
        for r, f, d in coin_cases:
            if np.isfinite(coin_holding[coin]):
                case_rows.append((coin, r - coin_holding[coin], f, d))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else bool(agreement >= 0.9)

    threshold_txt = ("confirm: mean excess > 0 with t >= 2 and slope > 0; "
                     "reject: mean excess < 0 with t <= -2; minimum 100 grid cases over all coins")
    reading = ("The situation is rebuilt per window from row positions (24-bar return from the recorded rise value, "
               "else from closes; top-2 share of the last 24 volumes), active bars where it cannot be computed "
               "(first 23 bars of a window) are left out of the agreement; the coin's holding mean is the mean "
               "48-bar return on the same non-overlapping grid of all its windows; the day-clustered t uses the "
               "summed deviations per UTC day of the case bar, with no small-sample correction; the slope is "
               "ordinary least squares of excess return on forecast.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean 48-bar excess return over holding on grid bars with forecast > 0",
                             "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars checked": n_active,
                       "active bars not computable": n_active_uncomputable},
            "decided_by": (f"Only {agreement:.1%} of the active bars are long bars of the plan's situation "
                           "(24-bar return > 0 and top-2 volume share < 0.5), below the 90% required."),
            "reading": reading,
        }

    n_cases = len(case_rows)
    ex = np.array([c[1] for c in case_rows], dtype=float)
    fcv = np.array([c[2] for c in case_rows], dtype=float)
    days = [c[3] for c in case_rows]
    n_days = len(set(days))

    mean_ex = float(np.mean(ex)) if n_cases > 0 else None
    t_val = None
    if n_cases > 1:
        dev = ex - mean_ex
        s = pd.Series(dev).groupby(pd.Index(days)).sum().to_numpy()
        var = float(np.sum(s ** 2)) / (n_cases ** 2)
        if var > 0:
            t_val = float(mean_ex / np.sqrt(var))

    slope = None
    if n_cases > 2 and np.nanstd(fcv) > 0:
        slope = float(np.polyfit(fcv, ex, 1)[0])
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"grid cases": n_cases, "days of the cases": n_days}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases over all coins, fewer than the plan's minimum of 100."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed (zero spread), so neither rule is met."
    elif mean_ex > 0 and t_val >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean excess return is above 0 with t >= 2 and the slope on the forecast is above 0."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean excess return is below 0 with t <= -2."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the slope of the excess return on the forecast is at or below 0."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": "mean 48-bar excess return over holding on grid bars with forecast > 0",
                         "value": mean_ex,
                         "statistic": None if t_val is None else {"name": "t, cases of one day summed",
                                                                  "value": t_val},
                         "threshold": threshold_txt},
        "supporting_check": {"name": "slope of excess return on forecast > 0",
                             "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
