import json
import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "strength_at_high"
RAW_COL = "debug_info.components.%s.last_history_value" % COMP_ID
HORIZON = 5
RET_PERIOD = 20
MIN_CASES = 30


def _raw_from_components_cell(cell):
    """Read the component's last_history_value from a nested debug_info.components cell."""
    if cell is None:
        return np.nan
    if isinstance(cell, float) and np.isnan(cell):
        return np.nan
    obj = cell
    if isinstance(cell, str):
        try:
            obj = json.loads(cell)
        except Exception:
            return np.nan
    if not isinstance(obj, dict):
        return np.nan
    comp = obj.get(COMP_ID)
    if not isinstance(comp, dict):
        return np.nan
    v = comp.get("last_history_value")
    try:
        return float(v)
    except (TypeError, ValueError):
        return np.nan


def _raw_values(df):
    """The component's raw value per bar: the recorded value where present, else NaN."""
    if RAW_COL in df.columns:
        raw = pd.to_numeric(df[RAW_COL], errors="coerce")
    elif "debug_info.components" in df.columns:
        raw = df["debug_info.components"].apply(_raw_from_components_cell).astype(float)
    else:
        raw = pd.Series(np.nan, index=df.index, dtype=float)
    return raw.reset_index(drop=True)


def measure(bars):
    # ---------------- 1. Situation check ----------------
    # Situation (adapted): 20-day gain x convex nearness to the 30-day closing high, which is > 0
    # exactly when the 20-day gain is > 0 (the nearness factor is always positive); side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            raw = _raw_values(d)
            # Where the component is not recorded, recompute the 20-day gain from prices inside the window.
            gain = close / close.shift(RET_PERIOD) - 1.0
            situation_val = raw.where(raw.notna(), gain)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & (situation_val > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean 5-bar forward return minus the coin's normal 5-bar drift, on cases"
    threshold = "confirm: mean > 0 with t >= 2, Spearman > 0, >= 30 cases; reject: mean < 0 with t <= -2, >= 30 cases"
    reading = ("Situation bars are those where the recorded raw component (or, where missing, the 20-day gain from closes) "
               "is > 0 on the long side; the drift is the coin's mean 5-bar return over the 5-bar grid of all its windows; "
               "cases are grid bars with forecast > 0, regime_trend 'choppy' and regime_agitation 'agitated' and a 5-bar return "
               "inside the window; the t sums the cases' deviations per UTC day (t = mean / (sqrt(sum of squared day sums) / n)).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars with a positive 20-day gain "
                           "x nearness (agreement %s), so the config does not do what the Fidelity's situation says."
                           % ("n/a: no active bars" if agreement is None else "%.3f" % agreement)),
            "reading": reading,
        }

    # ---------------- 2. Criterion ----------------
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, HORIZON):
                if i + HORIZON >= n:
                    break
                c0, c1 = close[i], close[i + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0 and rt[i] == "choppy" and ra[i] == "agitated":
                    day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                    coin_cases.append((day, float(fc[i]), r))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for day, f, r in coin_cases:
            case_rows.append({"day": day, "forecast": f, "excess": r - drift})

    n_cases = len(case_rows)
    cases = pd.DataFrame(case_rows, columns=["day", "forecast", "excess"])
    n_days = int(cases["day"].nunique()) if n_cases > 0 else 0

    mean_ex = float(cases["excess"].mean()) if n_cases > 0 else None
    t_val = None
    rho = None
    if n_cases >= 2:
        dev = cases["excess"] - mean_ex
        day_key = cases["day"].astype(str)
        day_sums = dev.groupby(day_key).sum()
        se = np.sqrt(float((day_sums ** 2).sum())) / n_cases
        if se > 0:
            t_val = float(mean_ex / se)
        if cases["forecast"].nunique() > 1 and cases["excess"].nunique() > 1:
            rho_v = stats.spearmanr(cases["forecast"].values, cases["excess"].values).correlation
            rho = None if rho_v is None or not np.isfinite(rho_v) else float(rho_v)

    rho_pass = None if rho is None else bool(rho > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 30 non-overlapping cases (%d), the plan's minimum count, so the data could not show the idea." % n_cases
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean cannot be computed (zero standard error), so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_val >= 2 and rho_pass is True:
        status = "confirmed"
        decided = "The mean excess return is positive with t >= 2, the Spearman correlation is above 0, over at least 30 cases."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean excess return is negative with t <= -2 over at least 30 cases: the strength is given back."
    elif mean_ex > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "A confirm-strength mean (positive, t >= 2) with a Spearman correlation at or below 0 (or undefined) is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess return lies between -2 and 2, so the plan's rule is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day taken together", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "Spearman(forecast, excess return) > 0", "value": rho, "passed": rho_pass},
        "counts": {"cases": int(n_cases), "days": n_days},
        "decided_by": decided,
        "reading": reading,
    }
