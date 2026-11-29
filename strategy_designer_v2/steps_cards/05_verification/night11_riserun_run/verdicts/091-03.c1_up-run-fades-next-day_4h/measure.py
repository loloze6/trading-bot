import numpy as np
import pandas as pd
from scipy import stats


def _to_dt(s):
    if pd.api.types.is_numeric_dtype(s):
        v = float(np.nanmedian(s.values.astype(float)))
        unit = "s" if v < 1e11 else ("ms" if v < 1e14 else ("us" if v < 1e17 else "ns"))
        return pd.to_datetime(s, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def _run_from_close(close):
    up = (close.diff() > 0).values
    n = np.zeros(len(close), dtype=float)
    c = 0
    for i, u in enumerate(up):
        c = c + 1 if u else 0
        n[i] = min(c, 30)
    return n


def measure(bars):
    H = 6
    BAND = 2.0
    RUN_COL = "debug_info.components.up_run.last_history_value"

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    per_coin = {}
    for coin in sorted(bars):
        for w in sorted(bars[coin], key=lambda x: int(str(x).lstrip("w")) if str(x).lstrip("w").isdigit() else str(x)):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            fc = df["forecast"].astype(float).fillna(0.0).values
            run_calc = _run_from_close(close)
            if RUN_COL in df.columns:
                rec = pd.to_numeric(df[RUN_COL], errors="coerce").values
                run = np.where(np.isnan(rec), run_calc, rec)
            else:
                rec = np.full(len(df), np.nan)
                run = run_calc
            evo = (close / close.shift(360) - 1.0) * 100.0
            evo = evo.values
            regime = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            falling = np.where(np.isnan(evo), regime == "mean_reversion", evo < -10.0)
            situ = (run >= 2) & falling
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())
            per_coin.setdefault(coin, []).append((w, df, close.values, fc, rec))

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "fewer than 90% of the bars with a non-zero forecast are short bars with a run of at least 2 "
                          "up closes in a falling market (360-bar price evolution below -10), as the Fidelity's situation requires"
                          if n_active > 0 else "the record has no bar with a non-zero forecast",
            "reading": "falling market recomputed as the 360-bar price change in percent below -10 (the config's veto), "
                       "falling back on the recorded regime where 360 bars of history are not in the window; run length from "
                       "up_run last_history_value, recomputed from closes where not recorded.",
        }

    # ---------- cases ----------
    vals, days, runs = [], [], []
    for coin, lst in per_coin.items():
        grid_rets = []
        for (w, df, close, fc, rec) in lst:
            for i in range(0, len(close) - H, H):
                grid_rets.append(close[i + H] / close[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for (w, df, close, fc, rec) in lst:
            ts = _to_dt(df["timestamp"])
            L = len(close)
            ref = 0.0
            bet = np.zeros(L, dtype=bool)
            for i in range(L):
                f = fc[i]
                if not (f < 0):
                    ref = 0.0
                    continue
                m = -f
                if m - ref >= BAND - 1e-12:
                    bet[i] = True
                    ref = m
                else:
                    ref = min(ref, m)
            for start in range(0, L, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= L:
                    continue
                r = close[t + H] / close[t] - 1.0
                vals.append(-(r - drift))
                days.append(ts.iloc[t].strftime("%Y-%m-%d"))
                runs.append(rec[t])

    vals = np.array(vals, dtype=float)
    runs = np.array(runs, dtype=float)
    days = np.array(days)
    N = len(vals)
    D = int(len(np.unique(days))) if N else 0

    mean = float(np.mean(vals)) if N else None
    tmain = None
    if N >= 2 and D >= 2:
        dev = pd.Series(vals - mean).groupby(days).sum().values
        se = np.sqrt(np.sum(dev ** 2) * D / (D - 1)) / N
        tmain = float(mean / se) if se > 0 else None

    g3 = vals[runs >= 3]
    g2 = vals[runs == 2]
    n3, n2 = int(len(g3)), int(len(g2))
    diff = float(np.mean(g3) - np.mean(g2)) if n3 and n2 else None
    welch = None
    if n3 >= 2 and n2 >= 2:
        tt = stats.ttest_ind(g3, g2, equal_var=False)
        welch = float(tt.statistic) if np.isfinite(tt.statistic) else None
    check_pass = (diff > 0) if diff is not None else None

    counts = {"cases": int(N), "distinct days": D,
              "cases with run of 3 or more": n3, "cases with run of exactly 2": n2}

    if N < 100:
        status, why = "not observable", "fewer than 100 cases"
    elif D < 60:
        status, why = "not observable", "the cases fall on fewer than 60 distinct days"
    elif n3 < 30 or n2 < 30:
        status, why = "not observable", "fewer than 30 cases in a run-length group"
    elif tmain is not None and tmain <= -2:
        status, why = "rejected", "the main measure's t is -2 or less (the price rises after the runs beyond its drift)"
    elif welch is not None and welch <= -2:
        status, why = "rejected", "the difference, runs of 3 or more minus 2-bar runs, has a Welch t of -2 or less"
    elif mean is not None and mean > 0 and tmain is not None and tmain >= 2 and check_pass:
        status, why = "confirmed", "the mean unusual short move is above 0 with t >= 2 and the longer-run minus 2-bar difference is above 0"
    else:
        status, why = "inconclusive", "neither the confirm rule nor a reject rule is met"

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": "mean unusual 6-bar move in the short direction over the short-bet cases",
                         "value": mean,
                         "statistic": ({"name": "t of the mean, cases of one day taken together", "value": tmain}
                                       if tmain is not None else None),
                         "threshold": "mean above 0 with t >= 2 confirms (with the check); t <= -2 rejects"},
        "supporting_check": {"name": "mean unusual short move, runs >= 3 minus runs == 2 (Welch t %s)"
                                     % ("n/a" if welch is None else "%.3f" % welch),
                             "value": diff, "passed": check_pass},
        "counts": counts,
        "decided_by": why,
        "reading": "a case is the first short bet (rise of |forecast| by >= 2 from its low since the last bet) in each 6-bar grid "
                   "cell of a window, its run group read from up_run last_history_value at the case bar, the drift is the coin's "
                   "mean non-overlapping 6-bar return over all its windows, and the day-clustered t uses the D/(D-1) correction; "
                   "the falling market is the 360-bar price change in percent below -10, falling back on the recorded regime "
                   "where 360 bars are not in the window.",
    }
