import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    COMP = "rally_fade"

    def _parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                v = json.loads(x)
                return v if isinstance(v, dict) else None
            except Exception:
                return None
        return None

    def get_comp(df, cid, field):
        flat = "debug_info.components.%s.%s" % (cid, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = pd.Series(np.nan, index=range(len(df)), dtype=float)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, x in enumerate(vals):
                d = _parse(x)
                if d is None:
                    continue
                c = d.get(cid)
                if isinstance(c, dict) and field in c:
                    try:
                        out.iloc[i] = float(c[field])
                    except Exception:
                        pass
        return out

    def recompute_scaled(close):
        r = close.pct_change()
        sd = r.rolling(20, min_periods=20).std(ddof=1)
        return r / sd

    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            d = df.reset_index(drop=True).copy()
            d["close"] = pd.to_numeric(d["close"], errors="coerce")
            d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            lhv = get_comp(d, COMP, "last_history_value")
            rec = recompute_scaled(d["close"]).reset_index(drop=True)
            scaled = lhv.where(lhv.notna(), rec)
            d["_scaled"] = scaled.values
            d["_lhv"] = lhv.values
            prepared[coin][w] = d
            act = d["forecast"] != 0
            n_active += int(act.sum())
            sit = (d["_scaled"] >= 2.0 - 1e-9) & (d["forecast"] < 0)
            n_agree += int((act & sit).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean short-signed unusual 3-bar move (return minus normal 3-bar drift) after each case"
    threshold = "confirm t >= 2 with Spearman > 0; reject t <= -2; fewer than 30 cases inconclusive"
    reading = ("Cases are the forecast's short bets (rise of at least 2 forecast points from its lowest short level "
               "since the last bet), first per 3-bar grid cell of each window, kept only on bars the record marks "
               "choppy and agitated, with the 3-bar return inside the window; the day-clustered t uses deviations "
               "summed per UTC day with a G/(G-1) correction; the plan's 'fewer than 30 cases' is applied as the "
               "minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": ("Only %.1f%% of the active bars are sharp up-closes (scaled 1-day return >= 2) with a short "
                           "forecast, below the 90%% the plan's situation requires." % (100 * agreement)),
            "reading": reading,
        }

    # ---------------- cases ----------------
    rows = []
    for coin, wins in prepared.items():
        # normal drift: non-overlapping 3-bar returns over all windows
        grid_rets = []
        for w, d in wins.items():
            c = d["close"].values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, d in wins.items():
            c = d["close"].values
            f = d["forecast"].values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            rt = d["regime_trend"].astype(str).values if "regime_trend" in d.columns else None
            ra = d["regime_agitation"].astype(str).values if "regime_agitation" in d.columns else None
            ref = 0.0
            used_cells = set()
            for i in range(len(d)):
                m = -f[i] if f[i] < 0 else 0.0
                bet = False
                if m == 0:
                    ref = 0.0
                elif m - ref >= BAND - 1e-12:
                    bet = True
                    ref = m
                else:
                    ref = min(ref, m)
                if not bet:
                    continue
                cell = i // H
                if cell in used_cells:
                    continue
                used_cells.add(cell)
                if rt is not None and ra is not None:
                    if not (rt[i] == "choppy" and ra[i] == "agitated"):
                        continue
                if i + H >= len(c):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                ret = c[i + H] / c[i] - 1.0
                u = -(ret - drift)
                rows.append({
                    "day": ts.iloc[i].floor("D"),
                    "u": u,
                    "x": d["_lhv"].iloc[i] if np.isfinite(d["_lhv"].iloc[i]) else d["_scaled"].iloc[i],
                })

    cases = pd.DataFrame(rows, columns=["day", "u", "x"])
    n = int(len(cases))
    n_days = int(cases["day"].nunique()) if n else 0

    mean_u = float(cases["u"].mean()) if n else None
    t = None
    if n >= 2 and n_days >= 2:
        dev = cases["u"] - mean_u
        dsum = dev.groupby(cases["day"]).sum().values
        G = len(dsum)
        var = (G / (G - 1.0)) * float(np.sum(dsum ** 2)) / (n ** 2)
        if var > 0:
            t = float(mean_u / np.sqrt(var))

    rho = None
    sc = cases.dropna(subset=["x", "u"])
    if len(sc) >= 3 and sc["x"].nunique() > 1 and sc["u"].nunique() > 1:
        r, _ = stats.spearmanr(sc["x"].values, sc["u"].values)
        if np.isfinite(r):
            rho = float(r)
    sup_pass = None if rho is None else bool(rho > 0)

    if n < 30:
        status = "not observable"
        decided = "Fewer than the plan's 30 cases (%d), so the data could not show the idea." % n
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither confirm nor reject is met."
    elif t >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The mean short-signed unusual move has t >= 2 and the Spearman correlation is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The mean short-signed unusual move has t <= -2: sharp rallies were followed by further rises beyond the drift."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting correlation is at or below 0 (or undefined), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t of the mean short-signed unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t is None else {"name": "t of the mean, cases of one day summed", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "Spearman(rally_fade last_history_value, short-signed unusual 3-bar move) > 0",
            "value": rho,
            "passed": sup_pass,
        },
        "counts": {"cases": n, "days": n_days},
        "decided_by": decided,
        "reading": reading,
    }
