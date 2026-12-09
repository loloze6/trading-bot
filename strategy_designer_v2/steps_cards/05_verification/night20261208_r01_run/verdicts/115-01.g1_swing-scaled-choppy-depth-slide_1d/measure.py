import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "depth_below_month_high"
    RAW_COL = "debug_info.components.%s.last_history_value" % COMP
    MIN_CASES = 100

    def _parse_comp(v):
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return np.nan
        if isinstance(v, dict):
            c = v.get(COMP)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    return float(x) if x is not None else np.nan
                except Exception:
                    return np.nan
        return np.nan

    def _raw_series(df):
        if RAW_COL in df.columns:
            return pd.to_numeric(df[RAW_COL], errors="coerce")
        if "debug_info.components" in df.columns:
            return df["debug_info.components"].apply(_parse_comp).astype(float)
        return pd.Series(np.nan, index=df.index)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = _raw_series(df)
            # fallback from prices where the raw value is not recorded (within the window only)
            hi = close.rolling(30, min_periods=1).max()
            below_px = close < hi
            situ = np.where(raw.notna(), raw < 0, below_px)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & pd.Series(situ, index=df.index).astype(bool) & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    threshold_txt = "confirm if t >= 2 with deepest-minus-shallowest fifth < 0; reject if t <= -2"
    main_name = "|forecast|-weighted mean short gain vs coin drift, 10 bars"
    reading_base = ("Situation = raw depth < 0 (close below its 30-day closing high) with forecast < 0 (short); "
                    "coin drift = mean of non-overlapping 10-bar returns on each window's grid over all its windows; "
                    "t clusters weighted deviations by UTC day (sum per day, SE = sqrt(G/(G-1) * sum of squared day sums)); "
                    "fifths = floor(n/5) cases (at least 1) at each end of the cases sorted by |forecast|, unweighted mean excess return; "
                    "the plan's 'fewer than 100 grid cases' is applied as the minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are bars where the close sits below its "
                           "30-day closing high with a short forecast (agreement %.3f)." % agreement),
            "reading": reading_base,
        }

    # ---------- 2. criterion ----------
    # coin drift: mean of non-overlapping 10-bar returns over all windows
    drift = {}
    grids = []
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            reg = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array(["unknown"] * len(df))
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                rets.append(r)
                grids.append((coin, ts.iloc[i], fc[i], reg[i], r))
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []
    for coin, t0, f, rg, r in grids:
        if rg == "choppy" and np.isfinite(f) and f < 0 and np.isfinite(drift[coin]) and pd.notna(t0):
            ex = r - drift[coin]
            cases.append({"day": t0.floor("D"), "w": abs(f), "gain": -ex, "excess": ex})

    n_cases = len(cases)
    cd = pd.DataFrame(cases) if n_cases else pd.DataFrame(columns=["day", "w", "gain", "excess"])
    n_days = int(cd["day"].nunique()) if n_cases else 0
    counts = {"grid cases with a nonzero forecast in the choppy regime": int(n_cases),
              "days of the cases": n_days}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 100 grid cases with a nonzero forecast in the choppy regime (%d)." % n_cases,
            "reading": reading_base,
        }

    W = cd["w"].values.astype(float)
    G = cd["gain"].values.astype(float)
    sw = W.sum()
    m = float((W * G).sum() / sw)
    dev = W * (G - m) / sw
    day_sums = pd.Series(dev).groupby(cd["day"].values).sum().values
    ng = len(day_sums)
    se = float(np.sqrt(ng / (ng - 1.0) * np.sum(day_sums ** 2))) if ng > 1 else np.nan
    tstat = float(m / se) if (np.isfinite(se) and se > 0) else np.nan

    order = cd.assign(_i=np.arange(n_cases)).sort_values(["w", "_i"], kind="mergesort")
    k = max(1, n_cases // 5)
    shallow = order["excess"].values[:k]
    deep = order["excess"].values[-k:]
    diff = float(np.mean(deep) - np.mean(shallow))
    check_pass = bool(diff < 0)

    if np.isfinite(tstat) and tstat >= 2 and check_pass:
        status = "confirmed"
        decided = "The weighted short gain has t >= 2 and the deepest fifth's excess return is below the shallowest fifth's."
    elif np.isfinite(tstat) and tstat <= -2:
        status = "rejected"
        decided = "The weighted short gain has t <= -2: deep choppy drops rise against the coin's drift."
    elif np.isfinite(tstat) and tstat >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the deepest fifth is not below the shallowest fifth."
    else:
        status = "inconclusive"
        decided = "The weighted short gain's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of the weighted mean, day-clustered",
                                       "value": tstat if np.isfinite(tstat) else None},
                         "threshold": threshold_txt},
        "supporting_check": {"name": "deepest fifth minus shallowest fifth, mean excess 10-bar return",
                             "value": diff, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
