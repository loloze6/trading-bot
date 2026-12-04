import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "month_rank"
    PERIOD = 30
    MIN_CASES = 100

    def _raw_from_debug(df):
        # 1) flattened column
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        # 2) nested dict / JSON string column
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                val = np.nan
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            val = float(x) if x is not None else np.nan
                        except Exception:
                            val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    def _raw_from_prices(close):
        # share of the prior 30 closes at or below today's close, within the window
        c = close.values.astype(float)
        out = np.full(len(c), np.nan)
        for i in range(PERIOD, len(c)):
            prior = c[i - PERIOD:i]
            if np.all(np.isfinite(prior)) and np.isfinite(c[i]):
                out[i] = np.sum(prior <= c[i]) / PERIOD
        return pd.Series(out, index=close.index)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_from_debug(df)
            raw_p = _raw_from_prices(pd.to_numeric(df["close"], errors="coerce"))
            raw = raw.where(raw.notna(), raw_p)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: not every prior close above today (share > 0), graded; expected side: long
            sit = raw.notna() & (raw > 0)
            n_agree += int((active & sit & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "t of OLS slope of excess 5-bar forward return on forecast (regime bars, non-overlapping grid)"
    threshold = "confirm t >= 2; reject t <= -2; otherwise inconclusive; at least 100 independent 5-bar cases in regime"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the share of prior 30 "
                           "closes at or below today's close is positive, as the plan's situation requires"
                           if n_active > 0 else "No bar holds a non-zero forecast, so the config never takes the plan's long position"),
            "reading": "Situation taken as a positive share of prior 30 closes at or below the close (raw value recorded, else rebuilt from closes) with a long forecast; regime left to the regime columns.",
        }

    # ---------- criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        all_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            rt = df["regime_trend"].astype(str).str.lower().values
            ra = df["regime_agitation"].astype(str).str.lower().values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] != 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                all_rets.append(r)
                if rt[i] == "choppy" and ra[i] == "agitated" and np.isfinite(fc[i]):
                    cases.append((fc[i], r))
        if len(all_rets) == 0:
            continue
        mu = float(np.mean(all_rets))
        for f, r in cases:
            xs.append(f)
            ys.append(r - mu)

    n_cases = len(xs)
    counts = {"independent 5-bar cases inside the regime, all coins": n_cases}
    reading = ("Situation taken as a positive share of prior 30 closes at or below the close with a long forecast; "
               "cases are grid bars (positions 0,5,10,... per window) with regime_trend choppy and regime_agitation agitated "
               "and a non-missing forecast (zeros included), pooled over coins in one OLS with the coin's mean grid 5-bar return removed; "
               "the plan's 'fewer than 100 cases' rule is applied as a minimum count (not observable).")

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_cases} independent 5-bar cases inside the regime, below the plan's minimum of 100.",
            "reading": reading,
        }

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    if np.std(x) == 0:
        return {
            "status": "inconclusive",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The forecast does not vary across cases, so the slope's t cannot be computed and meets neither rule.",
            "reading": reading,
        }
    lr = stats.linregress(x, y)
    t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else float("nan")

    if np.isfinite(t) and t >= 2:
        status = "confirmed"
        decided = f"Slope t = {t:.2f} >= 2 meets the confirm rule (no supporting check in the plan)."
    elif np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = f"Slope t = {t:.2f} <= -2 meets the reject rule."
    else:
        status = "inconclusive"
        decided = f"Slope t = {t:.2f} lies between -2 and 2, the plan's inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": t if np.isfinite(t) else None,
            "statistic": {"name": "OLS slope t", "value": t if np.isfinite(t) else None},
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
