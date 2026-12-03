import json
import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "wide_day_x_excess_rise"
H = 3


def _raw_component(df):
    """Raw value (last_history_value) of the config's component, NaN where not recorded."""
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, v in enumerate(df["debug_info.components"].to_numpy()):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(COMP_ID)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                val = c.get("last_history_value")
                try:
                    out[i] = float(val) if val is not None else np.nan
                except Exception:
                    out[i] = np.nan
    return out


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            active = np.isfinite(fc) & (fc != 0)
            # situation: wide day x excess 20-day rise above one usual move -> product > 0; side long
            situ = np.isfinite(raw) & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of excess 3-bar forward return on forecast (regime grid bars, pooled)"
    threshold = "confirm: slope > 0 with t >= 2.0 and positive forecast-weighted mean; reject: slope < 0 with t <= -2.0"
    reading = ("Situation bars are those whose recorded raw component value is > 0 (wide day times positive excess "
               "20-day rise), side long; a missing raw value on an active bar counts as disagreement; regime grid bars "
               "are grid bars with regime_trend 'rising' and regime_agitation 'agitated' (forecast 0 included), the "
               "coin's mean 3-bar return is the mean over all its non-overlapping grid returns in all windows, and the "
               "supporting check and its count use regime grid bars with forecast > 0.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the component's raw "
                           "value (wide day x excess 20-day rise) is positive"
                           + ("" if n_active > 0 else " (no active bars at all)") + "."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                coin_rows.append({
                    "coin": coin,
                    "ret": c1 / c0 - 1.0,
                    "fc": fc[t],
                    "in_regime": (rt[t] == "rising") and (ra[t] == "agitated"),
                })
        if coin_rows:
            cmean = float(np.mean([r["ret"] for r in coin_rows]))
            for r in coin_rows:
                r["excess"] = r["ret"] - cmean
            rows.extend(coin_rows)

    g = pd.DataFrame(rows, columns=["coin", "ret", "fc", "in_regime", "excess"])
    reg = g[g["in_regime"].astype(bool)].dropna(subset=["fc", "excess"]) if len(g) else g
    pos = reg[reg["fc"] > 0] if len(reg) else reg
    n_reg = int(len(reg))
    n_pos = int(len(pos))
    counts = {"regime grid bars": n_reg, "grid cases with forecast > 0": n_pos}

    # supporting check
    wmean = None
    if n_pos > 0 and pos["fc"].sum() > 0:
        wmean = float((pos["excess"] * pos["fc"]).sum() / pos["fc"].sum())
    sup_passed = None if wmean is None else bool(wmean > 0)

    # main measure
    slope, tstat = None, None
    if n_reg >= 3 and np.nanstd(reg["fc"].to_numpy(dtype=float)) > 0:
        lr = stats.linregress(reg["fc"].to_numpy(dtype=float), reg["excess"].to_numpy(dtype=float))
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            tstat = float(lr.slope / lr.stderr)

    main = {"name": main_name, "value": slope,
            "statistic": None if tstat is None else {"name": "OLS slope t", "value": tstat},
            "threshold": threshold}
    support = {"name": "forecast-weighted mean excess 3-bar return, forecast > 0",
               "value": wmean, "passed": sup_passed}

    if n_pos < 30 or n_reg < 60:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_pos} grid cases with forecast > 0 (need 30) and "
                   f"{n_reg} regime grid bars (need 60).")
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t cannot be computed (no variation in the forecast), so neither rule is met."
    elif slope > 0 and tstat >= 2.0 and sup_passed:
        status = "confirmed"
        decided = "The slope is positive with t >= 2.0 and the forecast-weighted mean excess return is positive."
    elif slope < 0 and tstat <= -2.0:
        status = "rejected"
        decided = "The slope is negative with t <= -2.0."
    elif tstat >= 2.0:
        status = "inconclusive"
        decided = "t >= 2.0 but the forecast-weighted mean excess return is not positive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2.0 and 2.0."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
