import json
import math

import numpy as np
import pandas as pd
from scipy import stats


def _get_comp(cell, comp_id, key="last_history_value"):
    """Read one component's value from a debug_info.components cell (dict or JSON string)."""
    if cell is None:
        return np.nan
    if isinstance(cell, float) and math.isnan(cell):
        return np.nan
    d = cell
    if isinstance(d, str):
        try:
            d = json.loads(d)
        except Exception:
            return np.nan
    if not isinstance(d, dict):
        return np.nan
    c = d.get(comp_id)
    if not isinstance(c, dict):
        return np.nan
    v = c.get(key)
    try:
        return float(v)
    except Exception:
        return np.nan


def _component_series(df, comp_id):
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    if "debug_info.components" in df.columns:
        return df["debug_info.components"].apply(lambda c: _get_comp(c, comp_id)).astype(float)
    return pd.Series(np.nan, index=df.index)


def measure(bars):
    reading = ("Situation = |r|/s20 >= 1 (from shock_up + shock_down raw values, recomputed from closes "
               "inside the window where not recorded) with a long side, regime excluded from that check; "
               "shock cases = forecast > 0 and regime_trend == 'rising' with a next close in the same window; "
               "the coin's mean daily return is over all its bars in all windows; the reported mean is per case "
               "while its t is the one-sample t of the per-day summed deviations; the slope t is from an OLS "
               "of per-case excess return on forecast; the 100-day minimum is applied as 'not observable'.")

    n_active = 0
    n_agree = 0
    case_rows = []

    for coin, wins in bars.items():
        all_next = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.copy().reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            nxt = close.shift(-1) / close - 1.0
            all_next.append(nxt.dropna())

            # situation: |r| / s20 >= 1
            up = _component_series(df, "shock_up")
            dn = _component_series(df, "shock_down")
            scaled_rec = up + dn
            r = close / close.shift(1) - 1.0
            s = r.rolling(20, min_periods=20).std(ddof=1)
            scaled_px = r.abs() / s.replace(0, np.nan)
            scaled = scaled_rec.where(scaled_rec.notna(), scaled_px)
            situation = scaled >= 1.0 - 1e-9

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation.fillna(False) & (fc > 0)).sum())

            prepared.append((df, fc, nxt))

        if not all_next:
            continue
        cat = pd.concat(all_next)
        coin_mean = float(cat.mean()) if len(cat) else np.nan

        for df, fc, nxt in prepared:
            trend = df["regime_trend"].astype(str) if "regime_trend" in df.columns else pd.Series("", index=df.index)
            mask = (fc > 0) & (trend == "rising") & nxt.notna()
            if not mask.any():
                continue
            ts = pd.to_datetime(df.loc[mask, "timestamp"], utc=True)
            for i, t in zip(df.index[mask], ts):
                case_rows.append({
                    "coin": coin,
                    "day": t.floor("D"),
                    "forecast": float(fc.loc[i]),
                    "excess": float(nxt.loc[i] - coin_mean),
                })

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean next-day return minus coin's mean daily return on rising-regime shock days"
    main_thr = "confirm: mean > 0 with t >= 2 (and slope t >= 2); reject: mean < 0 with t <= -2, or slope t <= -2"
    sup_name = "OLS slope t of excess next-day return on forecast"

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars with |r|/s20 >= 1, "
                           "so the config does not trade the plan's situation on its side."),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "forecast", "excess"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_val = float(cases["excess"].mean()) if n_cases else None
    t_main = None
    if n_days >= 2:
        daily = cases.groupby("day")["excess"].sum()
        sd = daily.std(ddof=1)
        if sd > 0:
            t_main = float(daily.mean() / (sd / math.sqrt(len(daily))))

    t_slope = None
    slope = None
    if n_cases >= 3 and cases["forecast"].nunique() > 1:
        lr = stats.linregress(cases["forecast"].values, cases["excess"].values)
        slope = float(lr.slope)
        if lr.stderr and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    counts = {"distinct days with a shock case": n_days, "shock cases": n_cases}
    sup_pass = (t_slope is not None and t_slope >= 2) if t_slope is not None else None

    out = {
        "situation_check": {"agreement": agreement, "passed": True if n_active == 0 else passed},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": {"name": "t of the mean of per-day summed deviations", "value": t_main} if t_main is not None else None,
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": t_slope, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_days < 100:
        out["status"] = "not observable"
        out["decided_by"] = f"Only {n_days} distinct days with a shock case, below the plan's minimum of 100."
        return out

    if t_main is None or mean_val is None:
        out["status"] = "inconclusive"
        out["decided_by"] = "The main measure's t could not be computed, so neither confirm nor reject is met."
        return out

    reject = (mean_val < 0 and t_main <= -2) or (t_slope is not None and t_slope <= -2)
    confirm_main = mean_val > 0 and t_main >= 2
    if reject:
        out["status"] = "rejected"
        out["decided_by"] = ("Reject rule met: mean excess return < 0 with t <= -2, or the forecast slope's t <= -2.")
    elif confirm_main and t_slope is not None and t_slope >= 2:
        out["status"] = "confirmed"
        out["decided_by"] = "Confirm rule met: mean excess return > 0 with t >= 2 and slope t >= 2."
    elif confirm_main:
        out["status"] = "inconclusive"
        out["decided_by"] = "Main mean confirms (t >= 2) but the slope's t is below 2: inconclusive by the plan."
    else:
        out["status"] = "inconclusive"
        out["decided_by"] = "Main t is between -2 and 2 and no reject condition holds: inconclusive by the plan."
    return out
