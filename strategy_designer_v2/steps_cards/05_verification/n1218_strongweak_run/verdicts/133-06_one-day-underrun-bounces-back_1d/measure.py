import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    RAW = "debug_info.components.lag_vs_market.last_history_value"
    MIN_DAYS = 300
    THRESH = "slope > 0 with day-clustered t >= 2 (and check > 0) confirms; slope < 0 with t <= -2 rejects"

    def other_close_cols(df):
        return [c for c in df.columns if c.startswith("other_close_")]

    # ---------- 1. situation check ----------
    n_active = 0
    n_ok = 0
    frames = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            ocols = other_close_cols(df)

            # raw value: recorded, else recomputed from prices (coin's log move minus the run's average log move)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if raw.isna().any():
                moves = [np.log(close / close.shift(1))]
                for c in ocols:
                    oc = pd.to_numeric(df[c], errors="coerce")
                    moves.append(np.log(oc / oc.shift(1)))
                mv = pd.concat(moves, axis=1)
                rec = moves[0] - mv.mean(axis=1, skipna=True)
                raw = raw.fillna(rec)

            active = fc.notna() & (fc != 0)
            ok = active & (raw < 0) & (fc > 0)
            n_active += int(active.sum())
            n_ok += int(ok.sum())

            # ---------- grid data for the criterion ----------
            n = len(df)
            idx = np.arange(0, n, H)
            idx = idx[idx + H < n]
            if len(idx) == 0:
                continue
            c0 = close.values[idx]
            c1 = close.values[idx + H]
            r = c1 / c0 - 1.0
            # other coins' average 2-bar return over the same bars
            orets = []
            for c in ocols:
                oc = pd.to_numeric(df[c], errors="coerce").values
                orets.append(oc[idx + H] / oc[idx] - 1.0)
            if orets:
                om = np.vstack(orets)
                with np.errstate(all="ignore"):
                    cnt = np.sum(np.isfinite(om), axis=0)
                    s = np.nansum(np.where(np.isfinite(om), om, 0.0), axis=0)
                    oavg = np.where(cnt > 0, s / np.maximum(cnt, 1), np.nan)
            else:
                oavg = np.full(len(idx), np.nan)
            ts = pd.to_datetime(df["timestamp"], utc=True).values[idx]
            frames.append(pd.DataFrame({
                "coin": coin,
                "window": w,
                "day": pd.to_datetime(ts, utc=True).floor("D"),
                "fc": fc.values[idx],
                "ret": r,
                "oret": oavg,
            }))

    agreement = (n_ok / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9
    situation = {"agreement": agreement, "passed": bool(passed)}

    reading = ("Grid is positions 0,2,4,... of each window with a full 2-bar forward return inside the window; the coin's "
               "mean 2-bar return is its mean over its grid returns of all windows; the slope is OLS with intercept on all "
               "grid bars (forecast 0 included) with a day-clustered sandwich standard error (factor G/(G-1)); the plan's "
               "'fewer than 300 days' minimum is reported as not observable per the workflow rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation,
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_ok},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the coin's one-day move "
                           "fell below the group's average (raw lag_vs_market < 0)" if n_active > 0 else
                           "The forecast is never non-zero, so the config never takes the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    g = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(
        columns=["coin", "window", "day", "fc", "ret", "oret"])
    g = g[np.isfinite(g["ret"].astype(float)) & np.isfinite(g["fc"].astype(float))].copy()
    coin_mean = g.groupby("coin")["ret"].mean()
    g["y"] = g["ret"] - g["coin"].map(coin_mean)

    pos = g[g["fc"] > 0]
    n_days_pos = int(pos["day"].nunique())
    counts = {"distinct days with forecast > 0 on the grid": n_days_pos,
              "grid cases": int(len(g)),
              "grid cases with forecast > 0": int(len(pos))}

    # supporting check
    sp = pos[np.isfinite(pos["oret"].astype(float))]
    if len(sp) > 0 and sp["fc"].sum() > 0:
        check_val = float(((sp["ret"] - sp["oret"]) * sp["fc"]).sum() / sp["fc"].sum())
        check_pass = check_val > 0
    else:
        check_val, check_pass = None, None

    # slope with day-clustered t
    slope, tval = None, None
    if len(g) >= 3 and g["fc"].nunique() > 1:
        x = g["fc"].values.astype(float)
        y = g["y"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        days = g["day"].values
        meat = np.zeros((2, 2))
        sc = pd.DataFrame({"d": days, "s0": X[:, 0] * e, "s1": X[:, 1] * e}).groupby("d")[["s0", "s1"]].sum().values
        for row in sc:
            meat += np.outer(row, row)
        G = sc.shape[0]
        adj = G / (G - 1) if G > 1 else 1.0
        V = adj * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    main = {"name": "slope of demeaned 2-bar forward return on forecast, pooled grid",
            "value": slope,
            "statistic": {"name": "day-clustered OLS t", "value": tval} if tval is not None else None,
            "threshold": THRESH}
    supp = {"name": "forecast-weighted mean of coin minus others' 2-bar return, forecast > 0",
            "value": check_val, "passed": check_pass}

    if n_days_pos < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days_pos} distinct days with forecast > 0 on the grid, below the plan's minimum of 300."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2 and check_pass is True:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the supporting check is above 0."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the supporting check is not above 0."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": situation,
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
