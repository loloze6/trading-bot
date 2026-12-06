import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.calm_rise.last_history_value"
    MIN_POS = 100
    MIN_ALL = 300

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. Situation check ----------
    # The idea's situation is a one-day rise in 30-day swing units: raw value > 0, long side.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = _num(df["forecast"]) if "forecast" in df.columns else pd.Series(np.nan, index=df.index)
            close = _num(df["close"])
            # Raw value recomputed from prices, inside this window only, for bars where it is not recorded.
            r = close / close.shift(1) - 1.0
            sd = r.rolling(30, min_periods=30).std(ddof=1)
            raw_px = r / sd
            if RAW in df.columns:
                raw = _num(df[RAW])
                raw = raw.where(raw.notna(), raw_px)
            else:
                raw = raw_px
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of in-regime 5-bar excess return on forecast"
    threshold = "slope t >= 2 (with supporting mean > 0) to confirm; slope t <= -2 to reject"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars on a day whose "
                           "one-day rise in 30-day swing units is positive (the plan's situation and side)"
                           if n_active > 0 else
                           "The forecast is never non-zero, so the config never takes the plan's long position on rising days"),
            "reading": "Situation taken as the component's raw value (day's return over 30-day std) above 0, expected side long; raw value recomputed from closes inside the window where it is not recorded.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = _num(df["close"]).values
            fc = _num(df["forecast"]).values if "forecast" in df.columns else np.full(len(df), np.nan)
            tr = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array(["unknown"] * len(df))
            ag = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else np.array(["unknown"] * len(df))
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append({
                    "coin": coin,
                    "fwd": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "inreg": (tr[i] == "rising") and (ag[i] == "calm"),
                })

    g = pd.DataFrame(rows, columns=["coin", "fwd", "fc", "inreg"])
    if len(g):
        coin_mean = g.groupby("coin")["fwd"].mean()
        g["excess"] = g["fwd"] - g["coin"].map(coin_mean)
    else:
        g["excess"] = []

    reg = g[g["inreg"].astype(bool)].dropna(subset=["excess", "fc"]) if len(g) else g
    n_all = int(len(reg))
    pos = reg[reg["fc"] > 0]
    n_pos = int(len(pos))

    slope = None
    t = None
    if n_all >= 3 and np.nanstd(reg["fc"].values) > 0:
        lr = stats.linregress(reg["fc"].values.astype(float), reg["excess"].values.astype(float))
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and np.isfinite(lr.stderr) and lr.stderr > 0 else None

    sup_mean = float(pos["excess"].mean()) if n_pos > 0 else None
    sup_pass = (sup_mean > 0) if sup_mean is not None else None

    counts = {
        "grid cases with forecast > 0": n_pos,
        "in-regime grid cases": n_all,
    }

    if n_pos < MIN_POS or n_all < MIN_ALL:
        status = "not observable"
        if n_pos < MIN_POS:
            decided = f"Fewer than {MIN_POS} in-regime grid cases with forecast > 0 ({n_pos})."
        else:
            decided = f"Fewer than {MIN_ALL} in-regime grid cases in all ({n_all})."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more, the mean excess return on forecast > 0 grid bars is above 0, with at least 100 such cases."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 100 grid cases with forecast > 0."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return on forecast > 0 grid bars is 0 or below."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 5-bar return on grid bars with forecast > 0",
            "value": sup_mean,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("The coin's mean 5-bar return is taken over all its non-overlapping grid cells in all windows (any regime), "
                    "and both the 100 forecast>0 cases and the parenthetical 300 in-regime cases are applied as minimum counts."),
    }
