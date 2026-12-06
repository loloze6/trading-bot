import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "scaled_rise"
    H = 3
    MIN_CASES = 30

    def _comp_raw(df):
        """Raw value (last_history_value) of the config's component, NaN where not recorded."""
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, str):
                        try:
                            c = json.loads(c)
                        except Exception:
                            c = None
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            out[i] = float(x)
                        except Exception:
                            pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    grid_rows = []      # (coin, day, fwd_ret, forecast)
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _comp_raw(df)
            # fallback where not recorded: the 3-bar return inside the window (sign = sign of the scaled return)
            r3 = np.full(len(df), np.nan)
            if len(df) > H:
                r3[H:] = close[H:] / close[:-H] - 1.0
            sit_val = np.where(np.isfinite(raw), raw, r3)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & np.isfinite(sit_val) & (sit_val > 0) & (fc > 0)
            n_agree += int(agree.sum())

            # grid for the criterion
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for p in range(0, len(df), H):
                if p + H >= len(df):
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                day = ts.iloc[p].floor("D") if pd.notna(ts.iloc[p]) else None
                grid_rows.append((coin, day, c1 / c0 - 1.0, fc[p]))

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "mean excess 3-bar forward return on grid bars with forecast > 0"
    thr = "confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2"
    reading = ("Situation bars are those whose raw scaled 3-day return (last_history_value, or the in-window 3-bar "
               "return where unrecorded) is above 0 with a positive forecast; the coin's mean 3-bar return is taken on "
               "the same non-overlapping grid over all its windows; the day-clustered t uses "
               "SE = sqrt(D/(D-1) * sum over days of the summed deviations squared) / n; the plan's 'fewer than 30 "
               "cases' rule is reported as 'not observable' per the workflow's minimum-count rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} active bars are long bars after a positive scaled "
                           "3-day rise; the plan's situation and side need at least 90 %."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    g = pd.DataFrame(grid_rows, columns=["coin", "day", "ret", "fc"])
    if len(g):
        coin_mean = g.groupby("coin")["ret"].mean()
        g["excess"] = g["ret"] - g["coin"].map(coin_mean)
        cases = g[np.isfinite(g["fc"]) & (g["fc"] > 0) & np.isfinite(g["excess"])].copy()
    else:
        cases = pd.DataFrame(columns=["coin", "day", "ret", "fc", "excess"])

    n = int(len(cases))
    n_days = int(cases["day"].nunique()) if n else 0
    sc = {"agreement": None if agreement is None else float(agreement), "passed": True}

    mean_ex = float(cases["excess"].mean()) if n else None
    t = None
    if n >= 2 and n_days >= 2:
        dev = cases["excess"] - mean_ex
        S = dev.groupby(cases["day"]).sum().to_numpy(dtype=float)
        var = (n_days / (n_days - 1)) * np.sum(S ** 2)
        se = np.sqrt(var) / n
        t = float(mean_ex / se) if se > 0 else None

    slope = None
    if n >= 3 and cases["fc"].nunique() > 1:
        lr = stats.linregress(cases["fc"].to_numpy(dtype=float), cases["excess"].to_numpy(dtype=float))
        slope = float(lr.slope) if np.isfinite(lr.slope) else None
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"non-overlapping cases with a forecast above 0": n, "days with cases": n_days}

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} non-overlapping cases with a forecast above 0, fewer than the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither confirm nor reject is met."
    elif mean_ex > 0 and t >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean excess 3-bar return is above 0 with t >= 2 and the supporting slope is positive."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting slope is not positive, which the plan reads as inconclusive."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess 3-bar return is below 0 with t <= -2 (a giveback after scaled rises)."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2, which the plan reads as inconclusive whatever the slope."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t is None else {"name": "t of the mean, cases summed per day", "value": t},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "OLS slope of excess 3-bar return on forecast (> 0)",
            "value": slope,
            "passed": slope_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
