import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    DEPTH = "debug_info.components.depth.last_history_value"
    THRESH = ("confirm: deepest-minus-shallowest < 0 with Welch t <= -2 (and supporting check passes); "
              "reject: difference > 0 with Welch t >= +2; otherwise inconclusive; "
              "each compared third >= 30 grid cases on >= 30 distinct days")
    reading = ("Situation bars are bars with regime_trend 'falling' and regime_agitation 'calm' and a recorded depth "
               "(recomputed from the window's closes over 30 bars when missing) strictly below 0, expected side short; "
               "the grid is positions 0,3,6,... of each window, and the sample keeps its in-regime rows with a recorded "
               "depth and a 3-bar return inside the window; terciles are the pooled 1/3 and 2/3 quantiles of depth "
               "(deepest = depth <= the 1/3 quantile, shallowest = depth >= the 2/3 quantile, ties kept in); the coin's "
               "normal drift is the mean 3-bar return on the same grid over all bars of all its windows; the 30 "
               "distinct days minimum is applied to each compared third's own cases.")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    grid_rows = []
    drift = {}

    for coin, wins in bars.items():
        coin_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            if DEPTH in df.columns:
                depth = pd.to_numeric(df[DEPTH], errors="coerce")
            else:
                depth = pd.Series(np.nan, index=df.index)
            depth_re = (close / close.rolling(30, min_periods=30).max() - 1.0) * 100.0
            depth_chk = depth.where(depth.notna(), depth_re)
            in_reg = (df["regime_trend"].astype(str) == "falling") & (df["regime_agitation"].astype(str) == "calm")

            active = fc != 0
            situ = in_reg & (depth_chk < 0) & (fc < 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

            # grid
            n = len(df)
            pos = np.arange(0, n, H)
            fwd = close.shift(-H) / close - 1.0
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce").dt.floor("D")
            for p in pos:
                r = fwd.iloc[p]
                if p + H < n and pd.notna(r):
                    coin_rets.append(float(r))
                    if bool(in_reg.iloc[p]) and pd.notna(depth.iloc[p]):
                        grid_rows.append({"coin": coin, "day": ts.iloc[p],
                                          "depth": float(depth.iloc[p]), "ret": float(r)})
        drift[coin] = float(np.mean(coin_rets)) if coin_rets else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90
    situation_check = {"agreement": float(agreement), "passed": bool(passed)}

    main_name = "3-bar forward return, deepest depth third minus shallowest third"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": THRESH},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} active bars are falling-calm bars below the 30-day "
                           "closing high with a short forecast, under the 90 % required."
                           if n_active > 0 else "The forecast is never active, so the plan's short bets in the "
                           "falling calm regime below the 30-day high are absent."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    g = pd.DataFrame(grid_rows, columns=["coin", "day", "depth", "ret"]).dropna(subset=["depth", "ret"])
    if len(g) > 0:
        q1 = g["depth"].quantile(1 / 3)
        q2 = g["depth"].quantile(2 / 3)
        deep = g[g["depth"] <= q1]
        shallow = g[g["depth"] >= q2]
    else:
        deep = g
        shallow = g

    n_deep, n_shallow = int(len(deep)), int(len(shallow))
    d_deep = int(deep["day"].nunique()) if n_deep else 0
    d_shallow = int(shallow["day"].nunique()) if n_shallow else 0
    counts = {
        "grid cases, deepest third": n_deep,
        "grid cases, shallowest third": n_shallow,
        "distinct days, deepest third": d_deep,
        "distinct days, shallowest third": d_shallow,
        "in-regime grid cases": int(len(g)),
    }

    diff = None
    t = None
    if n_deep >= 2 and n_shallow >= 2:
        diff = float(deep["ret"].mean() - shallow["ret"].mean())
        tt = stats.ttest_ind(deep["ret"].values, shallow["ret"].values, equal_var=False)
        t = float(tt.statistic) if np.isfinite(tt.statistic) else None

    sup_val = None
    sup_pass = None
    if n_deep > 0:
        ex = deep["ret"] - deep["coin"].map(drift)
        ex = ex.dropna()
        if len(ex) > 0:
            sup_val = float(ex.mean())
            sup_pass = bool(sup_val < 0)

    main = {"name": main_name, "value": diff,
            "statistic": ({"name": "Welch t", "value": t} if t is not None else None),
            "threshold": THRESH}
    support = {"name": "deepest third mean 3-bar return minus coin's normal 3-bar drift, below 0",
               "value": sup_val, "passed": sup_pass}

    short = []
    if n_deep < 30:
        short.append(f"deepest third has {n_deep} grid cases (< 30)")
    if n_shallow < 30:
        short.append(f"shallowest third has {n_shallow} grid cases (< 30)")
    if d_deep < 30:
        short.append(f"deepest third's cases fall on {d_deep} distinct days (< 30)")
    if d_shallow < 30:
        short.append(f"shallowest third's cases fall on {d_shallow} distinct days (< 30)")
    if short:
        return {"status": "not observable", "situation_check": situation_check, "main_measure": main,
                "supporting_check": support, "counts": counts,
                "decided_by": "Minimum count not reached: " + "; ".join(short) + ".",
                "reading": reading}

    if diff is None or t is None:
        status = "inconclusive"
        decided = "The Welch t could not be computed, so neither the confirm nor the reject rule is met."
    elif diff < 0 and t <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "The deepest-minus-shallowest difference is negative with Welch t <= -2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The difference is negative with Welch t <= -2 but the supporting check fails, which the plan calls inconclusive."
    elif diff > 0 and t >= 2:
        status = "rejected"
        decided = "The deepest-minus-shallowest difference is positive with Welch t >= +2."
    else:
        status = "inconclusive"
        decided = "The Welch t lies strictly between -2 and +2 (or its sign disagrees with the difference), which is inconclusive."

    return {"status": status, "situation_check": situation_check, "main_measure": main,
            "supporting_check": support, "counts": counts, "decided_by": decided, "reading": reading}
