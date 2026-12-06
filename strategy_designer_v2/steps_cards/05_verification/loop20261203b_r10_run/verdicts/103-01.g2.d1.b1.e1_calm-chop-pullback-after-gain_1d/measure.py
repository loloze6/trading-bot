import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    LOOK = 20

    def _num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        return pd.Series(np.nan, index=df.index)

    # ---------- 1. Situation check (Fidelity: 20-day return > 0, long side) ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = _num(df, "close")
            fc = _num(df, "forecast")
            ret20 = close / close.shift(LOOK) - 1.0
            active = fc.notna() & (fc != 0) & ret20.notna()
            n_active += int(active.sum())
            n_agree += int((active & (ret20 > 0) & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = (
        "The situation check and the sample use close[t]/close[t-20]-1 > 0 computed inside each window, so a window's first 20 bars "
        "(no close 20 bars back in the window) are left out; the grid is positions 0,3,6,... of each window with the 3-bar return "
        "inside the window; the coin's mean 3-day return is over all its windows' grid bars; the supporting check is read on all "
        "grid bars with forecast > 0; the plan's minimum counts (60 situation grid bars, 30 with forecast > 0) are applied as "
        "minimum counts giving 'not observable'."
    )

    main_name = "t of the pooled slope of excess 3-day forward return on forecast, situation grid bars"
    threshold = "confirm if slope t >= 2 with positive supporting check; reject if slope t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": (
                "Fewer than 90% of the active bars are bars with a positive 20-day return and a long forecast "
                "(the Fidelity situation and side), so the config does not do what the plan states."
                if n_active > 0 else
                "No active bar with a computable 20-day return: the forecast never acts in the plan's situation."
            ),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = _num(df, "close")
            fc = _num(df, "forecast")
            ret20 = close / close.shift(LOOK) - 1.0
            fwd = close.shift(-H) / close - 1.0
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                f = fwd.iloc[i]
                if not np.isfinite(f):
                    continue
                rows.append({
                    "coin": coin,
                    "fwd": float(f),
                    "fc": float(fc.iloc[i]) if pd.notna(fc.iloc[i]) else np.nan,
                    "ret20": float(ret20.iloc[i]) if pd.notna(ret20.iloc[i]) else np.nan,
                    "trend": df["regime_trend"].iloc[i] if "regime_trend" in df.columns else None,
                    "agit": df["regime_agitation"].iloc[i] if "regime_agitation" in df.columns else None,
                })

    g = pd.DataFrame(rows, columns=["coin", "fwd", "fc", "ret20", "trend", "agit"])
    if len(g):
        coin_mean = g.groupby("coin")["fwd"].mean()
        g["excess"] = g["fwd"] - g["coin"].map(coin_mean)
    else:
        g["excess"] = []

    sit = g[(g["trend"] == "choppy") & (g["agit"] == "calm") & (g["ret20"] > 0) & g["fc"].notna()]
    n_sit = int(len(sit))
    n_sit_pos = int((sit["fc"] > 0).sum())

    pos = g[g["fc"] > 0]
    sw = float(pos["fc"].sum()) if len(pos) else 0.0
    check_val = float((pos["excess"] * pos["fc"]).sum() / sw) if sw > 0 else None
    check_pass = None if check_val is None else bool(check_val > 0)

    counts = {
        "situation grid bars": n_sit,
        "situation grid bars with forecast > 0": n_sit_pos,
        "grid bars with forecast > 0 (supporting check)": int(len(pos)),
    }

    slope = None
    tval = None
    if n_sit >= 3 and sit["fc"].nunique() > 1:
        lr = stats.linregress(sit["fc"].values, sit["excess"].values)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            tval = float(lr.slope / lr.stderr)

    main = {
        "name": main_name,
        "value": slope,
        "statistic": None if tval is None else {"name": "t of OLS slope (pooled, n=%d)" % n_sit, "value": tval},
        "threshold": threshold,
    }
    supp = {
        "name": "forecast-weighted mean excess 3-day return, grid bars with forecast > 0",
        "value": check_val,
        "passed": check_pass,
    }

    if n_sit < 60 or n_sit_pos < 30:
        status = "not observable"
        decided = ("Minimum count not reached: %d situation grid bars (need 60) and %d with forecast > 0 (need 30)."
                   % (n_sit, n_sit_pos))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope t could not be computed (no variation in the forecast), so neither confirm nor reject is met."
    elif tval >= 2 and check_pass:
        status = "confirmed"
        decided = "Confirm rule: slope t >= 2 and the forecast-weighted mean excess return is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "Reject rule: slope t <= -2."
    elif tval >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: slope t >= 2 but the supporting check is at or below 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: slope t between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
