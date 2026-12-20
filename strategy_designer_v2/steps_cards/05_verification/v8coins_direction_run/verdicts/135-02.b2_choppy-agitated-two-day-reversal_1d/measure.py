import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.two_day_move.last_history_value"

    def to_days(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            med = np.nanmedian(v.values) if len(v) else 0
            unit = "ms" if med > 1e11 else "s"
            dt = pd.to_datetime(v, unit=unit, utc=True, errors="coerce")
        else:
            dt = pd.to_datetime(s, utc=True, errors="coerce")
        return dt.dt.floor("D").astype(str).values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            close = pd.to_numeric(df["close"], errors="coerce").values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(len(df), np.nan))
            # fall back on the raw two-day move from prices (its sign is the component's sign)
            ret2 = np.full(len(df), np.nan)
            if len(df) > 2:
                ret2[2:] = close[2:] / close[:-2] - 1.0
            move = np.where(np.isfinite(raw), raw, ret2)
            reg_ok = ((df["regime_trend"].astype(str).values == "choppy") &
                      (df["regime_agitation"].astype(str).values == "agitated"))
            active = np.isfinite(fc) & (fc != 0)
            expected = -np.sign(move)  # fade: short after a rise, long after a fall
            agree = active & reg_ok & np.isfinite(move) & (move != 0) & (np.sign(fc) == expected)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "pooled slope of 10-bar forward return minus coin's mean 10-bar return on the forecast (day-clustered)"
    threshold = "confirm: slope > 0 with t >= 2 and both sides reverse; reject: slope t <= -2 or a side's directional mean t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "agreeing bars": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are choppy-agitated bars whose forecast "
                           "fades the two-day move (no active bars)" if agreement is None else
                           "Fewer than 90% of the bars with a non-zero forecast are choppy-agitated bars whose forecast "
                           "has the sign opposite to the two-day move."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # coin's holding: mean of non-overlapping 10-bar returns over all its windows
        hold_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            grid = np.arange(0, len(df) - H, H)
            fwd = close[grid + H] / close[grid] - 1.0 if len(grid) else np.array([])
            hold_rets.extend([r for r in fwd if np.isfinite(r)])
            prepared.append((df, grid, fwd))
        if not hold_rets:
            continue
        hold_mean = float(np.mean(hold_rets))
        for df, grid, fwd in prepared:
            if len(grid) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").values[grid]
            rt = df["regime_trend"].astype(str).values[grid]
            ra = df["regime_agitation"].astype(str).values[grid]
            d = to_days(df["timestamp"].values)[grid]
            ok = (np.isfinite(fc) & (fc != 0) & np.isfinite(fwd) &
                  (rt == "choppy") & (ra == "agitated"))
            for i in np.where(ok)[0]:
                xs.append(float(fc[i]))
                ys.append(float(fwd[i] - hold_mean))
                days.append(d[i])

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    days = np.array(days, dtype=object)
    n = len(x)
    neg = x < 0
    pos = x > 0
    n_neg, n_pos = int(neg.sum()), int(pos.sum())
    counts = {"grid cases": n, "cases with negative forecast (after rises)": n_neg,
              "cases with positive forecast (after falls)": n_pos,
              "days": int(len(set(days.tolist()))) if n else 0}

    def clustered_mean_t(z, dd):
        if len(z) < 2:
            return (float(np.mean(z)) if len(z) else None), None
        m = float(np.mean(z))
        s = pd.Series(z - m).groupby(pd.Series(dd)).sum().values
        G = len(s)
        if G < 2:
            return m, None
        se = np.sqrt(np.sum(s ** 2) * G / (G - 1)) / len(z)
        return m, (float(m / se) if se > 0 else None)

    slope, t_slope = None, None
    if n >= 3 and np.var(x) > 0:
        xbar, ybar = x.mean(), y.mean()
        sxx = np.sum((x - xbar) ** 2)
        slope = float(np.sum((x - xbar) * (y - ybar)) / sxx)
        a = ybar - slope * xbar
        e = y - a - slope * x
        sc = pd.Series((x - xbar) * e).groupby(pd.Series(days)).sum().values
        G = len(sc)
        if G >= 2:
            var_b = np.sum(sc ** 2) * G / (G - 1) / sxx ** 2
            if var_b > 0:
                t_slope = float(slope / np.sqrt(var_b))

    m_neg, _ = clustered_mean_t(y[neg], days[neg]) if n_neg else (None, None)
    m_pos, _ = clustered_mean_t(y[pos], days[pos]) if n_pos else (None, None)
    # directional means (outcome taken in the forecast's direction)
    _, t_dir_neg = clustered_mean_t(-y[neg], days[neg]) if n_neg else (None, None)
    _, t_dir_pos = clustered_mean_t(y[pos], days[pos]) if n_pos else (None, None)

    support_pass = bool(m_neg is not None and m_pos is not None and m_neg < 0 and m_pos > 0)
    supporting = {"name": "mean outcome < 0 after rises (negative forecast) and > 0 after falls (positive forecast)",
                  "value": {"mean_negative_side": m_neg, "mean_positive_side": m_pos,
                            "t_directional_negative_side": t_dir_neg, "t_directional_positive_side": t_dir_pos},
                  "passed": support_pass}
    # value must be a number or null per spec: keep numbers in a dict is not allowed -> put summary number
    supporting["value"] = (min(-m_neg, m_pos) if (m_neg is not None and m_pos is not None) else None)
    counts.update({})

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "day-clustered OLS t of slope", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold}

    reading = ("Grid = positions 0,10,20,... of each window keeping bars in choppy/agitated with non-zero forecast and a "
               "10-bar forward close inside the window; holding = mean of the coin's non-overlapping 10-bar grid returns over "
               "all its windows; slope from OLS with intercept, its t and each side's t from deviations summed per UTC day "
               "(cluster-robust with G/(G-1)); supporting value is the smaller of the two sides' directional means.")

    if n < 100 or n_neg < 30 or n_pos < 30:
        status = "not observable"
        decided = (f"Minimum counts not reached (need >= 100 grid cases and >= 30 per side; got {n}, "
                   f"{n_neg} negative, {n_pos} positive).")
    else:
        reject_slope = t_slope is not None and slope is not None and slope < 0 and t_slope <= -2
        reject_side = ((t_dir_neg is not None and t_dir_neg <= -2) or (t_dir_pos is not None and t_dir_pos <= -2))
        confirm_main = t_slope is not None and slope is not None and slope > 0 and t_slope >= 2
        if reject_slope or reject_side:
            status = "rejected"
            decided = ("Rejected: the main slope is negative with t <= -2 (bursts continue)." if reject_slope else
                       "Rejected: one side's mean outcome in the forecast's direction has t <= -2 (that side continues).")
        elif confirm_main and support_pass:
            status = "confirmed"
            decided = "Confirmed: the main slope is positive with t >= 2 and both sides reverse."
        else:
            status = "inconclusive"
            if confirm_main and not support_pass:
                decided = "Inconclusive: the slope is positive with t >= 2 but one side does not reverse."
            else:
                decided = "Inconclusive: the slope's |t| < 2 and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
