import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    FC = "forecast"
    POS = "postRebalance_current_allocation"
    FADE_RAW = "debug_info.components.fade.last_history_value"
    LOOK = 60  # 60 pairs (r[s-1], r[s])

    def _num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        return np.full(len(df), np.nan)

    # ---------- coin mean daily return over all its windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = _num(df, "close")
            r = c[1:] / c[:-1] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---------- situation check + collect cases ----------
    n_active = 0
    n_agree = 0
    n_ac_computed = 0
    rows = []  # (day, gain, signed_excess, abs_forecast)

    for coin, wins in bars.items():
        mu = coin_mean.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            n = len(df)
            close = _num(df, "close")
            fc = _num(df, FC)
            pos = _num(df, POS)
            fade_raw = _num(df, FADE_RAW)
            regime = df["regime"].astype(str).to_numpy() if "regime" in df.columns else np.array([""] * n)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").to_numpy()

            # past 1-day returns: r[i] = close[i]/close[i-1]-1
            r = np.full(n, np.nan)
            if n > 1:
                r[1:] = close[1:] / close[:-1] - 1.0
            # lag-one autocorrelation over last 60 pairs ending at bar t (past only, inside the window)
            ac = np.full(n, np.nan)
            for t in range(LOOK + 1, n):
                x = r[t - LOOK:t]        # r[s-1]
                y = r[t - LOOK + 1:t + 1]  # r[s]
                m = np.isfinite(x) & np.isfinite(y)
                if m.sum() < LOOK:
                    continue
                xs, ys = x[m], y[m]
                if np.std(xs) == 0 or np.std(ys) == 0:
                    continue
                ac[t] = float(np.corrcoef(xs, ys)[0, 1])

            # next-day return
            nxt = np.full(n, np.nan)
            if n > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0

            for t in range(n):
                f = fc[t]
                if np.isfinite(f) and f != 0:
                    n_active += 1
                    # day's move: the fade component's raw value (return / vol), else the price return
                    mv = fade_raw[t] if np.isfinite(fade_raw[t]) else r[t]
                    side_ok = np.isfinite(mv) and mv != 0 and np.sign(f) == -np.sign(mv)
                    if np.isfinite(ac[t]):
                        n_ac_computed += 1
                        sit_ok = ac[t] > 0
                    else:
                        sit_ok = True  # not computable inside the window: not counted against
                    if side_ok and sit_ok:
                        n_agree += 1

                # main-measure cases
                if regime[t] != "mean_reversion":
                    continue
                p = pos[t]
                if not (np.isfinite(p) and p != 0):
                    continue
                if not (np.isfinite(nxt[t]) and np.isfinite(mu)):
                    continue
                exc = nxt[t] - mu
                gain = p * exc
                signed = np.sign(f) * exc if (np.isfinite(f) and f != 0) else np.nan
                absf = abs(f) if (np.isfinite(f) and f != 0) else np.nan
                rows.append((days[t], gain, signed, absf))

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    reading_sit = ("The situation is the 60-pair lag-one autocorrelation of daily close returns recomputed "
                   "inside each window from the bar's past closes (bars without 61 past returns in the window "
                   "are judged on the side only), the side is opposite the sign of the fade component's raw value; ")
    reading_meas = ("in-regime means the record's `regime` column is mean_reversion, a case is such a bar with a "
                    "nonzero postRebalance_current_allocation and a next close in the window, the value is the mean "
                    "per case with t on per-day sums, and the thirds of |forecast| are the bottom and top n//3 "
                    "cases pooled over all coins ranked by |forecast|.")

    main_name = "position x (next-day return - coin mean daily return), in-regime bars with nonzero position"
    threshold = "confirm t >= 2 with supporting difference > 0; reject t <= -2; needs >= 300 cases over >= 100 days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars with autocorrelation computed": int(n_ac_computed)},
            "decided_by": (f"Only {agreement:.1%} of the active bars have a positive 60-day lag-one autocorrelation "
                           f"and a forecast opposite the day's move, below the 90% the plan's Fidelity requires."),
            "reading": reading_sit + reading_meas,
        }

    if rows:
        df_c = pd.DataFrame(rows, columns=["day", "gain", "signed", "absf"])
    else:
        df_c = pd.DataFrame(columns=["day", "gain", "signed", "absf"])
    n_cases = int(len(df_c))
    n_days = int(df_c["day"].nunique()) if n_cases else 0

    mean_gain = float(df_c["gain"].mean()) if n_cases else None
    t_val = None
    if n_days >= 2:
        per_day = df_c.groupby("day")["gain"].sum().to_numpy(dtype=float)
        sd = np.std(per_day, ddof=1)
        if sd > 0:
            t_val = float(np.mean(per_day) / (sd / np.sqrt(len(per_day))))

    # supporting check
    diff = None
    sc = df_c.dropna(subset=["signed", "absf"]) if n_cases else df_c
    if len(sc) >= 3:
        order = np.argsort(sc["absf"].to_numpy(dtype=float), kind="mergesort")
        k = len(sc) // 3
        sv = sc["signed"].to_numpy(dtype=float)[order]
        bottom = sv[:k]
        top = sv[-k:]
        if k > 0:
            diff = float(np.mean(top) - np.mean(bottom))
    sup_pass = (diff > 0) if diff is not None else None

    counts = {"in-regime cases": n_cases, "distinct days": n_days}

    if n_cases < 300 or n_days < 100:
        status = "not observable"
        decided = (f"The plan's minimum of 300 in-regime cases over 100 distinct days is not reached "
                   f"({n_cases} cases, {n_days} days).")
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the main measure could not be computed, which meets neither the confirm nor the reject rule."
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main measure has t >= 2 and the top-third minus bottom-third difference is above 0 (confirm rule)."
    elif t_val <= -2:
        status = "rejected"
        decided = "The main measure has t <= -2 (reject rule)."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The main measure has t >= 2 but the supporting check fails (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The main measure has -2 < t < 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_gain,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "signed excess next-day return, top third minus bottom third of |forecast|",
            "value": diff,
            "passed": (bool(sup_pass) if sup_pass is not None else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading_sit + reading_meas,
    }
