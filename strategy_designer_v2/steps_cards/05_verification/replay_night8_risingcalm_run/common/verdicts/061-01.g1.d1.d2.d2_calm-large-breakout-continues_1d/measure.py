import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    HIGH_P = 20
    VOL_P = 30
    MIN_CASES = 30
    MIN_DAYS = 30

    def _component(df, cid, field):
        col = f"debug_info.components.{cid}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        if "debug_info.components" not in df.columns:
            return pd.Series(np.nan, index=df.index)
        out = []
        for v in df["debug_info.components"].values:
            val = np.nan
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                if cid in d and isinstance(d[cid], dict):
                    val = d[cid].get(field, np.nan)
                elif f"{cid}.{field}" in d:
                    val = d[f"{cid}.{field}"]
            try:
                val = float(val)
            except Exception:
                val = np.nan
            out.append(val)
        return pd.Series(out, index=df.index, dtype=float)

    def _prep(df):
        df = df.sort_values("timestamp").reset_index(drop=True).copy()
        close = pd.to_numeric(df["close"], errors="coerce")
        df["_close"] = close
        df["_f"] = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
        df["_ret1"] = close / close.shift(1) - 1.0
        df["_max20"] = close.rolling(HIGH_P, min_periods=HIGH_P).max()
        vol = df["_ret1"].rolling(VOL_P, min_periods=VOL_P).std()
        df["_rise_sd"] = df["_ret1"] / vol.replace(0, np.nan)
        df["_fwd"] = close.shift(-H) / close - 1.0
        df["_pos"] = np.arange(len(df))
        df["_cell"] = df["_pos"] // H
        df["_day"] = pd.to_datetime(df["timestamp"], utc=True).dt.strftime("%Y-%m-%d")
        df["_raw"] = _component(df, "rise_sd", "last_history_value")
        tr = df["regime_trend"].astype(str).str.lower() if "regime_trend" in df.columns else pd.Series("", index=df.index)
        ag = df["regime_agitation"].astype(str).str.lower() if "regime_agitation" in df.columns else pd.Series("", index=df.index)
        df["_profile"] = (tr == "choppy") & (ag == "calm")
        return df

    # ---------- prepare, coin drift ----------
    prepared = {}
    coin_mean = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            p = _prep(df)
            prepared[coin][w] = p
            g = p[(p["_pos"] % H == 0)]["_fwd"].dropna()
            grid_rets.extend(g.tolist())
        coin_mean[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    n_unverifiable = 0
    for coin, wins in prepared.items():
        for w, p in wins.items():
            act = p[p["_f"] != 0]
            for _, r in act.iterrows():
                if pd.isna(r["_max20"]) or pd.isna(r["_close"]):
                    n_unverifiable += 1
                    continue
                n_active += 1
                at_high = r["_close"] >= r["_max20"] * (1 - 1e-12)
                if not pd.isna(r["_raw"]):
                    rise = r["_raw"] > 0
                else:
                    rise = (not pd.isna(r["_ret1"])) and r["_ret1"] > 0
                long_side = r["_f"] > 0
                if at_high and rise and long_side:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    reading = ("Situation = close equal to the highest close of the last 20 bars of its window (today included) with a "
               "positive one-day rise (recorded rise_sd > 0, else close above previous close) and a positive forecast; "
               "active bars without 20 bars of window history are left out of the check; a case is the first bet "
               "(forecast rise of >= 2 points from its lowest long level since the last bet, from 0 after flat) in each "
               "5-bar grid cell from each window's first row, regressed with an intercept and day-clustered t; the "
               "supporting rises are bars in choppy calm with a positive return, close <= 95% of the 20-bar closing high "
               "and price-recomputed rise/30-day-std within the cases' min-max of the same recomputed value, read once "
               "per 5-bar grid cell; minimum counts not reached give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "OLS slope of 5-day excess return on case forecast",
                             "value": None, "statistic": None,
                             "threshold": "slope > 0 with day-clustered t >= 2 to confirm; slope < 0 with t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the active bars are 20-day closing-high rises on the long side, "
                           "below the 90% the plan's Fidelity requires."),
            "reading": reading,
        }

    # ---------- cases ----------
    cases = []  # (forecast, excess, day, rise_sd_recomputed)
    for coin, wins in prepared.items():
        cm = coin_mean[coin]
        for w, p in wins.items():
            f = p["_f"].values
            ref = 0.0
            bet = np.zeros(len(p), dtype=bool)
            for i in range(len(p)):
                fi = f[i]
                if not np.isfinite(fi) or fi <= 0:
                    ref = 0.0
                    continue
                if fi - ref >= BAND - 1e-12:
                    bet[i] = True
                    ref = fi
                else:
                    ref = min(ref, fi)
            pb = p[bet]
            pb = pb.groupby("_cell", sort=True).head(1)
            for _, r in pb.iterrows():
                if pd.isna(r["_fwd"]) or not np.isfinite(cm):
                    continue
                cases.append((float(r["_f"]), float(r["_fwd"] - cm), r["_day"], float(r["_rise_sd"])))

    n_cases = len(cases)
    n_days = len(set(c[2] for c in cases))

    slope = None
    tstat = None
    if n_cases >= 3:
        x = np.array([c[0] for c in cases])
        y = np.array([c[1] for c in cases])
        days = np.array([c[2] for c in cases])
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            u = y - X @ beta
            meat = np.zeros((2, 2))
            uniq = np.unique(days)
            for d in uniq:
                m = days == d
                s = X[m].T @ u[m]
                meat += np.outer(s, s)
            G = len(uniq)
            K = 2
            if G > 1 and n_cases > K:
                corr = (G / (G - 1)) * ((n_cases - 1) / (n_cases - K))
            else:
                corr = 1.0
            V = corr * XtX_inv @ meat @ XtX_inv
            slope = float(beta[1])
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    # ---------- supporting check ----------
    diff = None
    n_far = 0
    case_rs = [c[3] for c in cases if np.isfinite(c[3])]
    if n_cases > 0 and case_rs:
        lo, hi = min(case_rs), max(case_rs)
        far = []
        for coin, wins in prepared.items():
            cm = coin_mean[coin]
            for w, p in wins.items():
                m = (p["_profile"] & (p["_ret1"] > 0) & p["_max20"].notna()
                     & (p["_close"] <= 0.95 * p["_max20"])
                     & p["_rise_sd"].between(lo, hi) & p["_fwd"].notna())
                q = p[m].groupby("_cell", sort=True).head(1)
                far.extend((q["_fwd"] - cm).tolist())
        n_far = len(far)
        if n_far > 0:
            diff = float(np.mean([c[1] for c in cases]) - np.mean(far))
    supp_passed = None if diff is None else bool(diff > 0)

    counts = {"cases": int(n_cases), "distinct days": int(n_days), "far-below rises": int(n_far)}

    # ---------- decision ----------
    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided_by = (f"The plan's minimum of 30 cases on 30 distinct days is not reached "
                      f"({n_cases} cases on {n_days} days).")
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided_by = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= 2 and supp_passed is True:
        status = "confirmed"
        decided_by = "The slope is positive with t >= 2 and the cases' mean excess return exceeds the far-below rises'."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided_by = "The slope is negative with t <= -2."
    elif slope > 0 and tstat >= 2:
        status = "inconclusive"
        decided_by = ("The slope is positive with t >= 2 but the supporting difference is not greater than 0 "
                      "(or could not be computed), which the plan calls inconclusive.")
    else:
        status = "inconclusive"
        decided_by = "The slope's |t| is below 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": "OLS slope of 5-day excess return on case forecast",
            "value": slope,
            "statistic": None if tstat is None else {"name": "day-clustered t of the slope", "value": tstat},
            "threshold": "slope > 0 with t >= 2 (and supporting difference > 0) to confirm; slope < 0 with t <= -2 to reject",
        },
        "supporting_check": {
            "name": "cases minus far-below (>=5% under 20-day high) rises, mean 5-day excess return",
            "value": diff,
            "passed": supp_passed,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
