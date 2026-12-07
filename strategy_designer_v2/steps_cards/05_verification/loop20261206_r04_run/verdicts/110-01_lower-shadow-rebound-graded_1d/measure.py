import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.lower_wick.last_history_value"
    PPV = "debug_info.components.lower_wick.post_pipeline_value"

    # ---------- 1. Situation check: a day with a lower shadow, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            o = pd.to_numeric(df["open"], errors="coerce").to_numpy()
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            lo = pd.to_numeric(df["low"], errors="coerce").to_numpy()
            price_shadow = np.minimum(o, c) - lo
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy()
            else:
                raw = np.full(len(df), np.nan)
            # raw value where recorded, else the shadow recomputed from prices
            shadow = np.where(np.isfinite(raw), raw, price_shadow)
            situation = np.isfinite(shadow) & (shadow > 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    if n_active == 0:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": 0},
            "decided_by": "The forecast is never non-zero, so the test never takes the plan's long position on a lower-shadow day.",
            "reading": "The situation is a bar with a lower shadow above 0 (raw lower_wick value, or min(open, close) - low where not recorded), the falling agitated regime being left to the regime columns; the expected side is long.",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars with a lower shadow, as the plan's Fidelity requires.",
            "reading": "The situation is a bar with a lower shadow above 0 (raw lower_wick value, or min(open, close) - low where not recorded), the falling agitated regime being left to the regime columns; the expected side is long.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(df)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            ppv = (pd.to_numeric(df[PPV], errors="coerce").to_numpy()
                   if PPV in df.columns else np.full(n, np.nan))
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                coin_all_rets.append(r)
                if tr[i] == "falling" and ag[i] == "agitated" and np.isfinite(ppv[i]):
                    coin_cases.append((ts.iloc[i].normalize(), r, float(ppv[i])))
        if len(coin_all_rets) == 0:
            continue
        drift = float(np.mean(coin_all_rets))
        for d, r, f in coin_cases:
            rows.append({"date": d, "excess": r - drift, "fc": f})

    reading = ("The situation is a bar with a lower shadow above 0 with a long forecast (regime left to the regime columns); "
               "cases are grid bars (positions 0, 3, 6, ... of each window) in falling agitated regime with a recorded post_pipeline_value, "
               "the coin's drift is its mean 3-bar return on the same grid over all its windows, cases of one date are averaged (excess and forecast), "
               "and the thirds are the lowest and highest floor(n/3) dated cases by averaged forecast.")

    threshold = "confirm if slope t >= 2 with top-minus-bottom third > 0; reject if t <= -2; at least 100 dated cases"

    if len(rows) == 0:
        n_dates = 0
        cases = pd.DataFrame(columns=["excess", "fc"])
    else:
        cases = pd.DataFrame(rows).groupby("date")[["excess", "fc"]].mean().reset_index()
        n_dates = int(len(cases))

    n_raw_cases = int(len(rows))
    counts = {"independent dated cases in the regime": n_dates, "coin cases before date averaging": n_raw_cases}

    if n_dates < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": "t of the slope of excess 3-bar return on forecast", "value": None,
                             "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_dates} independent dated cases in the falling agitated regime, fewer than the plan's minimum of 100.",
            "reading": reading,
        }

    x = cases["fc"].to_numpy(dtype=float)
    y = cases["excess"].to_numpy(dtype=float)
    if np.ptp(x) == 0:
        slope, t = float("nan"), float("nan")
    else:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr > 0 else float("nan")

    order = np.argsort(x, kind="mergesort")
    k = n_dates // 3
    bottom = y[order[:k]]
    top = y[order[n_dates - k:]]
    diff = float(np.mean(top) - np.mean(bottom)) if k > 0 else float("nan")
    supp_pass = bool(np.isfinite(diff) and diff > 0)

    if np.isfinite(t) and t >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third minus bottom-third excess return is above 0 (confirm rule)."
    elif np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: longer shadows are followed by smaller 3-day returns than the coin's drift (reject rule)."
    elif np.isfinite(t) and t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-minus-bottom third difference is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "t of the slope of excess 3-bar return on forecast",
            "value": t if np.isfinite(t) else None,
            "statistic": {"name": "OLS slope t", "value": t if np.isfinite(t) else None},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "top-third minus bottom-third mean excess 3-bar return",
            "value": diff if np.isfinite(diff) else None,
            "passed": supp_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
