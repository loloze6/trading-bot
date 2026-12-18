import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    MIN_CASES = 30
    THRESH = -2.0

    def _slide_raw(df):
        col = "debug_info.components.slide.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        out = []
        src = df["debug_info.components"] if "debug_info.components" in df.columns else [None] * len(df)
        for v in src:
            val = np.nan
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                s = d.get("slide")
                if isinstance(s, dict):
                    x = s.get("last_history_value")
                    try:
                        val = float(x) if x is not None else np.nan
                    except Exception:
                        val = np.nan
            out.append(val)
        return pd.Series(out, dtype=float)

    # ---------- prepare windows ----------
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.sort_values("timestamp").reset_index(drop=True).copy()
            d["close"] = pd.to_numeric(d["close"], errors="coerce")
            d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce")
            d["_slide"] = _slide_raw(d)
            d["_day"] = pd.to_datetime(d["timestamp"], utc=True, errors="coerce").dt.floor("D")
            c = d["close"].values.astype(float)
            n = len(d)
            fwd = np.full(n, np.nan)
            if n > H:
                fwd[:n - H] = c[H:] / c[:n - H] - 1.0
            d["_fwd"] = fwd
            # situation: 1-day return at t-2 over 20-day std of daily returns
            r1 = d["close"].pct_change()
            vol = r1.rolling(20, min_periods=20).std()
            z = r1 / vol
            d["_sharp"] = z.shift(2)
            d["_cell"] = np.arange(n) // H
            prepared[(coin, w)] = d

    # ---------- situation check ----------
    n_active, n_agree = 0, 0
    for d in prepared.values():
        active = d["forecast"].fillna(0) != 0
        comp = active & d["_sharp"].notna()
        n_active += int(comp.sum())
        n_agree += int((comp & (d["_sharp"] <= THRESH + 1e-9) & (d["forecast"] < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed_sit = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Sharp fall recomputed per window as the 1-day close return two bars back over the rolling 20-bar "
               "std (ddof 1) of daily returns, active bars without that history left out of the agreement; "
               "cases are counted once per 10-bar grid cell of each window (the first qualifying bar of the cell), "
               "drift is the coin's mean 10-bar return on that grid over all its windows, the t clusters cases by "
               "UTC day, the supporting check's regime bars are the bars where the slide component is recorded, "
               "and the plan's 'fewer than 30 slide cases' is applied as the minimum count.")

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are short bars two days after a fall of 2 usual "
                           "daily moves or more, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- drift per coin ----------
    drift = {}
    for coin in bars.keys():
        vals = []
        for (c, w), d in prepared.items():
            if c != coin:
                continue
            g = d["_fwd"].values[::H]
            vals.extend([x for x in g if np.isfinite(x)])
        drift[coin] = float(np.mean(vals)) if vals else np.nan

    # ---------- main measure ----------
    cases = []  # (value short-side, weight, day)
    for (coin, w), d in prepared.items():
        sel = d[(d["forecast"] < 0) & np.isfinite(d["_fwd"])]
        sel = sel.groupby("_cell", sort=True).head(1)
        dr = drift[coin]
        if not np.isfinite(dr):
            continue
        for _, row in sel.iterrows():
            v = -(row["_fwd"] - dr)
            cases.append((float(v), float(abs(row["forecast"])), row["_day"]))

    n_cases = len(cases)
    mean_w, t_val, n_days = None, None, 0
    if n_cases > 0:
        v = np.array([x[0] for x in cases])
        wt = np.array([x[1] for x in cases])
        days = [x[2] for x in cases]
        sw = wt.sum()
        if sw > 0:
            m = float((v * wt).sum() / sw)
            mean_w = m
            dev = pd.Series(wt * (v - m)).groupby(pd.Series(days)).sum().values
            n_days = len(dev)
            if n_days > 1:
                se = np.sqrt((dev ** 2).sum() * n_days / (n_days - 1)) / sw
                t_val = float(m / se) if se > 0 else None

    # ---------- supporting check ----------
    slide_g, reb_g = [], []
    for (coin, w), d in prepared.items():
        dr = drift[coin]
        if not np.isfinite(dr):
            continue
        rec = d[d["_slide"].notna() & np.isfinite(d["_fwd"])]
        s = rec[rec["_slide"] < 0].groupby("_cell", sort=True).head(1)
        r = rec[rec["_slide"] >= 0].groupby("_cell", sort=True).head(1)
        slide_g.extend((s["_fwd"] - dr).tolist())
        reb_g.extend((r["_fwd"] - dr).tolist())
    if slide_g and reb_g:
        diff = float(np.mean(slide_g) - np.mean(reb_g))
        sup_pass = bool(diff < 0)
    else:
        diff, sup_pass = None, None

    counts = {"slide cases": int(n_cases), "days of slide cases": int(n_days),
              "supporting slide cases": len(slide_g), "supporting rebound cases": len(reb_g)}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Fewer than 30 slide cases ({n_cases}), the plan's minimum count, so the data cannot show the idea."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the weighted short-side unusual move could not be computed, so it is not 2 or more nor -2 or less."
    elif t_val >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The weighted short-side unusual move has a t of 2 or more and the slide-minus-rebound difference is below 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The weighted short-side unusual move has a t of -2 or less: after slides the coin rose against its drift."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "A confirming t whose supporting slide-minus-rebound difference is not below 0 is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t of the weighted short-side unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": "|forecast|-weighted short-side drift-adjusted 10-bar return of slide cases",
            "value": mean_w,
            "statistic": {"name": "t of the weighted mean, cases of one day as one", "value": t_val} if t_val is not None else None,
            "threshold": "t >= 2 confirms (with supporting difference < 0); t <= -2 rejects; at least 30 slide cases",
        },
        "supporting_check": {
            "name": "mean drift-adjusted 10-bar return, slide (raw<0) minus rebound (raw>=0) regime bars",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
