import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.down_share.last_history_value"
    PPV = "debug_info.components.down_share.post_pipeline_value"

    # ---------- 1. Situation check ----------
    # Fidelity: situation = down (non-up) closes are more than half of the past 20 days,
    # i.e. raw value (share of up closes - 0.5) < 0; side = short (outcome: the coin falls more).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # Recompute the raw value from prices where it is not recorded
            up = (close.diff() > 0).astype(float)
            up[close.diff().isna()] = np.nan
            recomputed = up.rolling(20, min_periods=20).mean() - 0.5
            raw_full = raw.where(raw.notna(), recomputed)
            active = fc != 0
            n_active += int(active.sum())
            situ = raw_full < 0
            agree = active & situ & (fc < 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
    else:
        agreement = 1.0
    passed = bool(agreement >= 0.9)

    reading = ("Grid = rows 0,10,20,... of each window; in-regime = regime_trend 'falling'; the regressor is "
               "post_pipeline_value where recorded, else the bar's forecast column (0 where the component was not active); "
               "the coin's mean 10-bar return is the mean over all its windows' grid bars; the position's sign in the "
               "supporting check is the forecast's sign; the plan's 'fewer than that is inconclusive' is reported as "
               "'not observable' per the workflow; t is clustered by day (cases of one day summed) with G/(G-1) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "slope of 10-bar excess return on forecast", "value": None,
                             "statistic": None, "threshold": "t >= 2 confirms, t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are short bars where non-up closes exceed "
                           "half of the past 20 days, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            if PPV in d.columns:
                ppv = pd.to_numeric(d[PPV], errors="coerce").values
            else:
                ppv = np.full(n, np.nan)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            trend = d["regime_trend"].astype(str).values if "regime_trend" in d.columns else np.array([""] * n)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                x = ppv[i] if np.isfinite(ppv[i]) else (fc[i] if np.isfinite(fc[i]) else np.nan)
                day = ts.iloc[i].strftime("%Y-%m-%d") if pd.notna(ts.iloc[i]) else None
                coin_grid.append({"coin": coin, "ret": r, "x": x, "day": day,
                                  "falling": trend[i] == "falling"})
        if coin_grid:
            mean_r = float(np.mean([g["ret"] for g in coin_grid]))
            for g in coin_grid:
                g["excess"] = g["ret"] - mean_r
                rows.append(g)

    samp = [g for g in rows if g["falling"] and np.isfinite(g["x"]) and g["day"] is not None]
    days_all = sorted(set(g["day"] for g in samp))
    days_nz = sorted(set(g["day"] for g in samp if g["x"] != 0))
    n_cases = len(samp)
    counts = {
        "distinct days with in-regime grid cases": int(len(days_all)),
        "days with a nonzero forecast": int(len(days_nz)),
        "in-regime grid cases": int(n_cases),
    }

    # Slope and day-clustered t
    slope = None
    tval = None
    if n_cases >= 3:
        x = np.array([g["x"] for g in samp], dtype=float)
        y = np.array([g["excess"] for g in samp], dtype=float)
        xd = x - x.mean()
        sxx = float(np.sum(xd ** 2))
        if sxx > 0:
            b = float(np.sum(xd * (y - y.mean())) / sxx)
            a = float(y.mean() - b * x.mean())
            e = y - a - b * x
            sc = pd.Series(xd * e).groupby(pd.Series([g["day"] for g in samp])).sum().values
            G = len(sc)
            if G > 1:
                var_b = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / sxx ** 2
                if var_b > 0:
                    tval = b / np.sqrt(var_b)
            slope = b

    # Supporting check
    shorts = [g for g in samp if g["x"] < 0]
    if shorts:
        sup_val = float(np.mean([g["excess"] * np.sign(g["x"]) for g in shorts]))
        sup_pass = bool(sup_val > 0)
    else:
        sup_val = None
        sup_pass = None

    main = {
        "name": "least-squares slope of 10-bar excess return on forecast (falling regime, non-overlapping grid)",
        "value": None if slope is None else float(slope),
        "statistic": None if tval is None else {"name": "slope t, cases of one day summed", "value": float(tval)},
        "threshold": "t >= 2 with supporting check passing confirms; t <= -2 rejects; otherwise inconclusive",
    }
    support = {"name": "mean of excess return x position sign on short grid bars",
               "value": sup_val, "passed": sup_pass}

    if len(days_all) < 60 or len(days_nz) < 30:
        status = "not observable"
        decided = ("Minimum count not reached: the plan needs at least 60 distinct days with in-regime grid cases "
                   "and at least 30 of them with a nonzero forecast.")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the shorts beat holding the coin (supporting check passes)."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: deeper shorts are followed by smaller falls or rebounds."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
