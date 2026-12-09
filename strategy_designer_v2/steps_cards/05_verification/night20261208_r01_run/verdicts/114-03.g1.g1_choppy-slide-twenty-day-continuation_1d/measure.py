import json
import numpy as np
import pandas as pd
from scipy import stats


def _component_raw(df, comp_id="fall20"):
    """Raw value (last_history_value) of a strategy component, NaN where not recorded."""
    n = len(df)
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(n, np.nan)
    if "debug_info.components" in df.columns:
        col = df["debug_info.components"].tolist()
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val)
                    except (TypeError, ValueError):
                        pass
    return out


def measure(bars):
    H = 10
    PERIOD = 20

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            prepared[(coin, w)] = df
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _component_raw(df, "fall20")
            # where the component is not recorded, recompute the 20-bar return from prices (inside the window)
            recomputed = np.full(len(df), np.nan)
            if len(df) > PERIOD:
                recomputed[PERIOD:] = close[PERIOD:] / close[:-PERIOD] - 1.0
            raw = np.where(np.isnan(raw), recomputed, raw)
            active = np.isfinite(fc) & (fc != 0)
            situation = np.isfinite(raw) & (raw < 0)
            agree = active & situation & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean of position held x (10-bar forward return minus coin's mean 10-bar return), short grid cases"
    main_thr = "confirm: mean > 0 with t >= 2 (and correlation > 0); reject: mean < 0 with t <= -2"
    reading = ("Position held is postRebalance_current_allocation on grid bars with forecast < 0; the coin's mean "
               "10-bar return is the mean of its non-overlapping grid returns over all its windows; the t clusters "
               "cases by UTC day (deviations summed per day); fewer than 30 distinct days is reported as "
               "'not observable' per the minimum-count rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are bars with a negative 20-bar return "
                           "and a short forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # grid returns per coin, and coin drift over all windows
    grid_rows = []
    coin_grid_returns = {}
    for (coin, w), df in prepared.items():
        close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
        pos = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").to_numpy(dtype=float)
        ts = pd.to_datetime(df["timestamp"], utc=True)
        n = len(df)
        for i in range(0, n, H):
            if i + H >= n:
                break
            r = close[i + H] / close[i] - 1.0
            if not np.isfinite(r):
                continue
            coin_grid_returns.setdefault(coin, []).append(r)
            grid_rows.append({
                "coin": coin, "day": ts.iloc[i].floor("D"),
                "fret": r, "forecast": fc[i], "pos": pos[i],
            })

    drift = {c: float(np.mean(v)) for c, v in coin_grid_returns.items() if len(v) > 0}
    g = pd.DataFrame(grid_rows)
    if len(g):
        g["excess"] = g["fret"] - g["coin"].map(drift)
        cases = g[(g["forecast"] < 0)].dropna(subset=["excess", "pos", "forecast"]).copy()
    else:
        cases = pd.DataFrame(columns=["coin", "day", "fret", "forecast", "pos", "excess"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"independent grid cases (distinct days) in a position": n_days, "grid cases": n_cases}

    mean_v = None
    t_v = None
    corr = None
    if n_cases > 0:
        cases["val"] = cases["pos"] * cases["excess"]
        mean_v = float(cases["val"].mean())
        dev = cases["val"] - mean_v
        day_dev = dev.groupby(cases["day"]).sum().to_numpy(dtype=float)
        if n_days > 1:
            var = (n_days / (n_days - 1)) * float(np.sum(day_dev ** 2)) / (n_cases ** 2)
            se = np.sqrt(var)
            t_v = float(mean_v / se) if se > 0 else None
        if n_cases > 2 and cases["forecast"].std() > 0 and cases["excess"].std() > 0:
            corr = float(stats.pearsonr(cases["forecast"].to_numpy(float),
                                        cases["excess"].to_numpy(float))[0])

    check_pass = (corr is not None and corr > 0) if corr is not None else None
    main = {"name": main_name, "value": mean_v,
            "statistic": {"name": "t of the mean, cases of one day summed", "value": t_v} if t_v is not None else None,
            "threshold": main_thr}
    support = {"name": "correlation of forecast with 10-bar forward excess return", "value": corr,
               "passed": check_pass}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent grid cases (distinct days) in a position, below the plan's minimum of 30."
    elif mean_v is not None and t_v is not None and mean_v > 0 and t_v >= 2 and check_pass:
        status = "confirmed"
        decided = "The main measure's mean is above 0 with t >= 2 and the supporting correlation is above 0."
    elif mean_v is not None and t_v is not None and mean_v < 0 and t_v <= -2:
        status = "rejected"
        decided = "The main measure's mean is below 0 with t <= -2: shorts after larger falls lose against the coin's drift."
    else:
        status = "inconclusive"
        if mean_v is not None and t_v is not None and mean_v > 0 and t_v >= 2:
            decided = "The main measure passes but the supporting correlation is not above 0, which the plan calls inconclusive."
        else:
            decided = "The t lies between -2 and 2 (or is undefined), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
