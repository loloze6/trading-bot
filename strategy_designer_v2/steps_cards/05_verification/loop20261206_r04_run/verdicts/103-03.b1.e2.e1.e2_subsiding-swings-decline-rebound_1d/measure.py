import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    SW = "debug_info.components.swing20.last_history_value"
    ALLOC = "postRebalance_current_allocation"

    def _ratio(raw):
        # standardise as the engine does: value(t) / mean(|last 60 values|, t left out), at least 20 past values
        prev_abs = raw.abs().shift(1)
        mean_abs = prev_abs.rolling(60, min_periods=20).mean()
        r = raw / mean_abs
        r[(mean_abs == 0) | mean_abs.isna()] = np.nan
        return r

    # ---------- 1. situation check ----------
    n_active, n_agree = 0, 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw_rec = pd.to_numeric(df[SW], errors="coerce") if SW in df.columns else pd.Series(np.nan, index=df.index)
            r_rec = _ratio(raw_rec)
            close = pd.to_numeric(df["close"], errors="coerce")
            raw_px = close.pct_change().rolling(20, min_periods=20).std()
            r_px = _ratio(raw_px)
            r = r_rec.where(r_rec.notna(), r_px)
            active = fc.notna() & (fc != 0)
            evaluable = active & r.notna()
            n_active += int(evaluable.sum())
            n_agree += int((evaluable & (r < 1.0) & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    reading_check = ("The situation is taken as the coin's 20-day swing below its usual size (current swing over the mean "
                     "absolute value of its previous 60 recorded raw values, at least 20, below 1; recomputed from closes "
                     "where the component is not recorded) with a long forecast, the regime left to the regime columns; "
                     "active bars where the swing ratio cannot be computed are left out")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "t of the slope of next 10-bar excess return on forecast",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 confirms (with the supporting check), t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Only %.1f%% of the active bars are bars where the swings are quieter than usual with a long "
                           "forecast: the config's forecast does not follow the plan's quietness-graded long situation "
                           "(fewer than 90%%)." % (100 * agreement)),
            "reading": reading_check + ".",
        }

    # ---------- 2. main measure ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            reg = (df["regime_trend"].astype(str) == "falling") & (df["regime_agitation"].astype(str) == "agitated")
            for i in range(0, len(df) - H, H):
                if not reg.iloc[i]:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and np.isfinite(fc[i]) and c[i] > 0):
                    continue
                if not np.isfinite(coin_mean[coin]):
                    continue
                y = c[i + H] / c[i] - 1 - coin_mean[coin]
                cases.append((ts.iloc[i].floor("D"), float(fc[i]), float(y)))

    n_cases = len(cases)
    n_pos = int(sum(1 for _, x, _ in cases if x > 0))
    slope, tval = None, None
    n_days = 0
    if n_cases >= 3:
        cd = pd.DataFrame(cases, columns=["day", "x", "y"])
        x, y = cd["x"].to_numpy(), cd["y"].to_numpy()
        xd = x - x.mean()
        sxx = float(np.sum(xd ** 2))
        n_days = int(cd["day"].nunique())
        if sxx > 0:
            b = float(np.sum(xd * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            cd["u"] = xd * e
            U = cd.groupby("day")["u"].sum().to_numpy()
            G = len(U)
            if G > 1:
                var_b = (G / (G - 1)) * float(np.sum(U ** 2)) / sxx ** 2
                slope = b
                tval = float(b / np.sqrt(var_b)) if var_b > 0 else None
            else:
                slope = b

    # ---------- supporting check ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce")
            nxt = c.shift(-1) / c - 1
            pos = pd.to_numeric(df[ALLOC], errors="coerce")
            reg = (df["regime_trend"].astype(str) == "falling") & (df["regime_agitation"].astype(str) == "agitated")
            day = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            m = reg & nxt.notna() & pos.notna()
            if m.any():
                rows.append(pd.DataFrame({"day": day[m].values, "book": (pos[m] * nxt[m]).values,
                                          "hold": nxt[m].values}))
    sharpe_diff, sup_pass = None, None
    if rows:
        allr = pd.concat(rows)
        daily = allr.groupby("day")[["book", "hold"]].mean()
        if len(daily) > 1:
            sb = daily["book"].std(ddof=1)
            sh = daily["hold"].std(ddof=1)
            s_book = daily["book"].mean() / sb * np.sqrt(365) if sb > 0 else 0.0
            s_hold = daily["hold"].mean() / sh * np.sqrt(365) if sh > 0 else 0.0
            sharpe_diff = float(s_book - s_hold)
            sup_pass = bool(sharpe_diff > 0)

    counts = {"grid cases in the regime": int(n_cases),
              "grid cases with a forecast above 0": int(n_pos),
              "days the cases fall on": int(n_days)}

    if n_cases < 60:
        status = "not observable"
        decided = "Fewer than 60 grid cases in the regime (%d): the minimum count is not reached." % n_cases
    elif n_pos < 30:
        status = "not observable"
        decided = "Fewer than 30 grid cases with a forecast above 0 (%d): the minimum count is not reached." % n_pos
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (the forecast does not vary over the cases), so no confirm or reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting check passes."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger positions are followed by smaller excess rises."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": "slope of next 10-bar excess return on forecast",
                         "value": slope,
                         "statistic": ({"name": "slope t, cases of one day summed (day-clustered)", "value": tval}
                                       if tval is not None else None),
                         "threshold": "t >= 2 confirms (with the supporting check), t <= -2 rejects, else inconclusive"},
        "supporting_check": {"name": "book Sharpe minus holding Sharpe on regime days, before costs",
                             "value": sharpe_diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": (reading_check + "; regime bars are regime_trend 'falling' and regime_agitation 'agitated', the coin's "
                    "mean 10-bar return is taken on the non-overlapping grid of all its windows, the slope's t is an OLS "
                    "slope with its per-case score summed per day (day-clustered standard error), and the plan's "
                    "'inconclusive' for too few cases is reported as 'not observable' as the workflow requires."),
    }
