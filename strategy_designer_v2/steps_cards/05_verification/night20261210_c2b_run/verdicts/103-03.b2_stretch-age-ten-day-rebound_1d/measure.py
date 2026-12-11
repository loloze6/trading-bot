import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "stretch_age"
    H = 10
    MIN_CASES = 40

    def _comp_raw(df):
        """Raw value (last_history_value) of the stretch_age component, NaN where not recorded."""
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].tolist()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        out[i] = np.nan
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _comp_raw(df)
            active = np.isfinite(fc) & (fc != 0)
            # situation: inside the stretch with age >= 20 (raw = min(ages) - 19 >= 1 > 0); side: long
            situ = np.isfinite(raw) & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "slope of 10-bar excess return (vs coin mean 10-bar return) on forecast, grid bars with forecast > 0, cases of one day pooled"
    threshold = "confirm: slope t >= 2 and book beats holding; reject: slope t <= -2; fewer than 40 independent 10-bar cases: not observable"
    reading = ("Situation = bars where the recorded stretch_age raw value is > 0 (close below the 200-day mean and high swing for at least 20 days), "
               "long side; cases of one day pooled by averaging forecast and excess return per calendar day and regressing the day means (OLS t), "
               "the independent cases being those days; the book's coin-day return is postRebalance_total_value[t+1]/postRebalance_total_value[t]-1 "
               "on regime days (regime_trend falling and regime_agitation agitated), holding is close[t+1]/close[t]-1 on the same coin-days.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars inside the stretch (stretch_age raw value > 0) the plan's Fidelity names.",
            "reading": reading,
        }

    # ---------- 2. main measure ----------
    cases = []  # (day, coin, forecast, ret)
    coin_grid_rets = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                allr.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    cases.append((ts.iloc[i].floor("D"), coin, float(fc[i]), r))
        coin_grid_rets[coin] = float(np.mean(allr)) if allr else np.nan

    slope = None
    t_val = None
    n_cases = len(cases)
    n_days = 0
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "coin", "fc", "r"])
        cdf["mu"] = cdf["coin"].map(coin_grid_rets)
        cdf["y"] = cdf["r"] - cdf["mu"]
        cdf = cdf.dropna(subset=["fc", "y"])
        n_cases = int(len(cdf))
        g = cdf.groupby("day").agg(fc=("fc", "mean"), y=("y", "mean"))
        n_days = int(len(g))
        if n_days >= 3 and np.std(g["fc"].to_numpy()) > 0:
            lr = stats.linregress(g["fc"].to_numpy(dtype=float), g["y"].to_numpy(dtype=float))
            slope = float(lr.slope)
            t_val = float(lr.slope / lr.stderr) if lr.stderr and np.isfinite(lr.stderr) and lr.stderr > 0 else None

    # ---------- supporting check ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            val = pd.to_numeric(df["postRebalance_total_value"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            reg = (df["regime_trend"].astype(str).str.lower().to_numpy() == "falling") & \
                  (df["regime_agitation"].astype(str).str.lower().to_numpy() == "agitated")
            for i in range(len(df) - 1):
                if not reg[i]:
                    continue
                if not (np.isfinite(val[i]) and np.isfinite(val[i + 1]) and val[i] > 0
                        and np.isfinite(close[i]) and np.isfinite(close[i + 1]) and close[i] > 0):
                    continue
                rows.append((ts.iloc[i].floor("D"), val[i + 1] / val[i] - 1.0, close[i + 1] / close[i] - 1.0))
    sup_value = None
    sup_pass = None
    n_regime_days = 0
    if rows:
        sdf = pd.DataFrame(rows, columns=["day", "book", "hold"])
        d = sdf.groupby("day")[["book", "hold"]].mean()
        n_regime_days = int(len(d))
        sup_value = float(d["book"].mean() - d["hold"].mean())
        sup_pass = bool(sup_value > 0)

    counts = {"independent 10-bar cases (days, cases of one day pooled)": int(n_days),
              "10-bar cases (coin-bars)": int(n_cases),
              "regime days of the book": int(n_regime_days)}

    if n_days < MIN_CASES or t_val is None:
        status = "not observable"
        decided = "Fewer than 40 independent 10-bar cases (%d days with forecast > 0 on the grid), so the slope cannot be read." % n_days
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is >= 2 and the book's mean daily return on its regime days exceeds holding the same coin-days."
    elif t_val <= -2:
        status = "rejected"
        decided = "The slope's t is <= -2: older stretches give smaller excess rises than younger ones."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The slope's t is >= 2 but the book does not beat holding on its regime days."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": None if t_val is None else {"name": "OLS slope t (day-pooled cases)", "value": t_val},
                         "threshold": threshold},
        "supporting_check": {"name": "book mean daily return minus holding, regime days",
                             "value": sup_value, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
