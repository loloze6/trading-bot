import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 4
    RAW = "debug_info.components.quiet_reversal.last_history_value"

    # ---------- 1. Situation check: a 4-bar fall, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(d)
            ret4 = np.full(n, np.nan)
            if n > H:
                ret4[H:] = close[H:] / close[:-H] - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(n, np.nan)
            # Situation from the prices (4-bar return below 0); where the window's first bars
            # leave no 4-bar return, from the raw component's sign (positive after a fall).
            situ = np.where(np.isfinite(ret4), ret4 < 0,
                            np.where(np.isfinite(raw), raw > 0, False))
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of excess 4-bar return on forecast, non-overlapping grid, coins pooled"
    threshold = "confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2"
    supp_name = "forecast-weighted mean excess 4-bar return on cells with forecast > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars after a "
                           "4-bar fall, as the Fidelity's situation and side require."
                           if n_active > 0 else "No bar has a non-zero forecast."),
            "reading": "The situation is a negative 4-bar close-to-close return inside the window "
                       "(the raw component's sign on the window's first 4 bars), on the long side.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(d)
            for i in range(0, n - H, H):
                r = close[i + H] / close[i] - 1.0
                if np.isfinite(r):
                    rows.append((coin, r, fc[i]))

    if not rows:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": supp_name, "value": None, "passed": None},
            "counts": {"grid cells with a forecast above 0": 0},
            "decided_by": "Fewer than 500 grid cells with a forecast above 0.",
            "reading": "none",
        }

    g = pd.DataFrame(rows, columns=["coin", "ret", "fc"])
    g["coin_mean"] = g.groupby("coin")["ret"].transform("mean")
    g["excess"] = g["ret"] - g["coin_mean"]
    gv = g[np.isfinite(g["fc"]) & np.isfinite(g["excess"])]

    pos = gv[gv["fc"] > 0]
    n_pos = int(len(pos))
    n_cells = int(len(gv))

    supp_val = None
    supp_pass = None
    if n_pos > 0 and pos["fc"].sum() > 0:
        supp_val = float((pos["excess"] * pos["fc"]).sum() / pos["fc"].sum())
        supp_pass = bool(supp_val > 0)

    slope = None
    tval = None
    if n_cells >= 3 and gv["fc"].nunique() > 1:
        lr = stats.linregress(gv["fc"].to_numpy(float), gv["excess"].to_numpy(float))
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    counts = {"grid cells with a forecast above 0": n_pos, "grid cells": n_cells}
    reading = ("The grid is positions 0, 4, 8, ... of each window with a 4-bar return inside the window; "
               "the coin's mean is the mean 4-bar return over all its grid cells in all windows; the slope's t "
               "is the OLS (with intercept) t over all grid cells, forecast 0 included; the plan's minimum of "
               "500 cells is applied as 'not observable'.")

    if n_pos < 500:
        status = "not observable"
        decided = "Fewer than 500 grid cells with a forecast above 0 (the plan's minimum)."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed, which meets neither the confirm nor the reject rule."
    elif slope > 0 and tval >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the forecast-weighted mean excess return on cells with forecast > 0 is above 0."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": supp_name, "value": supp_val, "passed": supp_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
