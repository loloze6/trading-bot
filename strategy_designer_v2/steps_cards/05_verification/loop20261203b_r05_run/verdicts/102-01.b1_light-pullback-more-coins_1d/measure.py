import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.pullback_volume_fade.last_history_value"

    def _raw(df):
        if RAW in df.columns:
            return pd.to_numeric(df[RAW], errors="coerce")
        return pd.Series(np.nan, index=df.index)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw(df)
            active = fc != 0
            n_active += int(active.sum())
            # situation: a pullback from the 10-day high exists (raw recorded and not 0);
            # expected side: long (the outcome is a rise)
            situ = raw.notna() & (raw != 0)
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading_base = ("Situation = raw component recorded and not 0 (a pullback exists) with forecast > 0; "
                    "light = positive-forecast cases with forecast at or above the 2/3 quantile of the positive "
                    "forecasts of all cases pooled over coins; the coin's mean 5-bar return is over its grid bars "
                    "of all windows and regimes; Welch t uses day-clustered standard errors (deviations from each "
                    "group's mean summed per day); the minimum of 30 per group gives 'not observable'.")

    mm_name = "Welch t of excess 5-bar return, light-volume (top third of positive forecasts) minus heavy-volume (raw < 0) pullbacks"
    thr = "confirm if t >= 2 with supporting check; reject if t <= -2; else inconclusive; at least 30 cases per group"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a pullback from "
                           "the 10-day high (raw component not 0), so the config does not do what the Fidelity says."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading_base,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = _raw(df).values
            tr = df["regime_trend"].astype(str).str.strip().str.lower().values
            ag = df["regime_agitation"].astype(str).str.strip().str.lower().values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if tr[i] == "rising" and ag[i] == "calm" and np.isfinite(raw[i]) and raw[i] != 0:
                    day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                    if day is None:
                        continue
                    coin_cases.append((r, float(fc[i]), float(raw[i]), str(day)))
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for r, f, rv, d in coin_cases:
            rows.append({"coin": coin, "x": r - mu, "fc": f, "raw": rv, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "x", "fc", "raw", "day"])

    pos = cases[cases["fc"] > 0]
    if len(pos) > 0:
        q = float(np.quantile(pos["fc"].values, 2.0 / 3.0))
        light = pos[pos["fc"] >= q]
    else:
        light = pos
    heavy = cases[cases["raw"] < 0]

    def _clustered(g):
        x = g["x"].values
        n = len(x)
        m = float(np.mean(x))
        dev = pd.Series(x - m).groupby(g["day"].values).sum().values
        G = len(dev)
        if n < 2 or G < 2:
            return m, None, G
        var = float(np.sum(dev ** 2)) / (n ** 2) * (G / (G - 1.0))
        return m, var, G

    counts = {
        "light cases": int(len(light)),
        "heavy cases": int(len(heavy)),
        "light days": int(light["day"].nunique()) if len(light) else 0,
        "heavy days": int(heavy["day"].nunique()) if len(heavy) else 0,
        "positive-forecast cases": int(len(pos)),
        "all cases": int(len(cases)),
    }

    sup_val = float(pos["x"].mean()) if len(pos) > 0 else None
    sup_pass = bool(sup_val is not None and sup_val > 0)
    supporting = {"name": "mean excess 5-bar return of cases with forecast > 0",
                  "value": sup_val, "passed": sup_pass if sup_val is not None else None}

    diff = None
    t = None
    if len(light) >= 2 and len(heavy) >= 2:
        m1, v1, _ = _clustered(light)
        m2, v2, _ = _clustered(heavy)
        diff = m1 - m2
        if v1 is not None and v2 is not None and (v1 + v2) > 0:
            t = float(diff / np.sqrt(v1 + v2))

    main = {"name": mm_name,
            "value": float(diff) if diff is not None else None,
            "statistic": {"name": "Welch t (day-clustered)", "value": t} if t is not None else None,
            "threshold": thr}

    if len(light) < 30 or len(heavy) < 30:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases in each group is not reached "
                   f"(light {len(light)}, heavy {len(heavy)}).")
    elif t is None:
        status = "inconclusive"
        decided = "The Welch t could not be computed (no spread across days), so neither confirm nor reject applies."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Welch t of light minus heavy is 2 or more and the supporting check passes."
    elif t <= -2:
        status = "rejected"
        decided = "Welch t of light minus heavy is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "Welch t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "Welch t of light minus heavy is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
