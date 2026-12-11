import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    RAW = "debug_info.components.lower_highs_run.last_history_value"
    T_CONF, T_REJ, MIN_CASES, MIN_DAYS = 2.0, -2.0, 30, 30

    def run_from_highs(high):
        h = np.asarray(high, dtype=float)
        out = np.zeros(len(h))
        for i in range(1, len(h)):
            if np.isfinite(h[i]) and np.isfinite(h[i - 1]) and h[i] < h[i - 1]:
                out[i] = min(out[i - 1] + 1, 30)
            else:
                out[i] = 0
        return out

    # ---------- 1. situation check ----------
    n_active, n_agree = 0, 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rec = run_from_highs(df["high"].values)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
                run = np.where(np.isfinite(raw), raw, rec)
            else:
                run = rec
            act = np.isfinite(fc) & (fc != 0)
            n_active += int(act.sum())
            n_agree += int((act & (run > 0) & (fc < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "OLS slope of 14-bar forward excess return on forecast (falling agitated grid bars)"
    main_thr = "confirm: slope > 0 with t >= 2 (and supporting check passes); reject: slope < 0 with t <= -2"
    sup_name = "|forecast|-weighted mean of return t+1..t+14 minus drift, forecast < 0 grid bars"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are bars inside a run of lower highs "
                          "(raw run length > 0) with a short forecast, so the forecast does not follow the plan's situation.",
            "reading": "The situation is a raw lower-highs run length above 0 (last_history_value, recomputed from highs "
                       "where not recorded) on the short side; the regime is not part of this check.",
        }

    # ---------- 2. drift per coin: mean of non-overlapping 14-bar returns over all windows ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. grid cases in the falling agitated regime ----------
    rows = []
    for coin, wins in bars.items():
        if not np.isfinite(drift[coin]):
            continue
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).str.lower().values
            ag = df["regime_agitation"].astype(str).str.lower().values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    break
                if tr[i] != "falling" or ag[i] != "agitated":
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and np.isfinite(fc[i]) and c[i] > 0):
                    continue
                r14 = c[i + H] / c[i] - 1 - drift[coin]
                r1_14 = (c[i + H] / c[i + 1] - 1 - drift[coin]) if (np.isfinite(c[i + 1]) and c[i + 1] > 0) else np.nan
                rows.append({"day": ts.iloc[i].strftime("%Y-%m-%d"), "x": float(fc[i]),
                             "y": float(r14), "y1": r1_14})
    d = pd.DataFrame(rows, columns=["day", "x", "y", "y1"])

    neg = d[d["x"] < 0] if len(d) else d
    n_neg = int(len(neg))
    n_neg_days = int(neg["day"].nunique()) if n_neg else 0
    counts = {"grid cases in regime": int(len(d)),
              "grid cases with forecast below 0": n_neg,
              "distinct days of grid cases with forecast below 0": n_neg_days}

    # ---------- 4. slope with day-clustered t ----------
    slope, tstat = None, None
    if len(d) >= 3 and d["x"].nunique() > 1:
        X = np.column_stack([np.ones(len(d)), d["x"].values])
        y = d["y"].values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        s = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
        G, N, K = s.shape[0], len(d), 2
        meat = s.T @ s
        V = XtX_inv @ meat @ XtX_inv
        if G > 1 and N > K:
            V = V * (G / (G - 1)) * ((N - 1) / (N - K))
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    # ---------- 5. supporting check ----------
    sup_val, sup_pass = None, None
    sn = neg.dropna(subset=["y1"]) if n_neg else neg
    if len(sn) > 0:
        wgt = np.abs(sn["x"].values)
        if wgt.sum() > 0:
            sup_val = float(np.sum(sn["y1"].values * wgt) / wgt.sum())
            sup_pass = bool(sup_val < 0)

    # ---------- 6. decision ----------
    if n_neg < MIN_CASES or n_neg_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan needs at least {MIN_CASES} grid cases with a forecast below 0 on at least {MIN_DAYS} "
                   f"distinct days; the record has {n_neg} cases on {n_neg_days} days.")
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= T_CONF:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the weighted t+1..t+14 excess return is below 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif slope < 0 and tstat <= T_REJ:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if tstat is None else {"name": "OLS slope t, day-clustered", "value": tstat},
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases on the same day are summed into one by a day-clustered standard error for the slope "
                    "(OLS with intercept). The drift is each coin's mean non-overlapping 14-bar return over all its "
                    "windows and all regimes, and the same 14-bar drift is removed from the t+1..t+14 return. "
                    "The weights are |forecast|, and the plan's minimum counts, if not met, give 'not observable'."),
    }
