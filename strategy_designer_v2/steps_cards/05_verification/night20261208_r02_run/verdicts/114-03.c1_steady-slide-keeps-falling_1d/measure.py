import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    RAW = "debug_info.components.smooth_fall.last_history_value"

    def recompute_raw(close, period=28, k=3):
        # LossShareBeyondLargestComponent from closes, used only where the raw value is not recorded
        c = close.astype(float).values
        out = np.full(len(c), np.nan)
        r = np.full(len(c), np.nan)
        r[1:] = c[1:] / c[:-1] - 1.0
        for t in range(period, len(c)):
            w = r[t - period + 1:t + 1]
            losses = -w[w < 0]
            tot = losses.sum()
            ret = c[t] / c[t - period] - 1.0
            if tot <= 0 or ret == 0:
                out[t] = 0.0
                continue
            top = np.sort(losses)[::-1][:k].sum()
            out[t] = np.sign(ret) * (1.0 - top / tot)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(df), np.nan)
            if np.isnan(raw).any():
                rec = recompute_raw(df["close"])
                raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            # situation: net 28-day fall with non-zero loss share (raw < 0); expected side: short
            ok = active & np.isfinite(raw) & (raw < 0) & (fc < 0)
            n_agree += int(ok.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "slope of 14-bar drift-adjusted forward return on forecast (agitated, forecast < 0, non-overlapping grid)"
    thr = "confirm: slope > 0 with day-clustered t >= 2 and supporting check passes; reject: slope < 0 with t <= -2"
    reading = ("Grid = rows 0,14,28,... of each window; drift = the coin's mean 14-bar return over all its grid "
               "points in all windows; cases = grid bars with regime_agitation 'agitated' and forecast < 0; "
               "slope by OLS of (return - drift) on forecast with a t whose standard error clusters cases by UTC "
               "day (G/(G-1) correction); the plan's minimum of 100 cases on 60 days, when not met, gives "
               "'not observable' per the workflow rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are bars of a net 28-day fall "
                           "(raw LossShareBeyondLargest < 0) with a short forecast, as the Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_all = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            agit = df["regime_agitation"].astype(str).values
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                ret = close[i + H] / close[i] - 1.0
                grid_all.append({"coin": coin, "ret": ret, "fc": fc[i],
                                 "day": ts.iloc[i].strftime("%Y-%m-%d"), "agit": agit[i]})
        if not grid_all:
            continue
        g = pd.DataFrame(grid_all)
        drift = g["ret"].mean()
        g["ex"] = g["ret"] - drift
        rows.append(g)

    if rows:
        allg = pd.concat(rows, ignore_index=True)
        cases = allg[(allg["agit"] == "agitated") & np.isfinite(allg["fc"]) & (allg["fc"] < 0)
                     & np.isfinite(allg["ex"])].copy()
    else:
        cases = pd.DataFrame(columns=["coin", "ret", "fc", "day", "agit", "ex"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}

    slope = None
    tstat = None
    sup_val = None
    if n_cases >= 3:
        x = cases["fc"].values.astype(float)
        y = cases["ex"].values.astype(float)
        xc = x - x.mean()
        sxx = float((xc ** 2).sum())
        if sxx > 0:
            b = float((xc * (y - y.mean())).sum() / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            cases["s"] = xc * e
            per_day = cases.groupby("day")["s"].sum().values
            G = len(per_day)
            if G > 1:
                var = (G / (G - 1)) * float((per_day ** 2).sum()) / sxx ** 2
                if var > 0:
                    tstat = float(b / np.sqrt(var))
            slope = b
        sup_val = float((-cases["ex"]).mean())
    elif n_cases > 0:
        sup_val = float((-cases["ex"]).mean())

    sup_pass = None if sup_val is None else bool(sup_val > 0)

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan's minimum of 100 grid cases on 60 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the mean unusual move short-side is above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails (inconclusive rule)."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: steadier slides are followed by relative rises (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if tstat is None else {"name": "OLS slope t, clustered by day", "value": tstat},
            "threshold": thr,
        },
        "supporting_check": {"name": "mean unusual move short-side (-(14-bar return - drift))",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
