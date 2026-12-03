import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "range_multiple"

    def _comp_series(df, field):
        flat = f"debug_info.components.{COMP}.{field}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        if "debug_info.components" not in df.columns:
            return pd.Series(np.nan, index=df.index)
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
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict) and c.get(field) is not None:
                    try:
                        val = float(c.get(field))
                    except Exception:
                        val = np.nan
            out.append(val)
        return pd.Series(out, index=df.index, dtype=float)

    def _cluster_slope(x, y, days):
        x = np.asarray(x, float)
        y = np.asarray(y, float)
        n = len(x)
        if n < 3:
            return None, None, n, 0
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx <= 0:
            return None, None, n, 0
        b = float(np.sum(xc * (y - y.mean())) / sxx)
        a = y.mean() - b * x.mean()
        e = y - a - b * x
        s = pd.Series(xc * e).groupby(np.asarray(days)).sum().values
        G = len(s)
        if G < 2:
            return b, None, n, G
        var = float(np.sum(s ** 2)) / sxx ** 2 * G / (G - 1)
        t = b / np.sqrt(var) if var > 0 else None
        return b, (float(t) if t is not None else None), n, G

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _comp_series(df, "last_history_value")
            rng = pd.to_numeric(df["high"], errors="coerce") - pd.to_numeric(df["low"], errors="coerce")
            rec = rng / rng.rolling(20, min_periods=20).mean()
            raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            situ = raw.notna() & np.isfinite(raw) & (raw > 0)
            agree = active & situ & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "OLS slope of 5-bar excess return on post_pipeline_value, regime bars, 5-bar grid"
    threshold = "confirm: t >= 2 with down-close slope > 0; reject: t <= -2"
    reading = ("Situation = any bar with a positive range multiple (graded, long side), raw value from "
               "last_history_value or recomputed as (high-low)/20-bar mean (bar t included); regime = "
               "regime_trend 'rising' and regime_agitation 'agitated'; grid = rows 0,5,10,... of each window; "
               "coin mean = mean of its grid 5-bar returns over all windows; forecast = recorded post_pipeline_value "
               "(rows without it left out); day pooling = slope t with errors summed per UTC day (cluster by day); "
               "down-close = close below the prior bar's close in the same window; the plan's minimum counts "
               "not reached give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars with a positive range "
                          "multiple, as the plan's situation and side require.",
            "reading": reading,
        }

    # ---------- main measure ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        cases = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            ppv = _comp_series(df, "post_pipeline_value").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if rt[i] == "rising" and ra[i] == "agitated" and np.isfinite(ppv[i]):
                    down = bool(i >= 1 and np.isfinite(close[i - 1]) and close[i] < close[i - 1])
                    cases.append((r, float(ppv[i]), days[i], down))
        if coin_rets and cases:
            m = float(np.mean(coin_rets))
            for r, x, d, down in cases:
                rows.append((r - m, x, d, down))

    if rows:
        cs = pd.DataFrame(rows, columns=["y", "x", "day", "down"])
    else:
        cs = pd.DataFrame(columns=["y", "x", "day", "down"])
    n_cases = int(len(cs))
    dn = cs[cs["down"] == True] if n_cases else cs
    n_down = int(len(dn))

    b, t, _, G = _cluster_slope(cs["x"].values, cs["y"].values, cs["day"].values) if n_cases else (None, None, 0, 0)
    bd, td, _, Gd = _cluster_slope(dn["x"].values, dn["y"].values, dn["day"].values) if n_down else (None, None, 0, 0)

    sup_pass = None if bd is None else bool(bd > 0)
    counts = {"grid cases in the regime": n_cases, "down-close grid cases in the regime": n_down,
              "days of the regime cases": int(G), "days of the down-close cases": int(Gd)}

    if n_cases < 100 or n_down < 30:
        status = "not observable"
        decided = (f"The plan needs at least 100 grid cases in the regime with at least 30 on down-close days; "
                   f"the record has {n_cases} and {n_down}.")
    elif t is None:
        status = "inconclusive"
        decided = "The main slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main slope has t >= 2 and the down-close slope is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The main slope has t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "The main slope has t >= 2 but the down-close slope is not above 0."
    else:
        status = "inconclusive"
        decided = "The main slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": (float(b) if b is not None else None),
            "statistic": ({"name": "slope t, cases summed per day", "value": float(t)} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "same slope on down-close grid cases, must be > 0",
            "value": (float(bd) if bd is not None else None),
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
