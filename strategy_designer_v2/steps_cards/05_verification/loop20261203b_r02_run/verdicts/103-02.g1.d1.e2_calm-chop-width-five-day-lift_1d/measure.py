import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.range_expansion.last_history_value"

    # ---------- 1. Situation check: active bars vs (range ratio - 1 > 0, long) ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # fallback where the component is not recorded: recompute from prices
            rng = pd.to_numeric(df["high"], errors="coerce") - pd.to_numeric(df["low"], errors="coerce")
            recomputed = rng / rng.rolling(20, min_periods=20).mean() - 1.0
            raw = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {
                "name": "slope of excess 5-day return on forecast (choppy-calm grid bars)",
                "value": None, "statistic": None,
                "threshold": "t >= 2 confirms (with positive top-third-minus-flat), t <= -2 rejects",
            },
            "supporting_check": None,
            "counts": {},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where today's range "
                           "exceeds its 20-day mean range (range ratio minus 1 > 0), as the Fidelity's situation requires."),
            "reading": "Situation taken as raw range-ratio-minus-1 above 0 with a positive forecast; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    # coin's mean 5-day return over all its windows (non-overlapping grid, all bars)
    coin_mean = {}
    rows = []
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if tr[i] == "choppy" and ag[i] == "calm" and np.isfinite(fc[i]):
                    rows.append((coin, r, float(fc[i])))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    if rows:
        d = pd.DataFrame(rows, columns=["coin", "ret", "fc"])
        d["excess"] = d["ret"] - d["coin"].map(coin_mean)
        d = d.dropna(subset=["excess", "fc"])
    else:
        d = pd.DataFrame(columns=["coin", "ret", "fc", "excess"])

    n_cases = int(len(d))
    n_pos = int((d["fc"] > 0).sum()) if n_cases else 0

    slope, tval = None, None
    if n_cases >= 3 and d["fc"].nunique() > 1:
        lr = stats.linregress(d["fc"].astype(float).values, d["excess"].astype(float).values)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    diff = None
    if n_pos > 0:
        pos = d[d["fc"] > 0]
        cut = pos["fc"].quantile(2.0 / 3.0)
        top = pos[pos["fc"] >= cut]["excess"]
        flat = d[d["fc"] == 0]["excess"]
        if len(top) > 0 and len(flat) > 0:
            diff = float(top.mean() - flat.mean())
    sup_pass = None if diff is None else bool(diff > 0)

    counts = {"grid cases in the regime": n_cases, "grid cases with a positive forecast": n_pos}

    if n_cases < 100:
        status = "not observable"
        decided = f"Fewer than 100 grid cases in the choppy-calm regime ({n_cases})."
    elif n_pos < 30:
        status = "not observable"
        decided = f"Fewer than 30 grid cases with a positive forecast ({n_pos})."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third-minus-flat difference is positive."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-third-minus-flat difference is not positive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": "slope of excess 5-day return on forecast (choppy-calm grid bars, coins pooled)",
            "value": slope,
            "statistic": None if tval is None else {"name": "OLS slope t", "value": tval},
            "threshold": "t >= 2 (with positive top-third-minus-flat) confirms; t <= -2 rejects",
        },
        "supporting_check": {
            "name": "mean excess 5-day return, top third of positive forecasts minus forecast 0",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("The coin's mean 5-day return is taken on the non-overlapping grid of all its windows and all bars; "
                    "the top third is positive-forecast grid cases at or above their 2/3 quantile; the plan's minimum "
                    "counts, when unmet, give 'not observable' as the workflow requires."),
    }
