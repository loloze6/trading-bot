import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.rise_range.last_history_value"

    # ---------- 1. Situation check: an up day with a positive rise x range product, bet short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
            prev = close.shift(1)
            up_known = prev.notna() & close.notna()
            up_day = close > prev
            # on a window's first bar the previous close is not in the record: rely on the raw value alone
            up_ok = np.where(up_known, up_day, True)
            situation = (raw > 0).fillna(False).values & up_ok
            active = (fc.notna() & (fc != 0)).values
            agree = active & situation & (fc < 0).fillna(False).values
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean of position x (next-day return - coin mean daily return) over regime short cases, day-summed"
    main_thr = "t >= 2 confirms (with negative slope); t <= -2 rejects; otherwise inconclusive; at least 30 case days"
    sup_name = "slope of (next-day return - coin mean) on |forecast| over cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are up days with a positive "
                           "rise-times-range value carrying a short forecast"
                           if n_active > 0 else "No bar has a non-zero forecast, so the config never bets the plan's situation"),
            "reading": "The situation is an up day (close above the previous close in the window, or the raw value alone on a window's first bar) with a positive raw component value, expected side short; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin's mean daily return over all its windows together
        all_r = []
        frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            r_next = close.shift(-1) / close - 1.0
            all_r.append(r_next.dropna().values)
            frames.append((d, r_next))
        if not all_r:
            continue
        cat = np.concatenate(all_r)
        if len(cat) == 0:
            continue
        mu = float(np.mean(cat))
        for d, r_next in frames:
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            pos = pd.to_numeric(d["postRebalance_current_allocation"], errors="coerce")
            in_reg = (d["regime_trend"].astype(str) == "falling") & (d["regime_agitation"].astype(str) == "agitated")
            case = in_reg & (fc < 0) & r_next.notna() & pos.notna()
            sub = d.loc[case]
            if len(sub) == 0:
                continue
            ex = r_next[case] - mu
            day = pd.to_datetime(sub["timestamp"], utc=True).dt.floor("D")
            rows.append(pd.DataFrame({
                "day": day.values,
                "val": (pos[case] * ex).values,
                "excess": ex.values,
                "absf": fc[case].abs().values,
            }))

    if rows:
        cases = pd.concat(rows, ignore_index=True)
    else:
        cases = pd.DataFrame(columns=["day", "val", "excess", "absf"])

    n_cases = int(len(cases))
    per_day = cases.groupby("day")["val"].sum() if n_cases else pd.Series(dtype=float)
    n_days = int(len(per_day))

    mean_val = float(per_day.mean()) if n_days > 0 else None
    t_val = None
    if n_days > 1:
        sd = float(per_day.std(ddof=1))
        if sd > 0:
            t_val = float(mean_val / (sd / np.sqrt(n_days)))

    slope = None
    if n_cases >= 2 and cases["absf"].astype(float).nunique() > 1:
        lr = stats.linregress(cases["absf"].astype(float).values, cases["excess"].astype(float).values)
        slope = float(lr.slope)
    slope_pass = (slope < 0) if slope is not None else None

    counts = {"case days": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} case days across all coins and windows, below the plan's minimum of 30."
    elif t_val is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed (no spread across case days), which meets neither the confirm nor the reject rule."
    elif t_val >= 2 and slope_pass:
        status = "confirmed"
        decided = "The main measure's t is 2 or more and the supporting slope is below 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less: the short loses against the coin's drift after large, wide up days."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The main measure's t is 2 or more but the supporting slope is 0 or above (or not computable), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The main measure's t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": ({"name": "t of the mean over case days", "value": t_val} if t_val is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are bars with regime_trend 'falling' and regime_agitation 'agitated' and forecast below 0 that have a next close in the same window; "
                    "the coin's mean daily return is the mean of all its in-window next-day returns over all windows; case days are UTC calendar days with values summed across coins; "
                    "the supporting regression is run per case (not per day); fewer than 30 case days is reported as 'not observable' per the workflow's minimum-count rule."),
    }
