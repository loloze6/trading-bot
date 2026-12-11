import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.rise.last_history_value"
    EPS = 1e-12

    def _ts(s):
        if pd.api.types.is_numeric_dtype(s):
            m = float(np.nanmax(np.abs(s.values))) if len(s) else 0.0
            unit = "ms" if m > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- collect per-coin, per-window data (never across windows) ----------
    case_rows = []
    active_total = 0
    active_agree = 0

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        frames = []
        for w in sorted(wins.keys(), key=lambda x: (len(str(x)), str(x))):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.copy().reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            ret1 = close.pct_change()
            fwd = close.shift(-1) / close - 1.0  # next-day return, same window only
            # raw component: recorded value, else recomputed from prices in this window
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            vol = ret1.rolling(30, min_periods=30).std(ddof=1)
            recomputed = ret1 / vol.replace(0.0, np.nan)
            raw = raw.where(raw.notna(), recomputed)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            out = pd.DataFrame({
                "ts": _ts(df["timestamp"]),
                "forecast": fc,
                "raw": raw,
                "ret1": ret1,
                "fwd": fwd,
            })
            frames.append(out)
        if not frames:
            continue
        allc = pd.concat(frames, ignore_index=True)

        # situation check: active bars must be ordinary rises (0 < rise <= 1 swing), short side
        act = allc[allc["forecast"] != 0]
        active_total += len(act)
        situ = (act["raw"] > 0) & (act["raw"] <= 1.0 + EPS) & (act["forecast"] < 0)
        active_agree += int(situ.sum())

        # coin's normal daily drift: mean 1-bar return over all its windows (1-bar grid = every bar)
        drift = float(allc["ret1"].dropna().mean()) if allc["ret1"].notna().any() else np.nan

        cases = allc[(allc["forecast"] < 0) & allc["fwd"].notna()].copy()
        if len(cases) and np.isfinite(drift):
            cases["unusual"] = -(cases["fwd"] - drift)  # short direction
            cases["absf"] = cases["forecast"].abs()
            cases["day"] = cases["ts"].dt.floor("D")
            cases["coin"] = coin
            case_rows.append(cases[["coin", "day", "unusual", "absf"]])

    main_name = "mean next-day unusual move of short-forecast bars, short direction (drift removed)"
    main_thr = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 100 cases on at least 60 days"
    sup_name = "OLS slope of next-day unusual move (short direction) on |forecast|"
    reading = ("A case is every bar with forecast < 0 that has a next close in its window (the plan's 'bar with a short "
               "forecast' on the 1-bar grid, with no extra regime filter since the forecast is already regime-gated); "
               "the drift is the coin's mean 1-bar return over all its windows; t uses a day-clustered standard error "
               "(deviations summed per UTC day, with G/(G-1) correction); the slope is positive when strictly > 0.")

    # ---------- situation check ----------
    if active_total == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": {"cases": 0, "days with a case": 0},
            "decided_by": "No bar has a non-zero forecast, so fewer than 100 cases and 60 days: the minimum counts are not reached.",
            "reading": reading,
        }
    agreement = active_agree / active_total
    if agreement < 0.90:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(active_total)},
            "decided_by": ("Fewer than 90% of active bars are ordinary rises (0 < rise <= 1 swing) held short, "
                           "as the plan's situation and side require."),
            "reading": reading,
        }

    # ---------- criterion ----------
    if case_rows:
        C = pd.concat(case_rows, ignore_index=True)
        C = C[np.isfinite(C["unusual"]) & np.isfinite(C["absf"])]
    else:
        C = pd.DataFrame(columns=["coin", "day", "unusual", "absf"])

    n = int(len(C))
    n_days = int(C["day"].nunique()) if n else 0
    counts = {"cases": n, "days with a case": n_days}

    mean_u = float(C["unusual"].mean()) if n else None
    t_val = None
    if n >= 2 and n_days >= 2:
        d = C["unusual"] - C["unusual"].mean()
        S = d.groupby(C["day"]).sum()
        G = len(S)
        var = (G / (G - 1)) * float((S ** 2).sum()) / (n ** 2)
        if var > 0:
            t_val = float(mean_u / np.sqrt(var))

    slope = None
    if n >= 3 and C["absf"].nunique() > 1:
        slope = float(stats.linregress(C["absf"].astype(float), C["unusual"].astype(float)).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    stat = {"name": "t of the mean, cases of one day summed into one", "value": t_val} if t_val is not None else None
    sit = {"agreement": float(agreement), "passed": True}
    mm = {"name": main_name, "value": mean_u, "statistic": stat, "threshold": main_thr}
    sc = {"name": sup_name, "value": slope, "passed": slope_pass}

    if n < 100 or n_days < 60:
        missing = []
        if n < 100:
            missing.append(f"{n} cases < 100")
        if n_days < 60:
            missing.append(f"{n_days} days with a case < 60")
        return {"status": "not observable", "situation_check": sit, "main_measure": mm,
                "supporting_check": sc, "counts": counts,
                "decided_by": "Minimum count not reached: " + "; ".join(missing) + ".",
                "reading": reading}

    if t_val is not None and mean_u > 0 and t_val >= 2:
        if slope_pass:
            status = "confirmed"
            dec = "Mean short-direction unusual move above 0 with t >= 2 over >= 100 cases on >= 60 days, and the slope is positive."
        else:
            status = "inconclusive"
            dec = "Confirming mean (above 0, t >= 2) but the slope on |forecast| is not positive: inconclusive."
    elif t_val is not None and mean_u < 0 and t_val <= -2:
        status = "rejected"
        dec = "Mean short-direction unusual move below 0 with t <= -2 over >= 100 cases on >= 60 days: ordinary rises continue."
    else:
        status = "inconclusive"
        dec = "The t lies between -2 and 2 (or cannot be computed): inconclusive."

    return {"status": status, "situation_check": sit, "main_measure": mm,
            "supporting_check": sc, "counts": counts, "decided_by": dec, "reading": reading}
