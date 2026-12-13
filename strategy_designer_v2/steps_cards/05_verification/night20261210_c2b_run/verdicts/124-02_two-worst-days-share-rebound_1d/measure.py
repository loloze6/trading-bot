import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "burst_share"
    MIN_CASES = 30

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            s = v.strip()
            if not s:
                return None
            try:
                return json.loads(s)
            except Exception:
                try:
                    return ast.literal_eval(s)
                except Exception:
                    return None
        return None

    def _raw_series(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].values):
                d = _parse(v)
                if not isinstance(d, dict):
                    continue
                c = d.get(COMP)
                if isinstance(c, str):
                    c = _parse(c)
                if isinstance(c, dict) and "last_history_value" in c:
                    try:
                        out[i] = float(c["last_history_value"])
                    except Exception:
                        pass
        return pd.Series(out)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_series(df)
            prev = close.shift(10)
            sit = np.zeros(len(df), dtype=bool)
            for i in range(len(df)):
                if pd.notna(prev.iloc[i]) and pd.notna(close.iloc[i]):
                    sit[i] = close.iloc[i] < prev.iloc[i]
                elif pd.notna(raw.iloc[i]):
                    sit[i] = raw.iloc[i] > 0  # component is exactly 0 unless the 10-day fall holds
                else:
                    sit[i] = False
            active = (fc != 0).values
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0).values).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    main_name = "OLS slope of 5-bar forward excess return on forecast, pooled over coins, forecast>0 grid cases"
    threshold = "t >= 2 confirms (with supporting check passing), t <= -2 rejects, at least 30 cases"
    reading = ("Situation is close[t] < close[t-10] inside the window (the recorded raw share > 0 on the first 10 bars "
               "of a window), long side; the coin's mean 5-bar return is taken over its non-overlapping grid bars of "
               "all windows; the slope is an OLS with intercept; 'regime bars' are bars with regime_trend 'falling' and "
               "regime_agitation 'agitated'; fewer than 30 cases is reported as 'not observable' per the minimum-count rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases with forecast > 0 on the grid": None},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where close is below its "
                           "value 10 days earlier (agreement %s)." % (
                               "n/a, no active bars" if agreement is None else "%.3f" % agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array(["unknown"] * len(df))
            ra = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else np.array(["unknown"] * len(df))
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append({
                    "coin": coin,
                    "ret": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "regime_bar": (rt[i] == "falling") and (ra[i] == "agitated"),
                })
    g = pd.DataFrame(rows, columns=["coin", "ret", "fc", "regime_bar"])
    if len(g):
        g["excess"] = g["ret"] - g.groupby("coin")["ret"].transform("mean")
    else:
        g["excess"] = []

    cases = g[(g["fc"].notna()) & (g["fc"] > 0)]
    ordinary = g[(g["fc"].notna()) & (g["fc"] == 0) & (g["regime_bar"])]
    n_cases = int(len(cases))
    n_ord = int(len(ordinary))

    slope = None
    tval = None
    if n_cases >= 3 and np.ptp(cases["fc"].values) > 0:
        lr = stats.linregress(cases["fc"].values.astype(float), cases["excess"].values.astype(float))
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            tval = float(lr.slope / lr.stderr)

    diff = None
    sup_pass = None
    if n_cases > 0 and n_ord > 0:
        diff = float(cases["excess"].mean() - ordinary["excess"].mean())
        sup_pass = bool(diff > 0)

    counts = {"cases with forecast > 0 on the grid": n_cases,
              "regime bars with forecast 0 on the grid": n_ord}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 30 cases with forecast > 0 on the grid (%d), the plan's minimum." % n_cases
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2:
        if sup_pass is True:
            status = "confirmed"
            decided = "The slope's t is 2 or more, the supporting check passes, with at least 30 cases."
        else:
            status = "inconclusive"
            decided = "A confirming slope (t >= 2) whose supporting check fails or cannot be computed is inconclusive."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 30 cases."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess 5-bar return of forecast>0 cases minus regime bars with forecast 0",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
